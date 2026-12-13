from case_data import (
    LOCATIONS,
    EVIDENCE,
    SUSPECTS,
    SOLUTION
)

# creates a new game with all investigation progress reset
def new_game():
    return {
        "visited_locations": [],
        "collected_evidence": [],
        "interviewed_statements": [],
        "challenged_statements": [],
        "accusation": None,
        "case_closed": False
    }

# adds an evidence id to the list of collected evidence
def collect_evidence(state, evidence_id):

    # checks whether the evidence id exists in the EVIDENCE dictionary
    if evidence_id not in EVIDENCE:
        return False

    # checks whether the evidence has already been collected
    if evidence_id in state["collected_evidence"]:
        return False

    state["collected_evidence"].append(evidence_id)
    return True


# adds a location to the list of visited locations
def visit_location(state, location):

    # checks whether the location exists in the LOCATIONS dictionary
    if location not in LOCATIONS:
        return

    # checks whether the location has already been visited, if not, adds it
    if location not in state["visited_locations"]:
        state["visited_locations"].append(location)


# adds a statement to the list of recorded statements
def interview_statement(state, statement_id):

    # checks whether the statement has already been recorded, if not, adds it
    if statement_id not in state["interviewed_statements"]:
        state["interviewed_statements"].append(statement_id)


# searches through the SUSPECTS dictionary to find a statement using its id
def get_statement(statement_id):

    # goes through every suspect in the SUSPECTS dictionary
    for suspect_name, suspect in SUSPECTS.items():

        # goes through every statement belonging to the current suspect
        for statement in suspect["statements"]:

            if statement["id"] == statement_id:
                return suspect_name, statement

    # returns None for both values if no statement with that id is found
    return None, None


# checks whether evidnece can be used to challenge a statement
def challenge_statement(state, statement_id, evidence_id):

    # gets the suspects name and the information associated with the selected statement
    suspect_name, statement = get_statement(statement_id)

    # checks whether the statement id exists
    if not statement:
        return {
            "success": False,
            "message": "Statement not found."
        }

    # checks whether the statement has been recorded during the suspect interview
    if statement_id not in state["interviewed_statements"]:
        return {
            "success": False,
            "message": "You must record the statement before challenging it."
        }

    # checks whether the evidence has already been collected
    if evidence_id not in state["collected_evidence"]:
        return {
            "success": False,
            "message": "You have not collected that evidence."
        }

    # checks whether the evidence id is included in the statement's list of contradictions
    if evidence_id not in statement["contradictions"]:
        return {
            "success": False,
            "message": (
                "This evidence does not directly contradict "
                "the selected statement."
            )
        }

    # combines the statement id and evidence id to create a unique key for the contradiction
    key = f"{statement_id}:{evidence_id}"

    # checks whether this contradiction has already been established
    if key in state["challenged_statements"]:
        return {
            "success": True,
            "message": "You have already established this contradiction."
        }

    # adds the established contradiction to the list of challenged statements
    state["challenged_statements"].append(key)

    return {
        "success": True,
        "message": (
            f"You found a contradiction in {suspect_name}'s statement. "
            "This is now recorded in your investigation."
        )
    }

# count how many of a suspect's statements have been contradicted
def get_suspect_progress(state, suspect_name):

    # retrieves the information associated with the current suspect from the SUSPECTS dictionary
    suspect = SUSPECTS[suspect_name]

    # counts how many of the suspect's statements have been successfully contradicted
    completed = sum(
        any(
            key.startswith(f"{statement['id']}:")
            for key in state["challenged_statements"]
        )
        for statement in suspect["statements"]
    )

    total = len(suspect["statements"])

    return completed, total

def calculate_progress(state):

    # calculates how much of the evidence has been collected
    evidence_score = (len(state["collected_evidence"]) / len(EVIDENCE))

    # calculates how many of the locations have been visited
    location_score = (len(state["visited_locations"]) / len(LOCATIONS))

    # calculates the total number of statements belonging to all four suspects
    interview_total = sum(
        len(suspect["statements"])
        for suspect in SUSPECTS.values()
    )

    # calculates how many of the available statements have been recorded
    interview_score = (len(state["interviewed_statements"]) / interview_total)

    # combines the three scores - evidence making up 50% and locations and interviews each making up 25%
    progress = (
        evidence_score * 0.50
        + location_score * 0.25
        + interview_score * 0.25
    )

    # converts the result into a percentage and rounds it to the nearest whole number
    return round(progress * 100)


# to evalute the final accusation
def evaluate_accusation(state, suspect_name):

    # gets the number of contradicted statements and the total number of statements belonging to the accused suspect
    completed, total = get_suspect_progress(state, suspect_name)

    # checks whether all three of the suspect's statements have been contradicted
    if completed < total:
        return {
            "ending": "incomplete",
            "message": (
                f"You have only established {completed} out of "
                f"{total} contradictions for this suspect. "
                "You need to contradict all three statements."
            )
        }

    state["accusation"] = {"suspect": suspect_name}

    state["case_closed"] = True

    return {
        "message": (
            "Your investigation has uncovered all three "
            "contradictions. You have identified the person "
            "responsible for Richard Hale's death."
        )
    }

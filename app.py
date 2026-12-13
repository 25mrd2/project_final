import streamlit as st

# importing variables from case_data.py
from case_data import CASE_TITLE, CASE_INTRO, LOCATIONS, EVIDENCE, SUSPECTS, SOLUTION

# importing functions from game_engine.py
from game_engine import (
    new_game,
    collect_evidence,
    visit_location,
    interview_statement,
    challenge_statement,
    calculate_progress,
    evaluate_accusation,
    get_suspect_progress
)

# CONFIGURING THE STREAMLIT PAGE

st.set_page_config(
    page_title="The Last Alibi",
    layout="wide",
    initial_sidebar_state="expanded" # so the sidebar starts open (since you can close it)
)

# LOADING THE CSS STYLING

def load_css():
    try:
        with open("styles.css", encoding="utf-8") as f: # opens the css file. with ensures python automatically closes the file after reading it
            st.markdown(
                f"<style>{f.read()}</style>", # inserts the contents of the css file inside html <style> tags
                unsafe_allow_html=True # allows html tags to be rendered
            )
    except FileNotFoundError:
        pass

load_css()

# GAME STATE

if "game" not in st.session_state:
    st.session_state.game = new_game() # creates a new game if the session doesn't already contain one

if "page" not in st.session_state: # page stores what page is currently being veiwed
    st.session_state.page = "Case Overview" # initally it doesn't exist so it's set to case overview

game = st.session_state.game # shorter variable for accessing curent game state

# HELPER FUNCTIONS

# function to display the banner at the top of each page
def header(title, subtitle):
    st.markdown(
        f"""
        <div class="banner">
            <div class="subtitle">
                BLACKTHORN MANOR
            </div>
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

# displays an evidence item's name, type, and description
def show_evidence(evidence_id): # accepts an evidence id (like e01, e13, etc.)
    evidence = EVIDENCE[evidence_id] # EVIDENCE is the evidence dictonary imported from case_data.py

    st.markdown(f"### {evidence['name']}")
    st.caption(evidence["type"])
    st.write(evidence["description"])
    # the different functions (markdown, caption, write) just make it more visually organizaed
    # though you could technically just use .markdown() for all of them

def restart_game():
    st.session_state.game = new_game()
    st.session_state.page = "Case Overview"

ALL_STATEMENTS = {} # creates an empty dictionary, will populate with info in SUSPECTS

# loops through every suspect in the SUSPECTS dictionary
for suspect_name, suspect in SUSPECTS.items():
    for statement in suspect["statements"]: # goes through each statement of the current suspect
        # stores each statement in the dictionart
        ALL_STATEMENTS[statement["id"]] = {
            "suspect": suspect_name,
            "topic": statement["topic"],
            "text": statement["text"]
        }

# SIDEBAR

with st.sidebar: # everything under this will be in the sidebar rather than the main page

    st.markdown("# THE LAST ALIBI")

    st.divider() # creates a horizontal dividing line

    pages = [
        "Case Overview",
        "Explore Locations",
        "Suspect Interviews",
        "Evidence Archive",
        "Final Accusation"
    ]

    st.radio("INVESTIGATION", pages, key="page") 

    st.divider()

    st.markdown("### INVESTIGATION STATUS")

    st.metric(
        "Evidence collected",
        f"{len(game['collected_evidence'])}/{len(EVIDENCE)}"
    )

    st.metric(
        "Locations explored",
        f"{len(game['visited_locations'])}/{len(LOCATIONS)}"
    )

    st.metric(
        "Contradictions discovered",
        len(game["challenged_statements"])
    )

    st.progress(calculate_progress(game) / 100) # calls the calculate_progress function from game_engine.py

    st.caption(f"{calculate_progress(game)}% completed")

    st.divider()

    st.button(
    "Restart Investigation",
    on_click=restart_game
)

game = st.session_state.game

# CASE OVERVIEW PAGE

if st.session_state.page == "Case Overview":

    header(
        "THE LAST ALIBI",
        "THE DEATH OF RICHARD HALE"
    )

    st.markdown("## The Incident")
    st.write(CASE_INTRO)

    st.divider()

    st.markdown("## Your Task")

    tasks = [
        "Explore all five locations.",
        "Collect physical and documentary evidence.",
        "Interview all four suspects.",
        "Identify contradictions.",
        "Accuse the person responsible."
    ]

    for task in tasks:
        st.markdown(f"- {task}")

    st.divider()

    st.markdown("## Suspect Registry")

    cols = st.columns(2)

    for i, (name, suspect_info) in enumerate(SUSPECTS.items()):
    # loops through every suspect in the dictionary and gives their position (i), 
    # their name (name), and their information (suspect_info)

        with cols[i % 2]: 
        # determines which column eahc one should appear in (e.g. i = 0 means i % 2 = 0 meaning first column, 
        # i = 1 means 1 % 2 = 1 meaning second column)
            
            with st.container(border=True): # to make a border around them

                st.markdown(f"### {name}")
                st.caption(suspect_info["role"])
                st.write(suspect_info["description"])

                # checks whether the suspect has been interviewed
                if any(
                    s["id"] in game["interviewed_statements"] # checks whether the statement's id exists in the list of statements recorded
                    for s in suspect_info["statements"] # for every statement of the current syspect
                ):
                    st.success("Interviewed") # if they have then display interveiwed
                else:
                    st.caption("Not interviewed") # otherwise display not interviewed

# EXPLORE LOCATIONS PAGE

elif st.session_state.page == "Explore Locations":

    header(
        "LOCATION INVESTIGATION",
        "SEARCH BLACKTHORN MANOR"
    )

    # creates a dropdown menu with the 5 locations
    location = st.selectbox(
        "Choose a location",
        list(LOCATIONS.keys())
    )

    details = LOCATIONS[location] # retrieves the info associated with the selected location

    visit_location(game, location) # records the location as visited

    st.markdown(f"## {location}") # displays the name of the location
    st.write(details["description"]) # displays the description of the location

    # calculates how many evidence items have been collected in the current location
    found = sum(
        clue in game["collected_evidence"]
        for clue in details["clues"]
    )

    st.caption(f"CLUES DISCOVERED: {found}/{len(details['clues'])}")

    st.divider()

    st.markdown("## Evidence")

    for evidence_id in details["clues"]: # goes through every evidence id related to the current location

        evidence = EVIDENCE[evidence_id] # retrieves all the evidence associated with the current evidence id

        with st.container(border=True): # creates a border around each evidence item
            st.markdown(f"### {evidence['name']}")
            st.caption(evidence["type"])

            # if the evidence has already been collected then display its description
            if evidence_id in game["collected_evidence"]:
                st.success("Evidence collected")
                st.write(evidence["description"])

                with st.expander("Investigation significance"): # allows the significance to stay hidden till clicked
                    st.write(evidence["significance"])

            # if the evidence isn't already collected, display a button that 
            # can be pressed to examine and collect it
            else:
                st.write(
                    "This object may contain important information."
                )

                if st.button(
                    "Examine and Collect",
                    key=f"collect_{evidence_id}"
                ):
                    collect_evidence(game, evidence_id) # evidence function from game_engine.py
                    st.rerun() # reruns the streamlit application

# SUSPECT INTERVIEWS PAGE

elif st.session_state.page == "Suspect Interviews":

    header(
        "INTERROGATION ROOM",
        "QUESTION THE PEOPLE PRESENT THAT EVENING"
    )

    # creates a dropdown menu with the 4 suspects
    suspect_name = st.selectbox(
        "Choose a suspect",
        list(SUSPECTS.keys())
    )

    suspect = SUSPECTS[suspect_name] # gets the info associated with the current suspect

    # displays their name, role, and description
    st.markdown(f"## {suspect_name}")
    st.caption(suspect["role"])
    st.write(suspect["description"])

    # expandable section that shows their motive
    with st.expander("Potential motive"):
        st.write(suspect["motive"])

    st.divider()

    for statement in suspect["statements"]: # goes through every statement belonging to the selected suspect

        statement_id = statement["id"]

        with st.container(border=True): # creates a border around each statement

            # displays the topic and statement (">" is the syntax for creating a quote)
            st.markdown(f"### {statement['topic']}")
            st.markdown(f"> {statement['text']}")

            if statement_id not in game["interviewed_statements"]: # if the statement hasn't been recorded yet

                # a button to record the statement
                if st.button(
                    "Record Statement",
                    key=f"record_{statement_id}"
                ):
                    interview_statement(game, statement_id)
                    st.rerun() # rerun cause game state changed

            # if the statement has already been recorded then display "Statement recorded"
            else:
                st.success("Statement recorded")


            # creates a list of evidence ids already collected
            available = game["collected_evidence"]

            if available:

                # goes through every established contradiction, if any of them belong to the current statement,
                # set already_contradicted to True (to check if the statement has already been sucessfully challenged)
                already_contradicted = any(
                    key.startswith(f"{statement_id}:")
                    for key in game["challenged_statements"]
                )

                selected_evidence = st.selectbox(
                    "Evidence to present",
                    available,
                    format_func=lambda x: EVIDENCE[x]["name"], # takes each evidence id (x), looks it up in the EVIDENCE dictionary and returns its name
                    key=f"evidence_{statement_id}",
                    disabled=already_contradicted # locks the dropdown if a contradiction has already been estavlished
                )

                # creates a button for challenging the current statement
                if st.button(
                    "Challenge Statement",
                    key=f"challenge_{statement_id}",
                    disabled=already_contradicted
                ):

                    # func from game_engine.py that checks whther the evidence actually contradicts the statement
                    result = challenge_statement( 
                        game,
                        statement_id,
                        selected_evidence
                    )

                    if not result["success"]:
                        st.warning(result["message"])

                    else:
                        st.success(result["message"])
                        st.rerun()

                if already_contradicted:
                    st.success("Contradiction successfully established")

            else:
                st.caption("Collect evidence before challenging statements.")

# EVIDENCE ARCHIVE PAGE

elif st.session_state.page == "Evidence Archive":

    header(
        "EVIDENCE ARCHIVE",
        "YOUR COMPLETE COLLECTION OF RECOVERED MATERIAL"
    )

    # displays how many pieces of evidence have been collected
    st.metric(
        "Recovered evidence",
        len(game["collected_evidence"])
    )

    # if there's no evenidence collected yet
    if not game["collected_evidence"]:
        st.warning("No evidence collected yet.")

    else:
        # display every collected evidence item
        for evidence_id in game["collected_evidence"]:

            evidence = EVIDENCE[evidence_id] # retrieves the full info associated with the current evidence id from the EVIDENCE dict

            with st.expander(
                f"📁 {evidence['name']} - {evidence['type']}"
            ):
                st.write(evidence["description"])
                st.markdown("**Significance**") # asterisks just make the text bold
                st.write(evidence["significance"])

# FINAL ACCUSATION PAGE

elif st.session_state.page == "Final Accusation":

    header(
        "FINAL ACCUSATION",
        "PRESENT YOUR CASE"
    )

    if game["case_closed"]: # if an accusation is submitted
        
        accusation = game["accusation"]
        st.markdown("## CASE CLOSED")
        
        st.markdown(
            f"### Accused: {accusation['suspect']}"
        )
        
        st.success(
            "CORRECT ACCUSATION - THE CULPRIT HAS BEEN IDENTIFIED."
        )
        
        # explanation
        st.markdown("## Final Case Resolution")
        st.write(SOLUTION["explanation"])
        st.markdown("### Motive")
        st.write(SOLUTION["motive"])

        st.divider()

        # final statistics
        c1, c2, c3 = st.columns(3)
        c1.metric(
            "Evidence",
            f"{len(game['collected_evidence'])}/{len(EVIDENCE)}"
        )
        c2.metric(
            "Statements",
            len(game["interviewed_statements"])
        )
        c3.metric(
            "Contradictions",
            len(game["challenged_statements"])
        )

        # option to restart the game
        st.button(
            "Restart Investigation",
            on_click=restart_game
        )

    # if the accusation hasn;t been made yet
    else:
        st.markdown("## Investigation Progress")

        st.write(
            "Review how many statements you have successfully "
            "challenged for each suspect."
        )

        for suspect_name in SUSPECTS:
            completed, total = get_suspect_progress(
                game,
                suspect_name
            )

            with st.container(border=True): # creates a container for each suspect
                st.markdown(f"### {suspect_name}")
                st.progress(completed / total) # progress bar
                st.caption(
                    f"{completed}/{total} statements contradicted"
                )

                if completed == total: # if all 3 statements have been contradicted
                    st.success(
                        "All three statements contradicted."
                    )
                else:
                    st.caption(
                        "Further investigation required."
                    )

        st.divider()
        st.markdown("## Who killed Richard Hale?")

        st.write(
            "Choose the person you believe is responsible. "
            "You must establish contradictions in all three "
            "of their statements before making your accusation."
        )

        # dropbox containing the 4 suspects
        accused = st.selectbox(
            "Your accusation",
            list(SUSPECTS.keys())
        )

        completed, total = get_suspect_progress(
            game,
            accused
        )

        st.caption(
            f"Contradictions established: {completed}/{total}"
        )

        if st.button(
            "SUBMIT FINAL ACCUSATION",
            use_container_width=True
        ):

            # calls the evaluate_accusation function from game_engine.py
            result = evaluate_accusation(
                game,
                accused
            )

            if "ending" in result:
                st.warning(result["message"])
            else:
                st.rerun()

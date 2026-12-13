CASE_TITLE = "THE LAST ALIBI"

CASE_INTRO = """
At 10:40 PM, wealthy estate owner Richard Hale was discovered
dead in his private study at Blackthorn Manor.

Four people were present at the estate that evening.

Everyone insists they had nothing to do with his death.
However, their accounts of the evening do not entirely agree.

Your task is to explore the manor, collect evidence,
interview the suspects, expose contradictions, and identify
the person responsible.
"""

LOCATIONS = {
    "The Study": {
        "description": "Richard Hale's private study. Papers are scattered across the desk, and a chair has been overturned.",
        "clues": ["e01", "e02", "e03"]
    },

    "The Library": {
        "description": "A quiet room lined with antique books. A reading desk stands beside the fireplace.",
        "clues": ["e04", "e05", "e06"]
    },

    "The Kitchen": {
        "description": "The manor's kitchen. The staff appear reluctant to discuss the events of the evening.",
        "clues": ["e07", "e08"]
    },

    "The Conservatory": {
        "description": "A glass room overlooking the gardens. The windows are damp from the evening rain.",
        "clues": ["e09", "e10", "e11"]
    },

    "The Entrance Hall": {
        "description": "The main entrance to the manor. A large clock hangs above the door beside the visitor register.",
        "clues": ["e12", "e13", "e14", "e15"]
    }
}

EVIDENCE = {

    # the study

    "e01": {
        "name": "The Draft Codicil",
        "type": "Document",
        "description": "A draft amendment to Richard's will. The paper has Eleanor's fingerprints on it.",
        "significance": "Suggests Eleanor has seen the draft."
    },

    "e02": {
        "name": "The Broken Watch",
        "type": "Personal Item",
        "description": "Richard's wristwatch was found beneath his desk. Its glass is cracked and its hands have stopped.",
        "significance": "May provide a reference point for the evening, although it is unclear when the watch stopped."
    },

    "e03": {
        "name": "The Appointment Slip",
        "type": "Document",
        "description": "A small signed note from Richard requesting that Julian bring a sealed legal envelope to the study that evening.",
        "significance": "Suggests Richard had arranged a private meeting with Julian."
    },


    # the library

    "e04": {
        "name": "The Library Register",
        "type": "Document",
        "description": "A household record of people who borrowed or returned books. An entry bearing Julian's initials records a book returned that evening at 10:31 PM.",
        "significance": "Julian entered the estate again sometime after leaving."
    },

    "e05": {
        "name": "The Pressed Flower",
        "type": "Object",
        "description": "A dried flower has been left between the pages of an old novel.",
        "significance": "A personal object with no clear connection to the death."
    },

    "e06": {
        "name": "The Fireplace Ash",
        "type": "Physical Evidence",
        "description": "Fragments of partially burned paper remain in the library fireplace. The writing is no longer readable.",
        "significance": "Someone may have destroyed a document."
    },


    # the kitchen

    "e07": {
        "name": "The Unfinished Tea",
        "type": "Object",
        "description": "A cup of tea sits untouched beside the kitchen service entrance.",
        "significance": "Suggests that someone left the kitchen unexpectedly."
    },

    "e08": {
        "name": "The Dinner Register",
        "type": "Document",
        "description": "The dinner register records the four guests and their arrival at the dining room.",
        "significance": "Establishes who was present at the beginning of the evening."
    },


    # the conservatory

    "e09": {
        "name": "The Damp Footprints",
        "type": "Physical Evidence",
        "description": "A set of damp footprints, likely from heels, leads from the conservatory towards the study.",
        "significance": "Suggests someone moved between these areas after the rain began."
    },

    "e10": {
        "name": "The Garden Key",
        "type": "Object",
        "description": "The conservatory key is missing from its usual hook. A muddy impression beside the conservatory entrance matches the distinctive pattern on Julian's shoes.",
        "significance": "Someone may have used the conservatory entrance rather than the main enterance to get into the estate."
    },

    "e11": {
        "name": "The Physician's Receipt",
        "type": "Document",
        "description": "A medical supply receipt signed by Vivian at 10:13 PM. The delivery record confirms that she personally received the supplies at the manor.",
        "significance": "Provides a reference point for Vivian's movements that evening."
    },


    # the enternace hall

    "e12": {
        "name": "The Service Bell Record",
        "type": "Document",
        "description": "The service log records a bell being answered by Arthur in the entrance hall shortly before ten.",
        "significance": "Arthur was not in the kitchen the entire evening."
    },
    
    "e13": {
        "name": "The Gatekeeper's Record",
        "type": "Document",
        "description": "The gatekeeper's log records Julian's departure from the estate at 9:28 PM.",
        "significance": "Julian was telling the truth about having left the estate at approximately half past nine."
    },

    "e14": {
        "name": "The Visitor Register",
        "type": "Document",
        "description": "The register records the arrival and departure of visitors. Several entries appear to have been written in a different ink.",
        "significance": "Provides general information about the evening's visitors."
    },

    "e15": {
        "name": "The Clock Discrepancy",
        "type": "Document",
        "description": "The entrance clock was found to be approximately six minutes slow.",
        "significance": "Reminds investigators that the manor's displayed times may not be entirely reliable."
    }
}

SUSPECTS = {

    "Eleanor Hale": {
        "role": "The Wife",

        "motive": "Richard intended to change his will, significantly reducing Eleanor's inheritance.",

        "description": "Richard's wife. Composed and reserved, Eleanor is determined to protect her position in society and seems unwilling to discuss her husband's recent decisions.",

        "statements": [

            {
                "id": "s01",
                "topic": "Your whereabouts",
                "text": "I spent most of the evening in the conservatory. I certainly wasn't in Richard's study.",
                "contradictions": ["e09"]
            },

            {
                "id": "s02",
                "topic": "The will",
                "text": "Richard never discussed changing his will with me. I had no idea he was considering it.",
                "contradictions": ["e01"]
            },

            {
                "id": "s03",
                "topic": "Your relationship",
                "text": "Despite our disagreements, Richard and I had been getting along perfectly well recently.",
                "contradictions": []
            }

        ]
    },

    "Arthur Mills": {
        "role": "The Butler",

        "motive": "Richard had recently threatened to dismiss Arthur after accusing him of neglecting his duties. Arthur had served the family for over twenty years.",

        "description": "The manor's longtime butler. Quiet and observant, Arthur knows the household better than anyone. He appears particularly uncomfortable discussing his employer's final evening.",

        "statements": [

            {
                "id": "s04",
                "topic": "Your whereabouts",
                "text": "I remained in the kitchen for the entire evening. I had my duties to attend to.",
                "contradictions": ["e12"]
            },

            {
                "id": "s05",
                "topic": "The study",
                "text": "I hadn't entered Mr Hale's study at any point that evening.",
                "contradictions": []
            },

            {
                "id": "s06",
                "topic": "Your employment",
                "text": "Mr Hale and I had no disagreements. I was perfectly happy in my position.",
                "contradictions": []
            }

        ]
    },

    "Dr. Vivian Vale": {
        "role": "The Family Doctor",

        "motive": "Richard had discovered that Vivian concealed a serious professional mistake involving a previous patient. He intended to report her to the medical authorities.",

        "description": "The family physician. Precise and formal, Vivian has treated the Hale family for years. She insists her relationship with Richard was entirely professional.",

        "statements": [

            {
                "id": "s07",
                "topic": "When did you leave?",
                "text": "I finished my business at the manor and left shortly after half past nine.",
                "contradictions": ["e11"]
            },

            {
                "id": "s08",
                "topic": "Your relationship with Richard",
                "text": "Richard had no reason to question my professional conduct. He never suggested that he intended to report me.",
                "contradictions": []
            },

            {
                "id": "s09",
                "topic": "The final consultation",
                "text": "I did not return to the manor after my final consultation with Richard.",
                "contradictions": ["e14"]
            }

        ]
    },

    "Julian Cross": {
        "role": "The Solicitor",

        "motive": "Richard had begun questioning Julian's handling of several private legal documents and intended to report him for professional misconduct. Such a report could have ended Julian's career.",

        "description": "Richard's personal solicitor for many years. Well-spoken and calculating, Julian insists that his professional relationship with Richard had remained perfectly ordinary.",

        "statements": [

            {
                "id": "s10",
                "topic": "When did you leave?",
                "text": "I left Blackthorn Manor at approximately half past nine. I had other matters to attend to.",
                "contradictions": ["e04"]
            },

            {
                "id": "s11",
                "topic": "Did you enter the estate again?",
                "text": "I never entered the estate after dinner. If I had, someone would have had to open the door and would have seen me.",
                "contradictions": ["e10"]
            },

            {
                "id": "s12",
                "topic": "The sealed envelope",
                "text": "Richard never asked me to bring any legal documents to the manor that evening.",
                "contradictions": ["e03"]
            }
        ]
    }
}

SOLUTION = {

    "culprit": "Julian Cross",

    "motive": (
        "Richard had discovered that Julian had been concealing "
        "serious irregularities in the handling of his private "
        "legal documents. Richard intended to report Julian for "
        "professional misconduct, which would have destroyed "
        "his career."
    ),

    "explanation": """
Julian Cross was responsible for Richard Hale's death.

Richard had begun questioning Julian's handling of several
private legal documents and intended to report him for
professional misconduct.

Julian claimed that he left the manor at approximately
9:30 PM. However, the library register establishes that
he returned a book at 10:31 PM.

He also denied returning to the estate after leaving. 
However, the missing conservatory key suggests that someone 
may have used an alternative entrance, allowing Julian to 
slip back inside without being seen.

Finally, Julian denied being asked to bring legal documents
to the manor, although Richard's signed appointment slip
directly establishes that such a request was made.

His three statements are contradicted by independent
pieces of evidence.

The other suspects had their own reasons to conceal
information and some of their statements were also
challenged. However, none of them had all three statements
contradicted.

The evidence identifies Julian Cross as the person
responsible for Richard Hale's death.
"""
}

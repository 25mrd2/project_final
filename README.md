demo video (https://drive.google.com/file/d/1lJBjXGc8TpMq1xXOLpmXTZLPngk4nv_I/view?usp=sharing)

## Project Description

For this project, I chose to make a murder mystery game using Python and Streamlit (and a bit of HTML and CSS). I figured a murder mystery game using Python and Streamlit would meet the project requirements, plus it was something I was genuinely interested in making. The idea is that someone has been murdered at a manor and you have to figure out which one of the suspects did it. To do so, you explore different locations that have different pieces of evidence in them, and you collect the evidence (and, if you need to, you can view the significance of it which can help you if you’re stuck). Then you can go to the suspect interviews page where you can record suspects’ statements and then, with the appropriate evidence, challenge those statements and find contradictions (though challenging the statements will only work if the evidence actually contradicts the statements). Once you’ve contradicted all three of a suspect’s statements, you can accuse them in the final accusation page. You can only accuse a suspect if you’ve contradicted all three of their statements (and there’s only one suspect for which you can contradict all three statements, so there’s only one right answer).  

## Main Features

- Explore locations: You can explore five different areas of Blackthorn Manor, and each of them contain different clues and pieces of evidence
- Collect evidence: In each location, there’s evidence you can examine including documents and physical clues
- Suspect interviews: You can interview the four suspects and read their statements, and, using the evidence you found, challenge the suspects when their statements contradict the evidence/facts
- Evidence archive: A page where you can view all the evidence you've collected and its description and significance (to help keep track of the evidence)
- Investigation progress: To keep track of how much evidence you've collected, how many locations you've explored, and how many contradictions you've discovered, and how much progress overall you’ve made
- Final accusation: You can see how many statements you’ve contradicted for each suspect and accuse the person responsible once you’ve contradicted all three of their statements
- Restart investigation: A button to start a new game and try solving the mystery again

## Installation Instructions / Steps to Run

- Download the GitHub repository and extract the files into a folder
- Open a terminal and navigate to the folder containing the project files
- Install the requirements - run the following command to install Streamlit:
  `pip install -r requirements.txt`
- Then run the application using:
  `streamlit run app.py`

## AI Use

The main thing I used AI for in this project was developing the narrative design. Specifically, AI came up with the name of the manor, the name of the case ("The Last Alibi"), the locations, the evidence, the suspects, and the solution. Essentially, AI generated all the information in `case_data.py`, although everything it provided was in plain text rather than formatted in python (I created the dictionaries in that file myself).

For full transparency, most of the text in `case_data.py` was copied directly from AI responses, with small edits to certain details (like the evidence and contradictions). I chose to use AI for this because the game's overall storyline wasn’t directly related to programming, and I wanted to focus on the coding parts of the project, like the python programming and gui, which were actually relevant to this course (because trying to develop the narrative design myself would’ve taken a lot of time). Almost all the coding in this project was done by me.

I also used AI to help fix certain bugs, but only after I’d attempted to fix them myself and was unable to do so. Most of the debugging I was able to do myself, so AI only played a small role in this.

## Lessons Learned

I think the main thing I learned from this project was how to use Streamlit. I have used Streamlit before, but not really to this extent. Through making this project, I’ve become much more comfortable using it, and I think creating an application similar to this one (or expanding on what I’ve already built) would be a lot easier for me.

## Opportunities

I think there’s a lot of ways this project could be improved. Mainly, in the current version, players can only accuse a suspect once they've successfully contradicted all three of their statements. I think allowing players to make accusations earlier (including incorrect ones) would make the game feel more like an actual murder mystery. Additionally, adding multiple and more complex cases (since the current version only has one case and it’s quite simple) and making the game more interactive (e.g. the player being able to ask suspects questions, having different endings based on who was accused, etc.) would improve the experience. 

## Wins

The thing I’m most proud of is definitely producing a complete, functioning game. As I mentioned before in opportunities, there are many ways the game could be improved to make it play more like an actual murder mystery game. However I’m proud of how it turned out and the fact that, even though there’s only one relatively simple case, there’s still proper contradictions to statements and an actual solution. Also, there’s a lot of different parts (like the different files, all the functions, etc.) and getting everything connected and working together was quite challenging, so being able to bring all those parts together into a functioning game is something I’m proud of.


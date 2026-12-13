# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 08: Git & GitHub (Session 08)
# ============================================================
#
#  Name            :
#  GitHub username :
#  Date            :
#
#  ⚠ BEFORE YOU START
#  Practise the Session 08 examples and the Week 4 Reference Guide
#  first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_08.py   (no spaces)
#                    e.g. ali_raza_task_08.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 11 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================
#
#  📂 WHAT YOU NEED
#  Git installed (check with: git --version) and a free GitHub
#  account. Most of this task happens in the TERMINAL and on
#  GitHub. In this file, you answer questions and paste what
#  you did into the variables below, so the file still runs.
#
#  This is the LAST task file. After this, your repo should
#  hold task 01 to task 08, a README.md and a .gitignore.
# ============================================================

# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Put the commands in order, then predict
# ------------------------------------------------------------
# You just finished task_08.py. Put these in the right order:
#   A) git push
#   B) git add task_08.py
#   C) git status
#   D) git commit -m "Add task 08"

ex1_order = ""          # e.g. "A, B, C, D"

# Predict:
# 1. What does git status say right after git init in a
#    folder with 2 files?
# 2. You commit but don't push. Is the change on GitHub?
# 3. What does the dot mean in git add . ?

ex1_answer_1 = ""
ex1_answer_2 = ""
ex1_answer_3 = ""

ex1_order = "C, B, D, A"

ex1_answer_1 = "Two untracked files and no commits yet."

ex1_answer_2 = "No. The commit is only saved locally until git push."

ex1_answer_3 = "The dot stages changes in the current folder and its subfolders."
# ------------------------------------------------------------
# Exercise 2: What went wrong?
# ------------------------------------------------------------
# For each error, write WHY it happened and the command that
# fixes it.
#
# Error 1:  $ git commit -m "Add task"
#           Author identity unknown
#
# Error 2:  $ git push -u origin main
#           error: src refspec main does not match any
#
# Error 3:  $ git add .
#           fatal: not a git repository
#
# Error 4:  $ git push
#           ! [rejected] main -> main (fetch first)

ex2_error_1 = ""
ex2_error_2 = ""
ex2_error_3 = ""
ex2_error_4 = ""


# Exercise 2: What went wrong?

# Error 1: Author identity unknown
ex2_error_1 = "Git does not know the user name and email. Fix: Configure git user.name and user.email."

# Error 2: src refspec main does not match any
ex2_error_2 = "The main branch does not exist or has no commits. Fix: Make an initial commit and check the branch name."

# Error 3: Not a git repository
ex2_error_3 = "The folder is not a Git repository. Fix: Open the correct repository folder or use git init for a new repository."

# Error 4: Push rejected (fetch first)
ex2_error_4 = "GitHub has commits missing locally. Fix: Run git pull --rebase origin main, resolve any conflicts, then git push."


# ------------------------------------------------------------
# Exercise 3: Build your repo (done live in the session)
# ------------------------------------------------------------
# Follow the "Build together" steps from the slides:
#   git init -> git add . -> git commit -m "..." ->
#   git remote add origin <URL> -> git branch -M main ->
#   git push -u origin main
# Then paste your repo link here.

repo_link = "https://github.com/rabbiaammer/bioskills_codestart_batch_01"

# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Push everything
# ------------------------------------------------------------
# Make sure task_01 to task_08 are ALL in your repo, pushed
# with git (not only uploaded on the website).
# List the file names you can see on your GitHub repo page.


# Task 1: Push everything

t1_files_in_repo = [
    "rabia_ammer_task_01.py",
    "rabia_ammer_task_02.py",
    "rabia_ammer_task_03.py",
    "rabia_ammer_task_04.py",
    "rabia_ammer_task_05.py",
    "rabia_ammer_task_06.py",
    "rabiaammer_task_07.py",
    "rabiaammer_task_08.py"
]

# ------------------------------------------------------------
# Task 2: README.md
# ------------------------------------------------------------
# Create README.md in your repo with:
#   - a title (# ...)
#   - one line about CodeStart and who you are
#   - a list of your tasks (- Task 01: ...)
#   - one link (your LinkedIn or the BioSkillz website)
# Commit and push it, then check that GitHub shows it under
# your files. Paste the FIRST line of your README here.

t2_readme_title = "# BioSkillz CodeStart - Python Foundations"


# ------------------------------------------------------------
# Task 3: Your history
# ------------------------------------------------------------
# Make at least 3 commits with CLEAR messages (start with a
# verb: Add, Fix, Update). Then run:
#     git log --oneline
# and paste the output between the triple quotes.


t3_git_log = """
ab07461 Update course README
b31513e Add task_07 and task_08
c67aeb9 week_04_tasks
0b130dc week_03_tasks
"""



# ------------------------------------------------------------
# Task 4: .gitignore
# ------------------------------------------------------------
# Add a .gitignore file to your repo that skips at least:
#     __pycache__/
#     .venv/
# Commit and push it. Paste its contents here.


# Task 4: .gitignore

t4_gitignore = """
__pycache__/
.venv/
"""



# ------------------------------------------------------------
# Task 5: Clone test
# ------------------------------------------------------------
# 1. Clone your repo into a NEW folder:
#        git clone <your repo URL>
# 2. Edit any file in the cloned copy (e.g. add a line to
#    README.md).
# 3. git add, git commit, git push from the cloned folder.
# 4. Check the change on GitHub.
# Write the exact commands you used, one per line.



# Task 5: Clone test

t5_commands = """
cd /d "%USERPROFILE%\\Desktop"
git clone https://github.com/rabbiaammer/bioskills_codestart_batch_01.git codestart-clone-test
cd codestart-clone-test
notepad README.md
git status
git add README.md
git commit -m "Update README after clone test"
git push origin main
"""


# ------------------------------------------------------------
# Summary: run this file to check your answers are filled in
# ------------------------------------------------------------
answers = {
    "Exercise 1 order": ex1_order,
    "Repo link": repo_link,
    "README title": t2_readme_title,
    "Git log": t3_git_log.strip(),
    ".gitignore": t4_gitignore.strip(),
    "Clone commands": t5_commands.strip(),
}
for label, value in answers.items():
    status = "done" if value else "MISSING"
    print(f"{label:<18} {status}")
print("Task files listed:", len(t1_files_in_repo), "of 8")




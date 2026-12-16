# SQL judge for [Dodona](https://dodona.ugent.be/)

> The SQL-judge compares a student's solution based on the result, so the students' query does not have to be the same as the query of the model solution, as long as the result is the same. For each exercise a database must be provided and for queries it is sufficient to provide an example query in order to test submitted solutions. The SQL judge supports both query evaluation (DML) and structural database building (DDL).
>
> In addition, the judge also analyzes the SQL query itself and points out possible errors.
> The differences between the two tables of the generated results and the expected results are shown with the necessary formatting in Dodona's feedback.
>
> ![judge-sql](judge-sql.png)
>
> This Dodona course contains some sample exercises that were used in developing the HTML judge:
>
> * https://dodona.ugent.be/en/courses/699/
>
> There are a number of sample exercises on Dodona's sample exercises repository to demonstrate the use of the judge:
>
> * https://github.com/dodona-edu/example-exercises
>

[![GitHub branch](https://img.shields.io/github/checks-status/dodona-edu/judge-sql/main)](https://github.com/dodona-edu/judge-sql/actions?query=branch%3Amain)
[![codecov](https://codecov.io/gh/dodona-edu/judge-sql/branch/main/graph/badge.svg?token=yqUL5ee6tA)](https://codecov.io/gh/dodona-edu/judge-sql)
[![CodeQL](https://github.com/dodona-edu/judge-sql/actions/workflows/codeql.yml/badge.svg)](https://github.com/dodona-edu/judge-sql/actions/workflows/codeql.yml)
[![Python 3.15](https://img.shields.io/badge/python-3.15-green.svg)](https://www.python.org/downloads/release/python-3150/)

## Judge features

- Comparison based on solution query
- SQLite database per exercise
- Automatic detection if order needs to be checked
- Support for read and write operations
- Automatic distinction between read and write operations
- Option to execute same queries on multiple databases
- Support for multiple queries in one exercise
- Allow submitted query to return columns in different order than the solution
- Feedback in language of user (Dutch or English)
- Optional [database and solution per language](#exercises-in-more-than-one-language), so one exercise can serve an English and a Dutch course
- Extensive [customization possible in `config.json`](#optional-evaluation-settings-in-configjson)
- Elaborate [feedback](#feedback)

### Feedback

- Syntax errors
- Comparison between row count and column count between solution and submission
- Unnecessary sorts (student query should be sorted when solution query is and vice versa)
- Correct records but wrong order
- Data types
- Number of queries
- Only same type of query as solution is allowed
- Differences between submission and solution table are highlighted
- ...

## Table of Contents
* [Recommended exercise directory structure](#recommended-exercise-directory-structure)
* [Recommended `dirconfig.json`](#recommended--dirconfigjson-)
* [Recommended `config.json` (example with default settings)](#recommended--configjson---example-with-default-settings-)
* [Optional `evaluation` settings in `config.json`](#optional--evaluation--settings-in--configjson-)
  + [Regex match settings](#regex-match-settings)
  + [Example of modified settings](#example-of-modified-settings)
* [Exercises in more than one language](#exercises-in-more-than-one-language)
* [Generator scripts](#generator-scripts)
  + [Generate empty database with Python script](#generate-empty-database-with-python-script)
  + [Generate database based on changes from previous exercises from scratch](#generate-database-based-on-changes-from-previous-exercises-from-scratch)
  + [Generate updated database based with changes from previous exercises](#generate-updated-database-based-with-changes-from-previous-exercises)
  + [Generate the database for another language](#generate-the-database-for-another-language)
* [Recommended database tools for SQLite](#recommended-database-tools-for-sqlite)
* [How to generate a database diagram with table relationships?](#how-to-generate-a-database-diagram-with-table-relationships-)
  + [Add database schema overview to each exercise](#add-database-schema-overview-to-each-exercise)
* [Testing](#testing)
* [Contributors](#contributors)

## Recommended exercise directory structure

> [More info about repository directory structure](https://docs.dodona.be/en/references/repository-directory-structure/#example-of-a-valid-repository-structure)

Add your solution file (`solution.sql`) and database(s) (`.sqlite`) to the **`evaluation`** folder. The `solution.sql`
file can contain multiple queries. You can define a different name for the solution in the `config.json` file. If you
add multiple databases, the queries will be executed on all databases. The names of the databases don't matter, except
for language suffixes such as `.en`, `.nl` and `.fr` (see [Exercises in more than one language](#exercises-in-more-than-one-language)).
Absolute necessary files are marked with `▶` in the tree structure below.

```text
+-- README.md                            # Optional: Describes the repository
+-- dirconfig.json                       # Shared config for all exercises in subdirs
+-- 📂public                            # Optional: Contains files that belong to the course or series
|   +-- database_diagram.png             # Optional: A database diagram image to reuse throughout the course
+-- 📂sql-exercises                     # We could group exercises in a folder
|   +-- 📂first_select_query            # Folder name for the exercise
|   |   +-- config.json                  # ▶ Configuration of the exercise (explained later)
|   |   +-- 📂evaluation                # -- 🔽️ ADD YOUR DATABASE AND SOLUTION HERE 🔽 --
|   |   |   +-- my_database.sqlite       # ▶ The database file
|   |   |   +-- my_database.nl.sqlite    # Optional: The database for Dutch courses
|   |   |   +-- solution.sql             # ▶ The SQL model solution file
|   |   |   +-- solution.nl.sql          # Optional: The SQL model solution file for Dutch courses
|   |   +-- 📂solution                  # Optional: This will be visible in Dodona for teachers
|   |   |   +-- solution.sql             # Optional: The SQL model solution file
|   |   +-- 📂preparation               # Optional folder
|   |   |   +-- generator.py             # Optional: Script to generate database
|   |   +-- 📂description               #
|   |       +-- description.en.md        # ▶ The description in English
|   |       +-- description.nl.md        # Optional: The description in Dutch
|   |       +-- 📂media                 # Optional folder
|   |       |   +-- some_image.png       # Optional: An image used in the description
|   |       +-- 📂boilerplate           # Optional folder
|   |           +-- boilerplate          # Optional: loaded automatically in submission text area
|   :
:
```

## Recommended `dirconfig.json`

> [More info about exercise directory structure](https://docs.dodona.be/en/references/exercise-directory-structure/)

```json
{
  "type": "exercise",
  "programming_language": "sql",
  "access": "public",
  "evaluation": {
    "handler": "sql",
    "time_limit": 10,
    "memory_limit": 100000000
  },
  "labels": ["sqlite", "database"],
  "author": "Firstname Lastname <firstname_lastname@ugent.be>",
  "contact": "firstname_lastname@ugent.be"
}
```

## Recommended `config.json` (example with default settings)

```json
{
  "description": {
    "names": {
      "nl": "Mijn eerste databank oefening",
      "en": "My first database exercise"
    }
  },
  "type": "exercise",
  "programming_language": "sql", 
  "access": "public",
  "labels": ["sqlite", "database"],
  "evaluation": {
    "handler": "sql"
  }
}
```

## Optional `evaluation` settings in `config.json`

If these settings are not defined, the default value is chosen.

| Evaluation setting                     | Description                                                                                                                 | Possible values     | Default                                             |
| -------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- | ------------------- | --------------------------------------------------- |
| `solution_sql`                         | Relative path to solution SQL file.                                                                                         | path                | `./solution.sql`                                    |
| `database_files`                       | List of database files in custom order. If not provided, the files are loaded alphabetically from `database_dir`.           | list / not provided | not provided                                        |
| `database_dir`                         | Relative path to database directory.                                                                                        | path                | `.`                                                 |
| `max_rows`                             | Maximal number of rows shown.                                                                                               | int                 | 100                                                 |
| `semicolon_warning`                    | Show warning if there isn't a semicolon at the end of each query.                                                           | `true`/`false`      | `true`                                              |
| `order_unordered_rows`                 | Sort a query without `ORDER BY` in ascending order before compairing the results.                                                             | `true`/`false`      | `false`                                             |
| `strict_identical_order_by`            | If solution (doesn't) contain(s) `ORDER BY`, student queries also (don't) have to contain it.                               | `true`/`false`      | `true`                                              |
| `allow_different_column_order`         | Allow submitted query to return columns in different order than the solution.                                               | `true`/`false`      | `true`                                              |
| `pragma_startup_queries`               | Run the provided PRAGMA queries on all test databases before starting the tests.                                            | string              | `""`                                                |
| `pre_execution_forbidden_symbolregex`  | Disallow the usage of some word groups in queries (check runs before query execution).                                      | list of regex       | `[".*sqlite_(temp_)?(master\|schema).*", "pragma"]` |
| `pre_execution_mandatory_symbolregex`  | Require the usage of some word groups in queries (check runs before query execution).                                       | list of regex       | `[]`                                                |
| `pre_execution_forbidden_fullregex`    | Disallow the query to match the provided regex (check runs before query execution).                                         | list of regex       | `[]`                                                |
| `pre_execution_mandatory_fullregex`    | Require the query to match the provided regex (check runs before query execution).                                          | list of regex       | `[]`                                                |
| `post_execution_forbidden_symbolregex` | Disallow the usage of some word groups in queries (check runs after query execution and only if all other tests succeeded). | list of regex       | `[]`                                                |
| `post_execution_mandatory_symbolregex` | Require the usage of some word groups in queries (check runs after query execution and only if all other tests succeeded).  | list of regex       | `[]`                                                |
| `post_execution_forbidden_fullregex`   | Disallow the query to match the provided regex (check runs after query execution and only if all other tests succeeded).    | list of regex       | `[]`                                                |
| `post_execution_mandatory_fullregex`   | Require the query to match the provided regex (check runs after query execution and only if all other tests succeeded).     | list of regex       | `[]`                                                |

### Regex match settings

The `pre_execution_forbidden_symbolregex`, `pre_execution_mandatory_symbolregex`, `pre_execution_forbidden_fullregex`, `pre_execution_mandatory_fullregex`, `post_execution_forbidden_symbolregex`, `post_execution_mandatory_symbolregex`, `post_execution_forbidden_fullregex` and `post_execution_mandatory_fullregex` regex lists can be used to set extra checks for the submission query.
The `..._symbolregex` lists are used to check each individual "symbol" (these symbols are detected by sqlparse library, examples are `not like`, `users` and `'String value'`).
All regular expressions are used in a case-insensitive way, and a full match is performed (no `^` and `$` required).

For the example query `SELECT \* FROM users WHERE name = 'test';`:
| Field                       | Value         | No error✅ / Error❌ | Reason                  |
| --------------------------- | ------------- | :----------------: | ----------------------- |
| `..._forbidden_symbolregex` | ["users"]     | ❌                  | symbol found            |
| `..._mandatory_symbolregex` | ["customers"] | ❌                  | symbol not found        |
| `..._forbidden_fullregex`   | [".*"]        | ❌                  | a full match            |
| `..._mandatory_fullregex`   | ["select"]    | ❌                  | not a full match        |
| `..._forbidden_symbolregex` | ["test"]      | ✅                  | not a full match        |
| `..._mandatory_symbolregex` | [".test."]    | ✅                  | symbol found (`'test'`) |
| `..._forbidden_fullregex`   | ["insert .*"] | ✅                  | not a full match        |
| `..._mandatory_fullregex`   | ["select .*"] | ✅                  | full match              |

### Example of modified settings

```json
{
  ...
  "evaluation": {
    "solution_sql": "./my_answers.sql",
    "database_dir": "./databases/",
    "max_rows": 80,
    "semicolon_warning": false,
    "strict_identical_order_by": false,
    "allow_different_column_order": false
  },
  ...
}
```

or

```json
{
  ...
  "evaluation": {
    "solution_sql": "./mijn_oplossing.sql",
    "database_files": [
      "./databases/database2.sqlite",
      "./databases/database1.sqlite"
    ],
    "max_rows": 80,
    "semicolon_warning": false,
    "strict_identical_order_by": false,
    "allow_different_column_order": false,
    "post_execution_forbidden_symbolregex": ["dummy", ".*like.*"], 
    "pragma_startup_queries": "PRAGMA case_sensitive_like=ON;"
  },
  ...
}
```

## Exercises in more than one language

An exercise can have a database and a model solution per language, so an English and a Dutch course can share the same
exercises while the table and column names match the teaching language. Files are selected by a suffix before the
extension, like `description.nl.md`. A language suffix is a two-letter language code such as `en`, `nl` or `fr`. The
files without a suffix are the default for every language without its own files, and can be in any language.

Dodona sends the language to the judge: the language of the course, or the language in which the student uses Dodona if
the course has none. Dodona normally sends a language in which the exercise has a description, so the Dutch files
also need a `description.nl.md`. Set the language of each course in its course settings. Outside a course, the language
chosen on the exercise page counts.

- **Solution:** for Dutch submissions the judge uses `solution.nl.sql` if it exists, otherwise `solution.sql`. The same
  goes for a solution file with another name set in `config.json`.
- **Databases in the `evaluation` folder:** if there are `*.<language>.sqlite` files for the language of the submission,
  the judge uses exactly those. Otherwise it uses the `*.sqlite` files without a language suffix. Files with the suffix
  of another language are never used. The names can differ between languages. Don't use a name like
  `school.db.sqlite`, as `db` would count as a language; `data.v2.sqlite` has no language suffix.
- **Databases listed in `database_files`:** each listed file is replaced by its language version
  (`database1.sqlite` becomes `database1.nl.sqlite`) if that exists, otherwise the listed file is used.

Every language needs all of its databases, and its own solution when the names differ. The regex settings in
`config.json` apply to every language. The feedback texts of the judge exist in English and Dutch only, and other
languages get English.

```text
📂evaluation
+-- astronauts.sqlite         # Used by English courses
+-- astronauten.nl.sqlite     # Used by Dutch courses
+-- solution.sql              # Used by English courses
+-- solution.nl.sql           # Used by Dutch courses
```

## Generator scripts

SQLite databases can be made with a Python 3.9 script. Place the script (e.g. `generator.py`) in the `preparation`
folder.

### Generate empty database with Python script

This example creates an empty database in the `evaluation` folder.

```python
# Import the sqlite3 module from the Python Standard Library
import sqlite3

# Create the database file and create a cursor object
connection = sqlite3.connect("../evaluation/empty.sqlite")
cursor = connection.cursor()

# Define and execute an SQL command to create an empty database
sql_command_create_dummy_table = """CREATE TABLE dummy_table(dummy_field int);"""
sql_command_remove_dummy_tabel = """DROP TABLE dummy_table;"""
cursor.execute(sql_command_create_dummy_table)
cursor.execute(sql_command_remove_dummy_tabel)

# Commit changes and close the connection to the database file
connection.commit()
connection.close()
```

### Generate database based on changes from previous exercises from scratch

Place the `previous_solution.sql` in the `preparation` folder. Use this script if you want to start with an empty database (overwrites existing database) and update it with the results of previous exercises (only applicable for write queries). After creation, contents and schema of newly created database is printed.

<details>
  <summary>Click <b>here</b> to show the code.</summary>

```python
import os
import sqlite3
from sqlite3 import OperationalError

import pandas as pd


def execute_sql_from_file(filename: str):
    with open(filename, "r") as file:
        sql_file = file.read()

    sql_commands = sql_file.split(";")

    for command in sql_commands:
        try:
            cursor.execute(command)
        except OperationalError as msg:
            print("Command skipped: ", msg)


db_filename = "../evaluation/YOUR_DATABASE.sqlite"  # Change

if os.path.exists(db_filename):
    os.remove(db_filename)

connection = sqlite3.connect(db_filename)
cursor = connection.cursor()

execute_sql_from_file("previous_solution.sql")

# Print contents and properties of YOUR_TABLE_NAME
table_name = "YOUR_TABLE_NAME"  # Change
print(pd.read_sql(f"SELECT * FROM {table_name};", connection))
print(pd.read_sql(f"PRAGMA TABLE_INFO({table_name});", connection))

connection.commit()
connection.close()
```

</details>

### Generate updated database based with changes from previous exercises

Place the `previous_solution.sql` and the original database in the `preparation` folder. Use this script if you want to update an existing
database (only applicable for write queries). The updated database will be in the `evaluation` folder.

<details>
  <summary>Click <b>here</b> to show the code.</summary>

```python
import os
import sqlite3
from sqlite3 import OperationalError

import pandas as pd


def execute_sql_from_file(filename: str):
    with open(filename, "r") as file:
        sql_file = file.read()

    sql_commands = sql_file.split(";")

    for command in sql_commands:
        try:
            cursor.execute(command)
        except OperationalError as msg:
            print("Command skipped: ", msg)


original_db = "./MY_ORIGI_DB.sqlite"  # Change
modified_db = "../evaluation/MY_NEW_DB.sqlite"  # Change

if os.path.exists(modified_db):
    os.remove(modified_db)

# Copy original database
con = sqlite3.connect(original_db)
bck = sqlite3.connect(modified_db)
con.backup(bck)
bck.close()
con.close()

connection = sqlite3.connect(modified_db)
cursor = connection.cursor()

execute_sql_from_file("previous_solution.sql")

# Print contents and properties of YOUR_TABLE_NAME
table_name = "YOUR_TABLE_NAME"  # Change
print(pd.read_sql(f"SELECT * FROM {table_name};", connection))
print(pd.read_sql(f"PRAGMA TABLE_INFO({table_name});", connection))

connection.commit()
connection.close()
```

</details>

### Generate the database for another language

Keep one database as the only source and generate the others from it. This example makes a Dutch database from an English
one: it copies the database and renames the tables and columns with `ALTER TABLE`. Fill in the rename map.

<details>
  <summary>Click <b>here</b> to show the code.</summary>

```python
import sqlite3
import sys

# {old table name: (new table name, {old column name: new column name})}
RENAMES = {
    "astronauts": ("astronauten", {"name": "naam", "country": "land"}),  # Change
}

source, target = sys.argv[1:3]  # e.g. astronauts.sqlite astronauten.nl.sqlite

source_con = sqlite3.connect(f"file:{source}?mode=ro", uri=True)
target_con = sqlite3.connect(target)
source_con.backup(target_con)
source_con.close()

for old_table, (new_table, columns) in RENAMES.items():
    for old_column, new_column in columns.items():
        target_con.execute(f'ALTER TABLE "{old_table}" RENAME COLUMN "{old_column}" TO "{new_column}"')
    if new_table != old_table:
        target_con.execute(f'ALTER TABLE "{old_table}" RENAME TO "{new_table}"')

target_con.commit()
target_con.close()
```

</details>

## Recommended database tools for SQLite

- [DB Browser for SQLite](https://sqlitebrowser.org/dl/) (free and open source)
- [DbVisualizer free version](https://www.dbvis.com/download/)
- [PyCharm Professional](https://www.jetbrains.com/pycharm/) ([free for students and teachers](https://www.jetbrains.com/community/education/#students))

## How to generate a database diagram with table relationships?

- Database diagram with **DbVisualizer**

> - `Tools` (in menu bar at the top) > `Connection Wizard...`
> - Enter connection alias: e.g. `my_database` > `Next >`
> - Select Database Driver > `SQLite` > `Next >`
> - Path to Database in `Database file name`: e.g. `C:\Users\YOUR_NAME\PycharmProjects\YOUR_PROJECT\YOUR_FOLDER\YOUR_EXERCISE\evaluation\my_database.sqlite` > `Finish`
> - Locate **Tables** in the Databases tab tree > Double click it > `Open Object`
> - **References** > Layout: `Hierarchical`
> - Fourth icon `Export graph to file` > Output format: `PNG` > `Next >`
> - Choose a folder > `Export`
>
> _[More info](http://confluence.dbvis.com/display/UG100/Viewing+Table+Relationships)_

- Database diagram with **PyCharm Professional**

> _[More info](https://www.jetbrains.com/help/pycharm/creating-diagrams.html)_

### Add database schema overview to each exercise

1. Make sure there is a database icon (e.g. [database information icon](https://thenounproject.com/term/database/1211369/)) and
   an [image of database schema](#recommended-database-tools-for-sqlite) in the [`public` folder](https://docs.dodona.be/en/references/repository-directory-structure/) of your repository.
2. Click your repository on https://dodona.ugent.be/en/repositories/.
3. Scroll to the bottom to **Public files**.
4. Copy the links (e.g. https://dodona.ugent.be/nl/repositories/NUMBER/public/YOUR_IMAGE.png)
5. Fill in a template of your choice below and put it in the description of each exercise.

#### Icon which shows database diagram on click

- Markdown (recommended)

```markdown
![Database schema](LINK_TO_DATABASE_ICON){:data-large="LINK_TO_DATABASE_SCHEMA_OVERVIEW"}{:style="float: right"}
```

- HTML

```html
<img
  alt="Database schema"
  src="LINK_TO_DATABASE_ICON"
  data-large="LINK_TO_DATABASE_SCHEMA_OVERVIEW"
  style="float: right"
/>
```

#### Text link which shows database diagram on click

- Markdown (recommended)

```markdown
[Show database schema](LINK_TO_DATABASE_SCHEMA_OVERVIEW){: .dodona-lightbox}{: data-caption="Show database schema"}
```

- HTML

```html
<a
  href="LINK_TO_DATABASE_SCHEMA_OVERVIEW"
  class="dodona-lightbox"
  data-caption="Show database schema"
  >Show database schema</a
>
```

## Testing

The following command can be used to run the tests:

```bash
$ devel/run-tests.sh
============================= test session starts ==============================
platform linux -- Python 3.12.9, pytest-9.1.1, pluggy-1.6.0
...
........................................................................ [ 94%]
....                                                                     [100%]
================================ tests coverage ================================
_______________ coverage: platform linux, python 3.12.9-final-0 ________________

Coverage HTML written to dir htmlcov
Coverage XML written to file coverage.xml
============================== 76 passed in 4.85s ==============================
```

## Contributors

- **T. Ramlot**
- B. Willems

_Development funded by the [Faculty of Engineering and Architecture](https://www.ugent.be/ea/en)
of [Ghent University](https://www.ugent.be/en)_

# TOPSIS-Khushnoor-102303219

A professional Python package and web service implementing the **Technique for Order of Preference by Similarity to Ideal Solution (TOPSIS)** for Multi-Criteria Decision Making (MCDM).

## 1. Methodology
The project follows a structured data science pipeline to ensure accurate results and professional delivery:

1. **Data Collection**: Accepts CSV files containing alternatives and multiple criteria.
2. **Pre-processing**: Validates that the number of weights and impacts match the criteria columns.
3. **Model Application**: Calculates the Euclidean distance from the ideal best and worst solutions.
4. **Result Analysis**: Assigns a performance score and generates a final rank.

## 2. Live Links
* **PyPI Package**: [https://pypi.org/project/Topsis-Khushnoor-102303219/](https://pypi.org/project/Topsis-Khushnoor-102303219/)
* **GitHub Repository**: [https://github.com/KKaur170/Topsis-Khushnoor-102303219]

## 3. Features & Interface
The project includes two primary interfaces for flexibility:

### Command Line Interface (CLI)
You can run the package directly from your terminal:
```bash
topsis data.csv "1,1,1,1,1" "+,+,+,-,+" result.csv
```
### Web Service
A modern web interface built with Flask that allows users to process files easily:

Step 1: Upload and Input
Browse your local files and enter the required weights and impacts.
![Home Page](homepage.png)

Step 2: Automated Processing
Once you click submit, the system validates your input and runs the TOPSIS algorithm.
![Form Filled](form_filled.png)

Step 3: Confirmation & Email
You will receive a success message, and the result file will be sent to your inbox.
![Success Message](success_msg.png)

## 4. Sample Input / Output
The system processes data and generates a performance score (P-Score) used for ranking:

| P-Score  | Rank |
|----------|------|
| 0.534277 | 2    |
| 0.308368 | 3    |
| 0.691632 | 1    |

## 5. Local Setup
To run the web service locally:
* Install dependencies: pip install -r requirements.txt
* Navigate to the web_service folder.
* Run the app: python app.py

## License
Distributed under the MIT License.
Author: Khushnoor Kaur
Roll Number: 102303219
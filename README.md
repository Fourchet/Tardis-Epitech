# Tardis Project


## Installation and Usage (Simple)
If you simply wish to try Tardis and don't need to update the dataset, follow this version of the installation and usage guide.
### Step 1: Download files
- Download the ressource files:
	- [cleaned_dataset.csv](./cleaned_dataset.csv)
	- [model.pkl](./model.pkl)
	- [requirements.txt](./requirements.txt)
- Download the Dashboard files:
	- [tardis_dashboard.py](./tardis_dashboard.py)
	- [dashboard_graphs.py](./dashboard_graphs.py)
	- [dashboard_predictions.py](./dashboard_predictions.py)


### Step 2: Create the Python Virtual Environment (vENV) and install Dependencies
- Make sure **python3-pip** is installed on your system (run `sudo apt install python3-pip`). PIP should already be automatically installed if you are on Windows.
- Create the environnement by running `python3 -m venv ./venv`
- Activate the environment by running `source ./venv/bin/activate`
- Install Python Modules (Dependencies) by running `pip install -r requirements.txt`


### Step 3: Run Tardis Dashboard
- While still in the Python vENV, run `streamlit run tardis_dashboard.py`
- Open in your web browser [http://localhost:8502](http://localhost:8502)



<br>



## Installation and Usage (Advanced)
If you wish to use Tardis actively and need to update the dataset then follow this version of the installation and usage guide.
### Step 1: Download files
You either can clone the entire repository or you can download the following files only:
- Download the ressource files:
	- [requirements.txt](./requirements.txt)
- Download the Dashboard files:
	- [tardis_dashboard.py](./tardis_dashboard.py)
	- [dashboard_graphs.py](./dashboard_graphs.py)
	- [dashboard_predictions.py](./dashboard_predictions.py)
- Download the Jupyter files:
	- [tardis_eda.ipynb](./tardis_eda.ipynb)
	- [tardis_model.ipynb](./tardis_model.ipynb)


**Note:** You will need to bring your own `project_dataset.csv` (case sensitive), optionally you can download our sample [project_dataset.csv](./project_dataset.csv) file.  
### Step 2: Create the Python Virtual Environment (vENV) and activating it inside Visual Studio Code
- Make sure **python3-pip** is installed on your system (run `sudo apt install python3-pip`). PIP should already be automatically installed if you are on Windows.
- Open the folder containing all of Tardis' files using [Visual Studio Code](https://code.visualstudio.com/)
- Press `CTRL + SHIFT + P` and look for `>Python: Create Environnement`
VSCode should now have created the vENV and has automatically activated it.


### Step 3: Cleaning up your input CSV
- Open in VSCode [tardis_eda.ipynb](./tardis_eda.ipynb) and click `Run All`, VSCode might ask you to install ipykernel, **accept to install it** and then click if needed `Run All` again.  
Each of the `.ipynb` files automatically install the dependencies for the Tardis project, hence why in the previous step we did not manually install anything using `pip`.  
After running the `.ipynb` file, a new `cleaned_dataset.csv` file should now appear.  


### Step 4: Creating the Pickle Model
- Open in VSCode [tardis_model.ipynb](./tardis_model.ipynb) and click `Run All`  
After running the `.ipynb` file, a new `model.pkl` file should now appear.  


### Step 5: Run Tardis Dashboard
- Press `CTRL + SHIFT + ² (Squared Key)` to open the Terminal within VSCode.
- Run `streamlit run tardis_dashboard.py`
- Open in your web browser [http://localhost:8502](http://localhost:8502)
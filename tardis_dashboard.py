import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import operator 

#Import df
df = pd.read_csv("cleaned_dataset.csv")

#FUNCTIONS FOR GRAPHS

# function that take a bool "all" True or False , if "all" is True it will show a graph retrieving data taking all trains even if they are not delayed 
# else time delay for all trains delayed.
def graph_numberDelayedArrivals_perDelayTime(all : bool):

    #Retrieve a list with all average delays for all delayed trains
    if all :
        x = df["Retard moyen de tous les trains à l'arrivée"].tolist()
    else:
        #Retrieve a list with all average delays for all trains even if there are not delayed
        x = df["Retard moyen des trains en retard à l'arrivée"].tolist()

    x_list = []
    x_count = {}
    y_list = []

    #The logic here is to loop into the list we set and for each rounded delays , we add the value to a dict.
    #If the "value delay" exists in the dict , we add a +1 in the value of the value delay. Else , we set a new key with the "value delay" as key name

    for value in x:
        if round(value) not in x_count:
            x_count[round(value)] = 1
        else:
            x_count[round(value)] += 1

    #Create two list ( x : for every unique time delay | y : for the count of each time delay

    # sets the two list for the axes
    for k, v in x_count.items():
        y_list.append(v)
        x_list.append(k)

    #shows the graphs adapted to parameter(S)
    if all :
        fig,ax = plt.subplots()
        ax.bar(x_list, y_list)
        ax.set_ylim((0,600))
        ax.set_xlim(0,50)
        ax.set_xlabel('Delay time (in minutes)')
        ax.set_ylabel('Number of all arrivals (per lines)')
        return fig
    else:
        fig,ax = plt.subplots()
        ax.bar(x_list, y_list)
        ax.set_ylim((0,170))
        ax.set_xlim((0,140))
        ax.set_xlabel("Delay time (in minutes)")
        ax.set_ylabel('Number of delayed arrivals (per lines)')
        return fig
    

# function that take a bool "all" and "Departure" True or False , if "all" is True it will show a graph retrieving data taking all trains even if they are not delayed 
# else time delay for all trains delayed.
# If "Departure" is True, it takes the column "Gare de départ", else takes "Gare d'arrivée"
def graph_timeDelay_perStations(Departure: bool, all: bool): 

    dict_count = {}
    dict_delay_per_station = {}
    #for every rows in dataframe
    for row in df.itertuples():

        # sets the column that the function will take for the state of the station (departure or arrival stations)
        if Departure:
            station_state = row[3]
        else:
            station_state = row[4]
        
        # sets the column that the function will take for the trains' delays ( all trains or just delayed trains )
        if all:
            column_taken = row[15]
        else:
            column_taken = row[14]

        # check if station_state (= Gare d'arrivée or Gare de départ) is in our dict_delay_per_station ( that for every key (station's name), set the average time delay ( 'column_taken' ) for the station) , if yes take the old value for the key + the new average time delay, else set a new key as the station's name and set the average time delay we have as the value

        # check if station_state] (= Gare d'arrivée or Gare de départ) is in our dict_count that count for every station's name how many occurences we have, if yes +1 the value of the station_state , if not set a new key as the station's name and set "1" as the value 
        if station_state not in dict_delay_per_station.keys():
            dict_delay_per_station[station_state] = column_taken
            dict_count[station_state] = 1
        else:
            dict_delay_per_station[station_state] += column_taken
            dict_count[station_state] += 1

    #Now for every key and value , rounds the average of value by the count in dict_count for each stations
    for k, v in dict_delay_per_station.items():
        dict_delay_per_station[k] = round(v / dict_count[k])


    # sets the two list for the axes
    x_ax = []
    y_ax = []
    sorted_dict = dict(sorted(dict_delay_per_station.items(), key=(operator.itemgetter(1)) ) )
    for k, v in sorted_dict.items():
        x_ax.append(k)
        y_ax.append(v)

    # shows the graphs adapted to parameter(s)
    if all :
        fig,ax= plt.subplots(figsize =(10, 7))
        ax.bar(x_ax, y_ax)
        ax.set_ylim((0,17.5))
        ax.set_ylabel("Average cumulated delay for all trains")
        if Departure :
            ax.set_xlabel("Departure Stations")
        else:
            ax.set_xlabel("Arrival Stations")
        ax.tick_params(axis="x",labelsize=8)
        plt.xticks(rotation=90)
        return fig
    else:
        fig, ax = plt.subplots(figsize =(10, 7))
        ax.bar(x_ax, y_ax)
        ax.set_ylim((0,60))
        ax.set_ylabel("Average cumulated delay for delayed trains")
        if Departure:
            ax.set_xlabel("Departure Stations")
        else:
            ax.set_xlabel("Arrival Stations")
        ax.tick_params(axis="x",labelsize=8)
        plt.xticks(rotation=90)
        return fig


#DASHBOARD

st.title("Trains' delays predictions dashboard")
st.header("About SNCF Trains dataset")

# shows the filters on the left part
with st.sidebar:    
    st.header("Graphs filters", divider=True)
    choice_graph = st.selectbox("Which graph do you want to see ? ", ["Distributions" , "Comparisons"])

    if choice_graph == "Distributions":
        parameter = st.selectbox("Do you want to see a distribution about time delays on all trains (True) or only time delays on delayed trains (False) ?", ["True", "False"])

    elif choice_graph == "Comparisons":
        parameter1 = st.selectbox("Do you want to see a comparisons where stations are departure (True) or arrival (False) ?", ["True", "False"])
        parameter2 = st.selectbox("Do you want to see a comparisons about time delays on all trains (True) or only time delays on delayed trains (False) ?", ["True", "False"])


# shows graph on the right side

if choice_graph == "Distributions":
    # Logic that explains / prints every differents graph
    if parameter == "True":
        fig = graph_numberDelayedArrivals_perDelayTime(True)
        st.write("True")
    elif parameter == "False":
        fig = graph_numberDelayedArrivals_perDelayTime(False)
        st.write("False")
    st.pyplot(fig)

elif choice_graph == "Comparisons":
    # Logic that explains / prints every differents graph
    if parameter1 == "True" and parameter2 == "True":
        fig = graph_timeDelay_perStations(True, True)
        st.write(" ")
    elif parameter1 == "True" and parameter2 == "False":
        fig = graph_timeDelay_perStations(True, False)
        st.write(" ")
    elif parameter1 == "False" and parameter2 == "True":
        fig = graph_timeDelay_perStations(False, True)
        st.write(" ")
    elif parameter1 == "False" and parameter2 == "False":
        fig = graph_timeDelay_perStations(False, False)
        st.write(" ")
    st.pyplot(fig)
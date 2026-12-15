
import pandas as pd  
import matplotlib.pyplot as plt  


def matplotlib_plots(df):

    variables = ["Length", "A", "C", "G", "T", "CE", "Introns"]

    for variable in variables:  # Create a bar plot for each variable
        plt.figure()
        plt.bar(df["Species"], df[variable])
        plt.title(variable + " of different species")
        plt.xlabel("Species")
        plt.ylabel(variable)
        plt.xticks(rotation=45)
        plt.tight_layout()  ## Adjust spacing to prevent labels from overlapping
        plt.show()

    # CE and Introns together
    x = range(len(df))
    width = 0.4        # controls how wide each bar is

    plt.figure()
    plt.bar([i - width/2 for i in x], df["CE"], width, label="CE")  ## width/2 is used to move the CE bar slightly to the left.
    plt.bar([i + width/2 for i in x], df["Introns"], width, label="Introns")  ## moves the Introns bar slightly to the right.
    plt.title("CE and Introns")
    plt.xlabel("Species")
    plt.ylabel("Number")
    plt.xticks(x, df["Species"], rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.show()

    # Six pie plots for AT and CG ratios
    fig, axes = plt.subplots(2, 3, figsize=(12, 8))
    axes = axes.flatten() # Convert the 2D array of plots into a 1D array so we can loop with one index
            # axes = [
            # [plot1, plot2, plot3],
            # [plot4, plot5, plot6]
            # ]

    for i in range(6):
        at = df.loc[i, "AT %"]
        cg = df.loc[i, "CG %"]
        species = df.loc[i, "Species"]  # Get species name

        axes[i].pie([at, cg], autopct="%1.1f%%")
        axes[i].set_title(species)

    plt.tight_layout()
    plt.show()


def pandas_plots(df):

    # Bar plots for each variable using Pandas
    df.plot(kind="bar", x="Species", y="Length")
    df.plot(kind="bar", x="Species", y="A")
    df.plot(kind="bar", x="Species", y="C")
    df.plot(kind="bar", x="Species", y="G")
    df.plot(kind="bar", x="Species", y="T")
    df.plot(kind="bar", x="Species", y="CE")
    df.plot(kind="bar", x="Species", y="Introns")

    # CE and Introns together
    df.plot(kind="bar", x="Species", y=["CE", "Introns"])

    # Six pie plots using Pandas
    fig, axes = plt.subplots(2, 3, figsize=(12, 8)) #arrange the plots in 2 rows and 3 columns.
    axes = axes.flatten() # Convert the 2D array of plots into a 1D array so we can loop with one index
            # axes = [
            # [plot1, plot2, plot3],
            # [plot4, plot5, plot6]
            # ]

    for i in range(6):  #making a pie plot for each species
        df.loc[i, ["AT %", "CG %"]].plot(kind="pie", ax=axes[i], autopct="%1.1f%%").set(title=df.loc[i, "Species"], ylabel="")   # .loc[] is used to access rows and columns in a DataFrame using their labels.   # autopct="%1.1f%%" displays percentages with 1 decimal place.


    plt.show()


def create_plots():

    df = pd.read_csv("result/results.csv")

    matplotlib_plots(df)
    pandas_plots(df)
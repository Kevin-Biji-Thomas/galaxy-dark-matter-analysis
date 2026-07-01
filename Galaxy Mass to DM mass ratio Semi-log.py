import matplotlib.pyplot as plt
Gmass=[190 , 0.26 , 3.9 , 3.3 , 0.23 , 0.27 , 0.94, 0.81, 11, 9.5, 14 , 25, 11, 6.3, 2.6, 56, 1.3,
   0.91, 1.1, 19, 4.6, 12, 540,  6.5, 420, 44, 6.1, 1.9, 2.3,
   1.2, 93, 6.1, 16, 11, 36, 150, 42 , 17, 7.9, 120, 3.9, 380, 25, 41]
DM_mass=[169, 0.25966,  3.8959, 3.299, 0.22914, 0.269, 0.9363, 0.781, 10.71, 9.21, 11.7,
   24.56, 10.986,5.92, 2.563, 36, 1.281, 0.9021, 1.089,18.77, 3.86, 6.5, 220, 6.35,90, 40.1,
   5.27, 1.851, 2.204, 1.169, 31, 5.9, 15.51, 10.959, 28.4,  82, 32.5, 16.04, 7.49, 117.4,3.886, 337, 19, 40.44]
dm_ratio=[]
for i in range( len(Gmass)):
    k= DM_mass[i]/Gmass[i]
    dm_ratio.append(k)
plt.scatter( Gmass, dm_ratio, c="red")
plt.xlabel("Total Galaxy Mass( 10e6 M)")
plt.ylabel(" Dark Matter Ratio")
plt.yscale("log")
plt.title(" Galaxy mass - Dark matter Ratio(Semi-log)")
plt.show()

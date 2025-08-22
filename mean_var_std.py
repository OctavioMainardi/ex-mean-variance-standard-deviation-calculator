import numpy as np

def calculate(lista):
        # Verifica se a lista possui exatamente 9 elementos
        if len(lista) != 9:
            raise ValueError("List must contain nine numbers.")
        # Converte a lista em um array 3x3 para facilitar os cálculos por linha e coluna
        array = np.array(lista).reshape(3,3)
        axis_mean = np.mean(array, axis=0)
        axis1_mean = np.mean(array, axis=1)
        flattened_mean = np.mean(lista)
        axis_variance = np.var(array, axis=0)
        axis1_variance = np.var(array, axis=1)
        flattened_variance = np.var(lista)
        axis_std = np.std(array, axis=0)
        axis1_std = np.std(array, axis=1)
        flattened_std = np.std(lista)
        axis_max = np.max(array, axis=0)
        axis1_max = np.max(array, axis=1)
        flattened_max = np.max(lista)
        axis_min = np.min(array, axis=0)
        axis1_min = np.min(array, axis=1)
        flattened_min = np.min(lista)
        axis_sum = np.sum(array, axis=0)
        axis1_sum = np.sum(array, axis=1)
        flattened_sum = np.sum(lista)
        
        # Mostra de maneira organizada os resultados em ingles
        calculations = {
            'mean' : [axis_mean.tolist(), axis1_mean.tolist(), flattened_mean],
            'variance' : [axis_variance.tolist(), axis1_variance.tolist(), flattened_variance],
            'standard deviation' : [axis_std.tolist(), axis1_std.tolist(), flattened_std],
            'max' : [axis_max.tolist(), axis1_max.tolist(), flattened_max],
            'min' : [axis_min.tolist(), axis1_min.tolist(), flattened_min],
            'sum' : [axis_sum.tolist(), axis1_sum.tolist(), flattened_sum],
        }
        return calculations
    
print(calculate([0,1,2,3,4,5,6,7,8]))
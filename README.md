# Analyse des Salaires en Data Science

Projet Python réalisé dans le cadre du cours "Python for Data Science" - Toulouse Business School MSc AIBA.

## Description

Ce projet analyse un dataset de salaires dans les domaines de la Data Science. Il permet de visualiser la distribution des salaires et d'explorer les données selon différents critères.

## Dataset

Le fichier `Data_Science_Fields_Salary_Categorization.csv` contient des informations sur :
- Année de travail
- Poste (Data Scientist, Machine Learning Scientist, Big Data Engineer, etc.)
- Niveau d'expérience (MI: Mid-level, SE: Senior, etc.)
- Statut d'emploi
- Salaire en Roupies
- Localisation de l'employé et de l'entreprise
- Taille de l'entreprise
- Ratio de télétravail

## Fonctionnalités

### 1. Chargement et nettoyage des données
- Import du dataset avec pandas
- Nettoyage de la colonne salaire (suppression des virgules)

### 2. Visualisations
- **Histogramme** de la distribution des salaires en Roupies
- **Histogramme** de la distribution des salaires convertis en Euros
- **Graphique à barres** du salaire moyen par niveau d'expérience

### 3. Filtrage des données
- Filtre par salaire élevé (> 10,000,000 roupies)
- Filtre par niveau d'expérience (employés seniors)

### 4. Enrichissement des données
- Conversion des salaires en Euros (taux: 0.0097)
- Classification des salaires en catégories :
  - **Low** : < 500,000 roupies
  - **Medium** : 500,000 - 1,000,000 roupies
  - **High** : > 1,000,000 roupies

### 5. Analyse statistique
- Calcul du salaire moyen par niveau d'expérience

## Prérequis

```bash
pip install pandas matplotlib
```

## Utilisation

```bash
python Peschard_Alex_Projet.py
```

## Technologies utilisées

- Python 3
- pandas
- matplotlib

## Auteur

Alex Peschard - Toulouse Business School

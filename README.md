# Eines Classe

Eines classe es un conjunt d'eines en Python per ajudar al professorat.

## Grups.py

Eina per crear grups. Pots decidir la mida o la quantitat de grups.

### Funcionament

Al iniciar el programa pots pasar 3 arguments:

#### -m/--mida
Aquest argument creara grups amb la mida establerta, en aquest exemple grups de 4 persones.

```bash
python3 grups.py -m 4
```
Output:
```bash
Grup 1: ['Pol Riera', 'Eric Ferrer', 'Martina Miralles', 'Berta Badia']
Grup 2: ['Hugo Hernández', 'Clàudia Casanovas', 'Nil Navarro', 'Ona Oller']
Grup 3: ['Ivet Iglesias', 'Jan Jiménez', 'Carla Camps', 'Dídac Domènech']
Grup 4: ['Elena Esteve', 'Lluc Martí', 'Arnau Aguilar', 'Laia López']
Grup 5: ['Noa Noguera', 'Paula Puig', 'Guillem Gómez', 'Biel Bosch']
Grup 6: ['Marc Mas', 'Gal·la Garcia', 'Júlia Jordà', 'Oriol Ortiz']
```

#### -g/--grups

Aquest argument creara la quantitat de grups establerts, en aquest exemple 5 grups.

```bash
python3 grups.py -g 5
```
Output:
```bash
Grup 1: ['Guillem Gómez', 'Pol Riera', 'Júlia Jordà', 'Ivet Iglesias', 'Martina Miralles']
Grup 2: ['Marc Mas', 'Clàudia Casanovas', 'Lluc Martí', 'Arnau Aguilar', 'Dídac Domènech']
Grup 3: ['Elena Esteve', 'Berta Badia', 'Nil Navarro', 'Ona Oller', 'Eric Ferrer']
Grup 4: ['Oriol Ortiz', 'Hugo Hernández', 'Paula Puig', 'Noa Noguera', 'Carla Camps']
Grup 5: ['Biel Bosch', 'Laia López', 'Gal·la Garcia', 'Jan Jiménez']
```

#### --llavor

Aquest argument es pot fer servir amb -m i -g, serveix per poder reproduïr resultats.

```bash
python3 grups.py -m 4 --lavor 42
```
Output:
```bash
Grup 1: ['Ona Oller', 'Carla Camps', 'Arnau Aguilar', 'Hugo Hernández']
Grup 2: ['Guillem Gómez', 'Ivet Iglesias', 'Elena Esteve', 'Dídac Domènech']
Grup 3: ['Clàudia Casanovas', 'Martina Miralles', 'Laia López', 'Berta Badia']
Grup 4: ['Biel Bosch', 'Gal·la Garcia', 'Lluc Martí', 'Marc Mas']
Grup 5: ['Eric Ferrer', 'Oriol Ortiz', 'Júlia Jordà', 'Pol Riera']
Grup 6: ['Paula Puig', 'Jan Jiménez', 'Noa Noguera', 'Nil Navarro']
```



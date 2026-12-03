import generadores as gen

# ------------------Método de Malla----------------------------
print("\n--- Malla (pocos nodos) ---")
malla_small = gen.grafoMalla(5, 10)

malla_kd_small = malla_small.KruskalD()
malla_ki_small = malla_small.KruskalI()
malla_prim_small = malla_small.Prim()

malla_small.exportar_a_GraphViz("malla_pocos.gv")
malla_kd_small.exportar_a_GraphViz("malla_pocos_kd.gv")
malla_ki_small.exportar_a_GraphViz("malla_pocos_ki.gv")
malla_prim_small.exportar_a_GraphViz("malla_pocos_prim.gv")

print("\n--- Malla (muchos nodos) ---")
malla_big = gen.grafoMalla(25, 20)

malla_kd_big = malla_big.KruskalD()
malla_ki_big = malla_big.KruskalI()
malla_prim_big = malla_big.Prim()

malla_big.exportar_a_GraphViz("malla_muchos.gv")
malla_kd_big.exportar_a_GraphViz("malla_muchos_kd.gv")
malla_ki_big.exportar_a_GraphViz("malla_muchos_ki.gv")
malla_prim_big.exportar_a_GraphViz("malla_muchos_prim.gv")

# ------------------Método Erdos-Renyi-------------------------
print("\n--- Erdos-Renyi (pocos nodos) ---")
erdos_small = gen.grafoErdosRenyi(50, 150)

kd_erdos_small = erdos_small.KruskalD()
ki_erdos_small = erdos_small.KruskalI()
prim_erdos_small = erdos_small.Prim()

erdos_small.exportar_a_GraphViz("erdos_pocos.gv")
kd_erdos_small.exportar_a_GraphViz("erdos_pocos_kd.gv")
ki_erdos_small.exportar_a_GraphViz("erdos_pocos_ki.gv")
prim_erdos_small.exportar_a_GraphViz("erdos_pocos_prim.gv")

print("\n--- Erdos-Renyi (muchos nodos) ---")
erdos_big = gen.grafoErdosRenyi(500, 2000)

kd_erdos_big = erdos_big.KruskalD()
ki_erdos_big = erdos_big.KruskalI()
prim_erdos_big = erdos_big.Prim()

erdos_big.exportar_a_GraphViz("erdos_muchos.gv")
kd_erdos_big.exportar_a_GraphViz("erdos_muchos_kd.gv")
ki_erdos_big.exportar_a_GraphViz("erdos_muchos_ki.gv")
prim_erdos_big.exportar_a_GraphViz("erdos_muchos_prim.gv")

# -------------------Método de Gilbert--------------------------
print("\n--- Gilbert (pocos nodos) ---")
gilbert_small = gen.grafoGilbert(50, 0.12)

kd_gilbert_small = gilbert_small.KruskalD()
ki_gilbert_small = gilbert_small.KruskalI()
prim_gilbert_small = gilbert_small.Prim()

gilbert_small.exportar_a_GraphViz("gilbert_pocos.gv")
kd_gilbert_small.exportar_a_GraphViz("gilbert_pocos_kd.gv")
ki_gilbert_small.exportar_a_GraphViz("gilbert_pocos_ki.gv")
prim_gilbert_small.exportar_a_GraphViz("gilbert_pocos_prim.gv")

print("\n--- Gilbert (muchos nodos) ---")
gilbert_big = gen.grafoGilbert(500, 0.018)

kd_gilbert_big = gilbert_big.KruskalD()
ki_gilbert_big = gilbert_big.KruskalI()
prim_gilbert_big = gilbert_big.Prim()

gilbert_big.exportar_a_GraphViz("gilbert_muchos.gv")
kd_gilbert_big.exportar_a_GraphViz("gilbert_muchos_kd.gv")
ki_gilbert_big.exportar_a_GraphViz("gilbert_muchos_ki.gv")
prim_gilbert_big.exportar_a_GraphViz("gilbert_muchos_prim.gv")

# -------------------Método Geográfico--------------------------
print("\n--- Geografico (pocos nodos) ---")
geo_small = gen.grafoGeografico(50, 0.25)

kd_geo_small = geo_small.KruskalD()
ki_geo_small = geo_small.KruskalI()
prim_geo_small = geo_small.Prim()

geo_small.exportar_a_GraphViz("geo_pocos.gv")
kd_geo_small.exportar_a_GraphViz("geo_pocos_kd.gv")
ki_geo_small.exportar_a_GraphViz("geo_pocos_ki.gv")
prim_geo_small.exportar_a_GraphViz("geo_pocos_prim.gv")

print("\n--- Geografico (muchos nodos) ---")
geo_big = gen.grafoGeografico(500, 0.10)

kd_geo_big = geo_big.KruskalD()
ki_geo_big = geo_big.KruskalI()
prim_geo_big = geo_big.Prim()

geo_big.exportar_a_GraphViz("geo_muchos.gv")
kd_geo_big.exportar_a_GraphViz("geo_muchos_kd.gv")
ki_geo_big.exportar_a_GraphViz("geo_muchos_ki.gv")
prim_geo_big.exportar_a_GraphViz("geo_muchos_prim.gv")

# -------------------Método Barabasi-Albert---------------------
print("\n--- Barabasi-Albert (pocos nodos) ---")
barabasi_small = gen.grafoBarabasiAlbert(50, 3)

kd_barabasi_small = barabasi_small.KruskalD()
ki_barabasi_small = barabasi_small.KruskalI()
prim_barabasi_small = barabasi_small.Prim()

barabasi_small.exportar_a_GraphViz("barabasi_pocos.gv")
kd_barabasi_small.exportar_a_GraphViz("barabasi_pocos_kd.gv")
ki_barabasi_small.exportar_a_GraphViz("barabasi_pocos_ki.gv")
prim_barabasi_small.exportar_a_GraphViz("barabasi_pocos_prim.gv")

print("\n--- Barabasi-Albert (muchos nodos) ---")
barabasi_big = gen.grafoBarabasiAlbert(500, 4)

kd_barabasi_big = barabasi_big.KruskalD()
ki_barabasi_big = barabasi_big.KruskalI()
prim_barabasi_big = barabasi_big.Prim()

barabasi_big.exportar_a_GraphViz("barabasi_muchos.gv")
kd_barabasi_big.exportar_a_GraphViz("barabasi_muchos_kd.gv")
ki_barabasi_big.exportar_a_GraphViz("barabasi_muchos_ki.gv")
prim_barabasi_big.exportar_a_GraphViz("barabasi_muchos_prim.gv")

# -------------------Método Dorogovstev-Mendes------------------
print("\n--- Dorogovstev-Mendes (pocos nodos) ---")
doro_small = gen.grafoDorogovstevMendes(50)

kd_doro_small = doro_small.KruskalD()
ki_doro_small = doro_small.KruskalI()
prim_doro_small = doro_small.Prim()

doro_small.exportar_a_GraphViz("doro_pocos.gv")
kd_doro_small.exportar_a_GraphViz("doro_pocos_kd.gv")
ki_doro_small.exportar_a_GraphViz("doro_pocos_ki.gv")
prim_doro_small.exportar_a_GraphViz("doro_pocos_prim.gv")

print("\n--- Dorogovstev-Mendes (muchos nodos) ---")
doro_big = gen.grafoDorogovstevMendes(500)

kd_doro_big = doro_big.KruskalD()
ki_doro_big = doro_big.KruskalI()
prim_doro_big = doro_big.Prim()

doro_big.exportar_a_GraphViz("doro_muchos.gv")
kd_doro_big.exportar_a_GraphViz("doro_muchos_kd.gv")
ki_doro_big.exportar_a_GraphViz("doro_muchos_ki.gv")
prim_doro_big.exportar_a_GraphViz("doro_muchos_prim.gv")

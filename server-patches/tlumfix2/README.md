# tlumfix2 – poprawka linkowania tlumfix

Znacznik `MT2009_PLUS_TL_FIX2_V1`. `tlumfix` deklarował `Mt2009ShopSignFor` wewnątrz funkcji w `namespace ikashop`, co dawało `ikashop::Mt2009ShopSignFor` i błąd linkera. Ta łatka dodaje deklarację w przestrzeni globalnej i woła `::Mt2009ShopSignFor`. Nakładać zaraz po `tlumfix`.

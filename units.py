class Unit:
    name: str
    def __init__(self, name, factor=None):
        self.name = name
        self.factor = factor
    
    def to_SI(self, F):
        if self.factor:
            return F * self.factor
        return F
    
    def from_SI(self, C):
        if self.factor:
            return C / self.factor
        return C


""" ===== PRESSURE (Pascal) ====="""
if True:
    class PressureUnit(Unit): ...

    class UnitPascal(PressureUnit): ...
    
    class UnitAtmosphere(PressureUnit):
        def to_SI(self, atm):
            return super().to_SI(atm * 101_325)
        
        def from_SI(self, si):
            return super().from_SI(si / 101_325)

    class UnitBar(PressureUnit): 
        def to_SI(self, bar):
            return super().to_SI(bar * 100_000)
        
        def from_SI(self, si):
            return super().from_SI(si / 100_000)

    PASCAL = UnitPascal(name='Pa')
    KILOPASCAL = UnitPascal(name='kPa', factor=1000)

    BAR = UnitBar(name='bar')
    MILIBAR = UnitBar(name='mbar', factor=1e-3)
    KILOBAR = UnitBar(name='kbar', factor=1e+3)
    
    ATMOSPHERE = UnitAtmosphere('Atm')
    
    PRESSURES = [PASCAL, KILOPASCAL, BAR, MILIBAR, KILOBAR, ATMOSPHERE]
    
    
""" ===== VOLUME (m3) ====="""
if True:
    class VolumeUnit(Unit): ...
    
    class UnitCubicMeter(VolumeUnit): ...
    
    class UnitLitre(VolumeUnit):
        
        def to_SI(self, litre):
            return super().to_SI(litre / 1000)
            
        def from_SI(self, si):
            return super().from_SI(si * 1000)
    
    CUBIC_METER = UnitCubicMeter(name = 'm3')
    LITRE = UnitLitre(name='L')
    MILILITRE = UnitLitre(name='mL', factor=1e-3)
    MICROLITRE = UnitLitre(name='uL', factor=1e-6)
    
    VOLUMES = [CUBIC_METER, LITRE, MILILITRE, MICROLITRE]


""" ===== AMOUNT (mole) ====="""
if True:
    class AmountUnit(Unit): ...
    
    class UnitMole(AmountUnit): ...
    
    MOLE = UnitMole(name='mol')
    MOLECULE = UnitMole(name='count', factor=1/6.02214076e23)
    
    AMOUNTS = [MOLE, MOLECULE]


""" ===== TEMPERATURE (Kelvin) ===== """
if True:
    class TemperatureUnit(Unit): ...

    class UnitKelvin(TemperatureUnit): ...

    class UnitCelsius(TemperatureUnit): ...

    class UnitFahrenheit(TemperatureUnit): ...

    KELVIN = UnitKelvin(name='K')
    CELSIUS = UnitCelsius(name='C')
    FAHRENHEIT = UnitFahrenheit(name='F')
    
    TEMPERATURES = [KELVIN, CELSIUS, FAHRENHEIT]

""" ===== TIME (s) ===== """
if True:
    class TimeUnit(Unit): ...

    class UnitSecond(TimeUnit): ...

    class UnitMinute(TimeUnit): ...

    class UnitHour(TimeUnit): ...

    SECOND = UnitSecond(name='s')
    MILISECOND = UnitSecond(name='ms', factor=1e-3)
    MINUTE = UnitMinute(name='min', factor=60)
    HOUR = UnitHour(name='h', factor=3600)

    TIMES = [SECOND, MINUTE, HOUR]


""" ===== ABSORBANCE (a.u.) ====="""
if True:
    class AbsorbanceUnit(Unit): ...
    
    class UnitAbsorbanceUnit(AbsorbanceUnit): ...
        
    ABSORBANCE_UNIT = UnitAbsorbanceUnit(name='AU')
    MILIAU = UnitAbsorbanceUnit('mAU', factor=1e-3)
    
    ABSORBANCES = [ABSORBANCE_UNIT, MILIAU]


""" ===== CONCENTRATION (mol/m3) ====="""
if True:
    class ConcentrationUnit(Unit): ...
    
    class UnitConcentration(ConcentrationUnit): ...
    
    class UnitMolarity(ConcentrationUnit):
        def to_SI(self, litre):
            return super().to_SI(litre * 1000)
            
        def from_SI(self, si):
            return super().from_SI(si / 1000)
    
    MOL_PER_CUBE = UnitConcentration(name='mol/m3')
    
    MOLAR = UnitMolarity(name='mol/L')
    MILIMOLAR = UnitMolarity(name='mM', factor=1e-3)
    MICROMOLAR = UnitMolarity(name='uM', factor=1e-6)
    NANOMOLAR = UnitMolarity(name='nM', factor=1e-9)
    PICOMOLAR = UnitMolarity(name='pM', factor=1e-12)
    
    CONCENTRATIONS = [MOL_PER_CUBE, MOLAR, MILIMOLAR, MICROMOLAR, NANOMOLAR, PICOMOLAR]


""" ===== MASS CONCENTRATION (kg/m3) ====="""
if True:
        class MassConcentrationUnit(Unit): ...
        
        class UnitMassConcentration(MassConcentrationUnit): ...
        
        class UnitKgPerLitre(UnitMassConcentration): ...
        
        G_PER_LITRE = UnitKgPerLitre(name='g/L')
        NG_PER_MICROLITRE = UnitKgPerLitre(name='ng/uL', factor=1e-3)
        WEIGHT_PERCENT = UnitKgPerLitre('% (w/v)', factor=1e+1)


""" ===== EXTINCTION (m2/mol) ====="""
if True:    
    class ExtinctionUnit(Unit): ...
    
    class UnitExtinction(ExtinctionUnit): ...
    
    class MolarPerCm(ExtinctionUnit):
        def to_SI(self, unit):
            return super().to_SI(unit / 10)
            
        def from_SI(self, si):
            return super().from_SI(si * 10)
    
    M2_PER_MOL = UnitExtinction(name='m2/mol')
    
    ABSORPTIVITY_PER_CENTIMETER = MolarPerCm(name='M-1cm-1')
    
    EXTINCTIONS = [M2_PER_MOL, ABSORPTIVITY_PER_CENTIMETER]


""" ===== DISTANCE (a.u.) ====="""
if True:
    class DistanceUnit(Unit): ...
    
    class UnitMeter(DistanceUnit): ...
    
    METER = UnitMeter(name='m')
    DECIMETER  = UnitMeter(name='dm', factor=1e-1)
    CENTIMETER = UnitMeter(name='cm', factor=1e-2)
    MILIMETER  = UnitMeter(name='mm', factor=1e-3)
    MICROMETER = UnitMeter(name='um', factor=1e-6)
    NANOMETER  = UnitMeter(name='nm', factor=1e-9)
    KILOMETER  = UnitMeter(name='km', factor=1e+3)
    
    DISTANCES = [METER, DECIMETER, CENTIMETER, MILIMETER, MICROMETER, NANOMETER, KILOMETER]


""" ===== MASS (kg) ====="""
if True:
    class MassUnit(Unit): ...
    
    class UnitGram(MassUnit): ...
    
    KILOGRAM  = UnitGram(name='kg')
    GRAM      = UnitGram(name='g',  factor=1e-3)
    MILIGRAM  = UnitGram(name='mg', factor=1e-6)
    MICROGRAM = UnitGram(name='ug', factor=1e-9)
    
    MASSES = [KILOGRAM, GRAM, MILIGRAM]


""" ===== MOLAR MASS (kg/mol) ====="""
if True:
    class MolarMassUnit(Unit): ...
    
    class UnitKgPerMole(MolarMassUnit): ...
    
    class UnitDalton(MolarMassUnit):
        def to_SI(self, unit):
            return super().to_SI(unit / 1000)
            
        def from_SI(self, si):
            return super().from_SI(si * 1000)
        
    class UnitBasePairs(MolarMassUnit):
        def to_SI(self, unit):
            return super().to_SI(unit * 0.65)
            
        def from_SI(self, si):
            return super().from_SI(si / 0.65)
    
    
    KG_PER_MOL = UnitKgPerMole('kg/mol')
    G_PER_MOL = UnitKgPerMole('g/mol', factor=1e-3)
    DALTON = UnitDalton(name='Da')
    KILODALTON = UnitDalton(name='kDa', factor=1e3)
    BP = UnitBasePairs(name='bp')
    KB = UnitBasePairs(name='kb', factor=1e3)
    
    MOLAR_MASSES = [KG_PER_MOL, G_PER_MOL, DALTON, KILODALTON, BP, KB]


""" ===== Viscosity (Pa.s) ===== """
if True:
    class ViscosityUnit(Unit): ...

    class UnitPascalSecond(ViscosityUnit): ...

    class UnitCentipoise(ViscosityUnit): ...

    PASCAL_SECOND = UnitPascalSecond(name='Pa.s')
    CENTIPOISE = UnitCentipoise(name='cP', factor=0.001)

    VISCOSITIES = [PASCAL_SECOND, CENTIPOISE]
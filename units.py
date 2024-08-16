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


""" ===== TEMPERATURE (Kelvin) ===== """
if True:
    class TemperatureUnit(Unit): ...

    class UnitKelvin(TemperatureUnit): ...

    class UnitCelsius(TemperatureUnit): ...

    class UnitFahrenheit(TemperatureUnit): ...


    KELVIN = UnitKelvin(name='K')
    CELSIUS = UnitCelsius(name='C')
    FAHRENHEIT = UnitFahrenheit(name='F')



""" ===== PRESSURE (Bar) ====="""
if True:
    class PressureUnit(Unit): ...

    class UnitBar(PressureUnit): ...

    BAR = UnitBar(name='bar')
    MILIBAR = UnitBar(name='mbar', factor=1e-3)
    KILOBAR = UnitBar(name='kbar', factor=1e+3)
    
    
    
""" ===== VOLUME (mm3) ====="""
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


""" ===== AMOUNT (mole) ====="""
if True:
    class AmountUnit(Unit): ...
    
    class UnitMole(AmountUnit): ...
    
    MOLE = UnitMole(name='n')


""" ===== ABSORBANCE (a.u.) ====="""
if True:
    
    class AbsorbanceUnit(Unit): ...
    
    
    class UnitAbsorbanceUnit(AbsorbanceUnit):
        ...
        
        
    ABSORBANCE_UNIT = UnitAbsorbanceUnit(name='A.U.')
    
    pass


""" ===== CONCENTRATION (mol/m3) ====="""
if True:
    class ConcentrationUnit(Unit): ...
    
    class UnitMolarity(ConcentrationUnit): ...
    
    MOLAR = UnitMolarity(name='M')
    
    pass


""" ===== EXTINCTION (MOL/M3/cm) ====="""
if True:
    
    class ExtinctionUnit(Unit): ...
    
    
    class UnitAbsorptivity(ExtinctionUnit): ...
    
    ABSORPTIVITY_PER_CENTIMETER = UnitAbsorptivity(name='M^-1.cm^-1')
    
    pass


""" ===== DISTANCE (a.u.) ====="""
if True:
    class DistanceUnit(Unit): ...
    
    class UnitMeter(DistanceUnit): ...
    
    METER = UnitMeter(name='m')


""" ===== MASS (a.u.) ====="""
if True:
    class MassUnit(Unit): ...
    
    class UnitGram(MassUnit): ...
    
    KILOGRAM = UnitGram(name='kg')


""" ===== MOLAR MASS (a.u.) ====="""
if True:
    class MolarMassUnit(Unit): ...
    
    class UnitDalton(MolarMassUnit):
        ...
    
    DALTON = UnitDalton(name='Da')
# -*- coding: utf-8 -*-
"""Data for the Sign consent-form template pages, transcribed read-only from
the Sign app’s Templates/BuiltInTemplates.swift (do not edit Sign)."""

# field = (kind, label, required, detail)
# kinds: name text phone email dob multiline initials photoid sig gname gsig yesno ack
def F(kind, label, required=True, detail=None): return (kind, label, required, detail)
def yn(label, detail=None): return F("yesno", label, True, detail)
def ack(label, required=True): return F("ack", label, required)

def client(emergency, dob=True):
    f = [F("name","Full legal name"), F("dob","Date of birth",dob),
         F("phone","Phone"), F("email","Email",False)]
    if emergency:
        f += [F("text","Emergency contact name",False), F("phone","Emergency contact phone",False)]
    return ("Your details","", f)

PHOTO_ID = ("Photo ID",
    "A photo of a government-issued ID is kept with this form to confirm your identity and age.",
    [F("photoid","Photo of ID")])

def health(qs):
    return ("Health questions",
        "Please answer every question honestly. Your answers help us keep you safe. This is not a medical assessment.", qs)

SIGNATURE = ("Signature",
    "By signing, I confirm that the information I gave is true and that I have read and agree to this form.",
    [F("sig","Client signature")])

GUARDIAN = ("Parent or guardian",
    "Because the client is a minor, a parent or legal guardian must complete this section. By signing, I confirm that I am the client’s parent or legal guardian, that I have read this form, and that I consent on their behalf.",
    [F("gname","Parent or guardian’s full name"), F("gsig","Parent or guardian’s signature")])

# Each template: id, title, seo_title, meta, category, note(age), sections
TEMPLATES = [
 dict(id="tattoo", title="Tattoo Consent & Release",
   seo="Tattoo Consent Form Template (Free, Printable)",
   meta="A free, printable tattoo consent and release form template with health screening, risk disclosure and signature. Edit for your studio, or collect it on iPad with Dayglass Sign.",
   cat="Tattoo studios", age="Client must be 18 or over.",
   sections=[
     client(True), PHOTO_ID,
     health([
       yn("Do you have a blood-borne condition (e.g. hepatitis, HIV)?"),
       yn("Are you taking blood thinners, or have you taken aspirin in the last 24 hours?"),
       yn("Do you have diabetes, epilepsy, a heart condition or a bleeding disorder?"),
       yn("Do you have allergies (latex, inks, metals, ointments, medication)?","List your allergies"),
       yn("Do you have a skin condition, scar or sunburn at the tattoo site?","Describe it"),
       yn("Are you pregnant or nursing?"),
       yn("Have you consumed alcohol or drugs in the last 24 hours?")]),
     ("Consent & release",
      ["I am voluntarily getting a tattoo. I understand that a tattoo is permanent, that removal is difficult and may not be complete, and that the result can vary with skin type, aftercare and healing.",
       "I understand that there is a risk of infection, allergic reaction, scarring and colour variation, even when proper procedures are followed. I have disclosed every condition that might affect the procedure or healing.",
       "I release the artist and studio from liability for any claim arising from the procedure, except where caused by their negligence, to the extent allowed by local law."],
      [ack("I understand the tattoo is permanent and I have checked the design, spelling and placement."),
       ack("I understand the risks described above."),
       ack("I received aftercare instructions and will follow them."),
       F("initials","Your initials")]),
     SIGNATURE]),

 dict(id="piercing", title="Body Piercing Consent",
   seo="Body Piercing Consent Form Template (Free, Printable)",
   meta="A free, printable body piercing consent form template with health screening and release. Edit for your studio, or sign it on iPad with Dayglass Sign.",
   cat="Piercing studios", age="Client must be 18 or over.",
   sections=[
     client(True), PHOTO_ID,
     ("Procedure","",[F("text","Piercing location"), F("text","Jewellery (material and size)",False)]),
     health([
       yn("Do you have a blood-borne condition (e.g. hepatitis, HIV)?"),
       yn("Are you taking blood thinners, or have you taken aspirin in the last 24 hours?"),
       yn("Are you allergic to any metals (e.g. nickel)?","Which metals?"),
       yn("Do you tend to form keloids or raised scars?"),
       yn("Are you pregnant or nursing?")]),
     ("Consent & release",
      ["I am voluntarily getting a piercing. I understand that healing times vary, that there is a risk of infection, migration, rejection, scarring and allergic reaction, and that results depend on following aftercare.",
       "I release the piercer and studio from liability for any claim arising from the procedure, except where caused by their negligence, to the extent allowed by local law."],
      [ack("I understand the risks described above."),
       ack("I received aftercare instructions and will follow them."),
       F("initials","Your initials")]),
     SIGNATURE]),

 dict(id="pmu", title="PMU, Brows & Lash Consent",
   seo="PMU & Microblading Consent Form Template (Free)",
   meta="A free, printable consent form template for microblading, powder brows, lip blush, eyeliner, lash lifts and extensions. Edit for your studio, or collect it on iPad with Dayglass Sign.",
   cat="PMU, brow & lash", age="Client must be 18 or over.",
   sections=[
     client(False),
     ("Procedure","",[F("text","Procedure (e.g. microblading, lash lift)")]),
     health([
       yn("Have you used retinoids, Accutane or acids on the area in the last 4 weeks?"),
       yn("Have you had Botox or fillers in the area in the last 2 weeks?"),
       yn("Do you have an eye condition, or have you had eye surgery in the last 6 months?"),
       yn("Do you have allergies (pigments, adhesives, latex, lidocaine)?","List your allergies"),
       yn("Do you get cold sores (for lip procedures)?"),
       yn("Are you pregnant or nursing?")]),
     ("Consent & release",
      ["I understand that permanent and semi-permanent makeup fades over time, that colour can heal differently from how it looks on the day, and that touch-ups may be needed. Lash services can cause irritation or sensitivity.",
       "I have disclosed every condition that might affect the procedure or healing. I release the technician and studio from liability for any claim arising from the procedure, except where caused by their negligence, to the extent allowed by local law."],
      [ack("I understand results vary and healed colour may differ."),
       ack("I received aftercare instructions and will follow them."),
       ack("I agree that before/after photos may be taken for my record.",False),
       F("initials","Your initials")]),
     SIGNATURE]),

 dict(id="salon", title="Salon & Spa Service Consent",
   seo="Salon Waiver & Client Release Form Template (Free, Printable)",
   meta="A free, printable salon waiver and client release form for hair colour, chemical treatments, waxing and facials, with health questions and signature. Edit for your salon or spa, or sign it on iPad with Dayglass Sign.",
   cat="Salons & spas", age=None,
   sections=[
     client(False),
     ("Service","",[F("text","Service")]),
     health([
       yn("Have you reacted to hair dye, wax or skincare products before?","What happened?"),
       yn("Do you have a skin or scalp condition in the treatment area?","Describe it"),
       yn("Are you taking medication that makes your skin sensitive (e.g. retinoids)?"),
       yn("Are you pregnant?")]),
     ("Consent",
      ["I understand that chemical and skin treatments can cause irritation or allergic reactions, and that results depend on my hair and skin. I have answered the questions above truthfully and will tell my stylist or therapist if anything changes."],
      [ack("I understand the risks and consent to the service."),
       F("initials","Your initials")]),
     SIGNATURE]),

 dict(id="fitness", title="Fitness & Class Waiver",
   seo="Fitness & Personal Training Waiver Template (Free)",
   meta="A free, printable fitness waiver and release-of-liability template for classes, personal training and tutoring. Edit for your business, or sign it on iPad with Dayglass Sign.",
   cat="Fitness & classes", age=None,
   sections=[
     client(True),
     health([
       yn("Has a doctor ever said you have a heart condition or high blood pressure?"),
       yn("Do you get chest pain, dizziness or fainting during exercise?"),
       yn("Do you have an injury or joint problem that exercise could make worse?","Describe it"),
       yn("Are you pregnant or recently postpartum?")]),
     ("Assumption of risk & release",
      ["I am taking part voluntarily. I understand that physical activity carries a risk of injury, and I accept that risk. I will stop and tell the instructor if I feel unwell.",
       "I release the instructor and business from liability for any injury arising from my participation, except where caused by their negligence, to the extent allowed by local law."],
      [ack("I understand and accept the risks of taking part."),
       ack("I will consult a doctor if I am unsure whether exercise is safe for me."),
       F("initials","Your initials")]),
     SIGNATURE]),

 dict(id="massage", title="Massage & Bodywork Consent",
   seo="Massage Consent Form Template (Free, Printable)",
   meta="A free, printable massage and bodywork consent form template with health intake and session notes. Edit for your practice, or collect it on iPad with Dayglass Sign.",
   cat="Massage & bodywork", age="A parent or guardian signs for clients under 18.",
   sections=[
     client(False),
     health([
       yn("Are you pregnant?"),
       yn("Do you have, or have you had, blood clots or varicose veins?"),
       yn("Have you had surgery or an injury in the last 6 months?","Where, and when?"),
       yn("Do you have a skin condition, rash or open wound?","Where?"),
       yn("Are you allergic to any oils, lotions or scents?","List your allergies"),
       yn("Are you taking medication that thins your blood or reduces feeling?")]),
     ("Your session","",[F("multiline","Areas to avoid",False), F("text","Preferred pressure (light, medium or firm)",False)]),
     ("Consent",
      ["I understand that massage is not a substitute for medical care, and that my therapist does not diagnose or treat medical conditions. I will tell my therapist about any discomfort, and I can ask to change the pressure or stop the session at any time. The therapist may stop a session if they feel it is unsafe or inappropriate."],
      [ack("I have answered the health questions truthfully and will tell my therapist if anything changes."),
       ack("I understand I can change the pressure or stop the session at any time."),
       F("initials","Your initials")]),
     SIGNATURE, GUARDIAN]),

 dict(id="spraytan", title="Spray Tan Consent",
   seo="Spray Tan Consent Form Template (Free, Printable)",
   meta="A free, printable spray tan and sunless tanning consent form template with health screening. Edit for your studio, or sign it on iPad with Dayglass Sign.",
   cat="Spray tan & tanning", age="A parent or guardian signs for clients under 18.",
   sections=[
     client(False),
     health([
       yn("Are you allergic to any skincare products, fragrances or DHA?","List your allergies"),
       yn("Do you have a skin condition, rash or broken skin?","Where?"),
       yn("Do you have asthma or breathing difficulties?"),
       yn("Are you pregnant or nursing?")]),
     ("Consent",
      ["Spray tan solutions contain DHA, which colours the top layer of the skin. Results vary with skin type and preparation, and the tan fades over several days. The solution can mark clothing and bedding until it is rinsed off. A spray tan does not protect against the sun."],
      [ack("I understand a spray tan gives no protection from the sun."),
       ack("I will use the eye, nose and lip protection offered."),
       ack("I received aftercare instructions and will follow them."),
       F("initials","Your initials")]),
     SIGNATURE, GUARDIAN]),

 dict(id="movement", title="Yoga, Pilates & Dance Waiver",
   seo="Yoga, Pilates & Dance Waiver Template (Free)",
   meta="A free, printable waiver template for yoga, Pilates, barre and dance classes, with health screening and release. Edit for your studio, or sign it on iPad with Dayglass Sign.",
   cat="Yoga, Pilates & dance", age="A parent or guardian signs for clients under 18.",
   sections=[
     client(True),
     health([
       yn("Has a doctor ever said you have a heart condition or high blood pressure?"),
       yn("Do you get dizzy or faint during exercise?"),
       yn("Do you have an injury, or back, neck or joint problems?","Describe it"),
       yn("Are you pregnant or recently postpartum?")]),
     ("Assumption of risk & release",
      ["I am taking part voluntarily. I understand that stretching, balancing and dancing carry a risk of strains, falls and other injuries, and I accept that risk. I will work within my own limits and tell the instructor about any injury or change in my health.",
       "I release the instructor and studio from liability for any injury arising from my participation, except where caused by their negligence, to the extent allowed by local law."],
      [ack("I understand and accept the risks of taking part."),
       ack("I will work within my own limits and tell the instructor about any injury."),
       F("initials","Your initials")]),
     SIGNATURE, GUARDIAN]),

 dict(id="martialarts", title="Martial Arts & Combat Sports Waiver",
   seo="Martial Arts Waiver Template (Free, Printable)",
   meta="A free, printable martial arts and combat sports waiver template, covering contact sparring, concussion history and release. Edit for your club, or sign it on iPad with Dayglass Sign.",
   cat="Martial arts & combat sports", age="A parent or guardian signs for clients under 18.",
   sections=[
     client(True),
     health([
       yn("Has a doctor ever said you have a heart condition or high blood pressure?"),
       yn("Have you had a concussion or head injury?","When?"),
       yn("Do you have an injury or joint problem that training could make worse?","Describe it"),
       yn("Do you have asthma or another breathing condition?"),
       yn("Are you pregnant?")]),
     ("Assumption of risk & release",
      ["I am taking part voluntarily. I understand that martial arts and combat sports involve physical contact, throws, strikes and falls, and carry a risk of injury including bruises, sprains, fractures and concussion, even when protective equipment is worn and rules are followed. I accept that risk.",
       "I release the instructors and club from liability for any injury arising from my training, except where caused by their negligence, to the extent allowed by local law."],
      [ack("I understand and accept the risks of training, including contact and sparring."),
       ack("I will follow the instructor’s safety rules and wear the protective equipment required."),
       ack("I agree that first aid may be given and emergency services called if needed."),
       F("initials","Your initials")]),
     SIGNATURE, GUARDIAN]),

 dict(id="rental", title="Equipment Rental Agreement",
   seo="Equipment Rental Agreement Template (Free, Printable)",
   meta="A free, printable equipment rental agreement template for bikes, e-bikes, scooters, kayaks and boards, with release and deposit terms. Edit for your business, or sign it on iPad with Dayglass Sign.",
   cat="Equipment rental", age="Renter must be 18 or over.",
   sections=[
     client(False), PHOTO_ID,
     ("Rental","",[F("text","Equipment rented"), F("text","Rental period (out and due back)"),
       F("text","Deposit taken",False), F("multiline","Existing damage or condition notes",False)]),
     ("Agreement & release",
      ["I have received the equipment listed above in good working order, apart from any condition notes. I will use it safely, lawfully and only for its intended purpose, and return it by the agreed time. I am responsible for loss, theft, damage beyond normal wear and late return, and I authorise these costs to be taken from my deposit or charged to me.",
       "I understand that using this equipment carries a risk of injury. I release the business from liability for any injury or loss arising from my use of it, except where caused by their negligence, to the extent allowed by local law."],
      [ack("I will return the equipment on time and pay for loss, damage or late return."),
       ack("I know how to use the equipment safely and will wear the safety gear provided."),
       ack("I will not lend the equipment to anyone else."),
       F("initials","Your initials")]),
     SIGNATURE]),

 dict(id="petcare", title="Pet Grooming & Boarding Agreement",
   seo="Pet Grooming & Boarding Agreement Template (Free)",
   meta="A free, printable pet grooming, daycare and boarding agreement template, with pet health intake and emergency-care consent. Edit for your business, or sign it on iPad with Dayglass Sign.",
   cat="Pet grooming & boarding", age="The owner fills in and signs for their pet.",
   sections=[
     client(True, dob=False),
     ("Your pet","",[F("text","Pet’s name"), F("text","Species and breed"),
       F("text","Pet’s age",False), F("text","Vet clinic name and phone")]),
     ("Pet health & behaviour","Please answer honestly so we can care for your pet safely.",
      [yn("Are your pet’s vaccinations up to date?"),
       yn("Does your pet have a medical condition, allergy or injury?","Describe it"),
       yn("Has your pet ever bitten, or does it get anxious or aggressive when handled?","Describe it"),
       yn("Has your pet had fleas or ticks in the last 30 days?")]),
     ("Agreement",
      ["Grooming and boarding can bring existing health problems to light, and can be stressful for some pets. A matted coat may need to be shaved short for the pet’s comfort. If my pet becomes unwell or is injured while in your care, you may take it to a vet, and I agree to pay the costs.",
       "I release the business from liability for any illness or injury to my pet, except where caused by their negligence, to the extent allowed by local law."],
      [ack("I authorise emergency veterinary care for my pet and agree to pay for it."),
       ack("I understand a matted coat may need to be shaved for my pet’s comfort."),
       F("initials","Your initials")]),
     ("Signature",
      "By signing, I confirm that I am the owner (or authorised by the owner), that the information I gave is true, and that I agree to this form.",
      [F("sig","Owner’s signature")])]),

 dict(id="lashlift", title="Lash Lift, Tint & Extensions Consent",
   seo="Lash Lift & Lash Extension Consent Form Template (Free)",
   meta="A free, printable lash lift, tint and lash extension consent form template with eye-health screening, patch-test check and signature. Edit for your studio, or sign it on iPad with Dayglass Sign.",
   cat="Lash & brow", age=None,
   sections=[
     client(False),
     ("Service","",[F("text","Service (lift, tint, extensions)")]),
     health([
       yn("Do you have an eye condition, infection or irritation (e.g. conjunctivitis, styes, dry eye)?","Describe it"),
       yn("Have you had eye surgery in the last 6 months?"),
       yn("Have you reacted to lash glue, tint, adhesives, latex or cosmetics before?","What happened?"),
       yn("Do you wear contact lenses?"),
       yn("Have you had lash loss, or are you using a lash growth serum?"),
       yn("Are you pregnant?")]),
     ("Consent",
      ["I understand that lash and brow treatments are applied close to the eye, and that solutions, tints and adhesives can cause irritation, redness, watering or an allergic reaction, even when a patch test has been done. Results depend on my natural lashes and on aftercare.",
       "I will keep my eyes closed during the treatment and tell the technician straight away if I feel stinging or discomfort. If I have a reaction afterwards I will remove contact with the product and seek medical advice."],
      [ack("I have had a patch test, or I choose to go ahead without one.", False),
       ack("I understand the risks and consent to the treatment."),
       ack("I received aftercare instructions and will follow them."),
       F("initials","Your initials")]),
     SIGNATURE]),

 dict(id="nails", title="Nail Service Consent",
   seo="Nail Salon Consent Form Template (Free, Printable)",
   meta="A free, printable nail salon consent form template for manicures, pedicures, gel, acrylics and nail art, with health questions and signature. Edit for your salon, or sign it on iPad with Dayglass Sign.",
   cat="Nail salons", age=None,
   sections=[
     ("Your details","",[F("name","Full legal name"), F("dob","Date of birth",False), F("phone","Phone"), F("email","Email",False)]),
     ("Service","",[F("text","Service")]),
     health([
       yn("Do you have a nail or skin condition on your hands or feet (e.g. fungal infection, cuts, warts)?","Describe it"),
       yn("Have you reacted to nail products, acrylics, gel or adhesives before?","What happened?"),
       yn("Do you have diabetes or poor circulation?"),
       yn("Are you taking blood thinners?"),
       yn("Are you pregnant?")]),
     ("Consent",
      ["I understand that nail treatments can cause irritation, allergic reactions or, rarely, infection, and that removing enhancements incorrectly can damage the natural nail. If I have a nail or skin condition, the technician may decline or change the service.",
       "I have answered the questions above truthfully and will tell the technician if anything changes."],
      [ack("I understand the risks and consent to the service."),
       ack("I will have enhancements removed professionally to protect my natural nails.", False),
       F("initials","Your initials")]),
     SIGNATURE]),

 dict(id="barber", title="Barber Service Consent",
   seo="Barber Shop Consent Form Template (Free, Printable)",
   meta="A free, printable barber consent form template for haircuts, straight-razor shaves, beard work and hair colour, with health questions and signature. Edit for your shop, or sign it on iPad with Dayglass Sign.",
   cat="Barbers", age="A parent or guardian signs for clients under 18.",
   sections=[
     client(False),
     ("Service","",[F("text","Service")]),
     health([
       yn("Do you have a skin or scalp condition, cut or rash in the area?","Describe it"),
       yn("Have you reacted to hair dye, shaving products or aftershave before?","What happened?"),
       yn("Are you taking blood thinners, or do you have a bleeding disorder?"),
       yn("Are you prone to razor bumps or ingrown hairs?")]),
     ("Consent",
      ["I understand that straight-razor shaving and close trimming can cause nicks, irritation, razor bumps or ingrown hairs, and that hair colour can cause an allergic reaction. Results depend on my hair and skin.",
       "I have answered the questions above truthfully and will tell the barber if anything changes."],
      [ack("I understand the risks and consent to the service."),
       F("initials","Your initials")]),
     SIGNATURE, GUARDIAN]),

 dict(id="trampoline", title="Trampoline & Activity Park Waiver",
   seo="Trampoline Park Waiver Template (Free, Printable)",
   meta="A free, printable trampoline park and activity park waiver template with assumption of risk, park rules, first-aid consent and parent signature for minors. Edit for your park, or sign it on iPad with Dayglass Sign.",
   cat="Trampoline & activity parks", age="A parent or guardian signs for jumpers under 18.",
   sections=[
     client(True),
     health([
       yn("Has a doctor ever said you have a heart condition or high blood pressure?"),
       yn("Do you have an injury, or back, neck or joint problems?","Describe it"),
       yn("Have you had surgery or a head injury recently?"),
       yn("Are you pregnant?")]),
     ("Assumption of risk & release",
      ["I am taking part voluntarily. I understand that jumping, climbing and other park activities carry a risk of injury, including sprains, fractures and head, neck or back injuries, even when rules are followed and staff are supervising. I accept that risk.",
       "I will follow the park rules and staff instructions, including one person per trampoline, no flips unless allowed, and wearing grip socks where required.",
       "I release the park and its staff from liability for any injury arising from my participation, except where caused by their negligence, to the extent allowed by local law."],
      [ack("I understand and accept the risks of taking part."),
       ack("I will follow the park rules and staff instructions."),
       ack("I agree that first aid may be given and emergency services called if needed."),
       F("initials","Your initials")]),
     SIGNATURE, GUARDIAN]),

 dict(id="escaperoom", title="Escape Room & Experience Waiver",
   seo="Escape Room Waiver Template (Free, Printable)",
   meta="A free, printable escape room and experience waiver template for escape rooms, axe throwing and VR arenas, with health questions, rules and parent signature for minors. Edit for your venue, or sign it on iPad with Dayglass Sign.",
   cat="Escape rooms & experiences", age="A parent or guardian signs for players under 18.",
   sections=[
     client(True),
     ("Booking","",[F("text","Experience or room"), F("text","Group or booking name",False)]),
     health([
       yn("Do you have claustrophobia, or anxiety in dark or enclosed spaces?"),
       yn("Do you have epilepsy or sensitivity to flashing lights?"),
       yn("Do you have a condition that limits your mobility, hearing or sight?","How can we help?"),
       yn("Are you pregnant?")]),
     ("Assumption of risk & release",
      ["I am taking part voluntarily. I understand that the experience may involve low light, sound and lighting effects, enclosed spaces and physical tasks, and that there is a risk of trips, bumps and other minor injuries. I accept that risk.",
       "I will follow the staff briefing, not force or climb on props, and use the exit or call staff at any time if I want to stop. I am responsible for damage I cause deliberately or through careless use.",
       "I release the business and its staff from liability for any injury arising from my participation, except where caused by their negligence, to the extent allowed by local law."],
      [ack("I understand and accept the risks of taking part."),
       ack("I will follow the staff briefing and safety rules."),
       ack("I am not under the influence of alcohol or drugs."),
       F("initials","Your initials")]),
     SIGNATURE, GUARDIAN]),
]

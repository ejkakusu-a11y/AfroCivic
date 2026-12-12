from dataclasses import dataclass
from datetime import date
from typing import List, Optional


@dataclass
class StatutoryProvision:
    section_number: str
    title: str
    statutory_text: str
    plain_translation: str


@dataclass
class LegislativeBill:
    title: str
    gazette_supplement: str
    bill_number: str
    enactment_status: str
    publication_date: date
    table_office_date: date
    mover: Optional[str]
    sections: List[StatutoryProvision]


@dataclass
class CitizenProfile:
    full_name: str
    national_id: str
    county_constituency: str
    phone_number: str
    email_address: str


@dataclass
class ConstitutionalChapter:
    number: int
    title: str
    articles: str
    plain_language_summary: str


@dataclass
class Parliamentarian:
    name: str
    role_or_constituency: str
    party_coalition: str
    county: Optional[str] = None


@dataclass
class Committee:
    name: str
    responsibility: str
    chairperson: str
    vice_chairperson: Optional[str] = None


finance_bill_2025 = LegislativeBill(
    title="The Finance Bill, 2025",
    gazette_supplement="Kenya Gazette Supplement No. 63",
    bill_number="National Assembly Bills No. 19",
    enactment_status="Published and Tabled",
    publication_date=date(2025, 5, 6),
    table_office_date=date(2025, 5, 7),
    mover="Chairperson, Departmental Committee on Finance and National Planning",
    sections=[
        StatutoryProvision(
            section_number="Section 1",
            title="Preliminary - Commencement",
            statutory_text=(
                "This Act may be cited as the Finance Act, 2025 and shall come into operation as follows— "
                "(a) sections 12 and 56, on the 1st of January, 2026; and "
                "(b) all other sections, on 1st July, 2025."
            ),
            plain_translation=(
                "Most tax changes in this bill start on July 1, 2025, while rules regarding "
                "Advance Pricing Agreements (Section 12) and KRA system error penalty waivers "
                "(Section 56) start on January 1, 2026."
            ),
        ),
        StatutoryProvision(
            section_number="Section 3",
            title="Employment Gains - Gratuity & Allowances",
            statutory_text=(
                "Section 5 of the Income Tax Act is amended in item (iii) of the proviso to "
                "subsection (2)(a), by deleting the words 'two thousand shillings' and "
                "substituting therefor the words 'ten thousand shillings'."
            ),
            plain_translation=(
                "When an employee travels out of their usual workstation on official duty, "
                "the non-taxable daily allowance/per diem limit is increased from KSh 2,000 per day "
                "to KSh 10,000 per day."
            ),
        ),
        StatutoryProvision(
            section_number="Section 26",
            title="Income Exempt from Tax - SHIF",
            statutory_text=(
                "The First Schedule to the Income Tax Act is amended... by deleting paragraph 45A and "
                "substituting therefor the following new paragraph— 45A. All contributions and other payments "
                "into and out of the Social Health Insurance Fund established under section 25 of the "
                "Social Health Insurance Act, 2023."
            ),
            plain_translation=(
                "All money paid into SHIF by citizens and all benefits paid out by SHIF for medical cover "
                "are legally tax-exempt."
            ),
        ),
        StatutoryProvision(
            section_number="Section 36",
            title="VAT Exemptions & Zero-Rating Adjustments",
            statutory_text=(
                "The First Schedule to the Value Added Tax Act is amended... by inserting the following "
                "new paragraphs... 157. Transportation of sugarcane from farms to milling factories. "
                "158. The supply of locally assembled and manufactured mobile phones. 159. The supply of "
                "motorcycles of tariff heading 8711.60.00. 160. The supply of electric bicycles. "
                "161. The supply of solar and lithium ion batteries. 162. The supply of electric buses..."
            ),
            plain_translation=(
                "To promote local manufacturing and green energy, 16% VAT is removed from locally made "
                "mobile phones, electric bikes, electric buses, solar batteries, and sugarcane farm transport."
            ),
        ),
        StatutoryProvision(
            section_number="Section 56",
            title="Waiver of Penalties Due to KRA System Failures",
            statutory_text=(
                "Section 89 of the Tax Procedures Act is amended... (5A) The Cabinet Secretary may, on the "
                "recommendation of the Commissioner, waive the whole or part of any penalty or interest "
                "imposed under this Act where the liability to pay the penalty or interest was due to— "
                "(a) an error generated by an electronic tax system; (b) a delay in the updating of an electronic "
                "tax system; (c) a duplication of a penalty or interest due to a malfunction of an electronic tax "
                "system; or (d) the incorrect registration of the tax obligations of a taxpayer."
            ),
            plain_translation=(
                "If KRA's online system (eTIMS/iTax) glitches, delays updating, or wrongly charges you "
                "penalties or interest, the Cabinet Secretary can officially forgive and clear those fines."
            ),
        ),
    ],
)

finance_bill_2026 = LegislativeBill(
    title="The Finance Bill, 2026",
    gazette_supplement="Kenya Gazette Supplement No. 113",
    bill_number="National Assembly Bills No. 26",
    enactment_status="Published and Tabled",
    publication_date=date(2026, 5, 5),
    table_office_date=date(2026, 5, 5),
    mover="Hon. Kuria Kimani, MP (Chairperson, Departmental Committee on Finance and National Planning)",
    sections=[
        StatutoryProvision(
            section_number="Section 2",
            title="Digital Platforms & Merchant Fees",
            statutory_text=(
                "Section 2 of the Income Tax Act is amended... (b) in the definition of 'management or "
                "professional fee' by inserting the words 'and includes interchange fees and merchant "
                "service fees arising from transactions that use a card or an electronic payment' "
                "immediately after the word 'calculated'; (c) by deleting the definition of 'royalty' "
                "and substituting therefor the following new definition— 'royalty' means a payment made as a "
                "consideration for... (iv) any software, proprietary or off-the-shelf, whether in the form "
                "of licence, development, training, maintenance or support fees..."
            ),
            plain_translation=(
                "Banks, card providers, and mobile payment platforms charging transaction fees to "
                "shop owners/merchants will now have those fees taxed under professional service withholding taxes. "
                "Software subscriptions are explicitly categorized as royalties for tax purposes."
            ),
        ),
        StatutoryProvision(
            section_number="Section 36",
            title="Excise Duty - Betting & Digital Assets",
            statutory_text=(
                "Part II of the First Schedule to the Excise Duty Act is amended... 4B. Excise duty on gaming "
                "or betting shall be five percent on the amount deposited into a customer's betting wallet. "
                "8. Excise duty on fees charged on virtual asset transactions by virtual asset service "
                "providers shall be ten percent of the excisable value."
            ),
            plain_translation=(
                "Every time you deposit money into a betting account, 5% excise duty is deducted immediately. "
                "Crypto and virtual asset trading platforms will also charge 10% tax on transaction fees."
            ),
        ),
    ],
)

kenya_constitution_chapters = [
    ConstitutionalChapter(1, "Sovereignty & Supremacy", "Arts. 1–3", "Power belongs to citizens; the Constitution is the highest law above all leaders."),
    ConstitutionalChapter(2, "The Republic", "Arts. 4–11", "Defines Kenya’s territory, national symbols, national values, and county boundaries."),
    ConstitutionalChapter(3, "Citizenship", "Arts. 12–18", "Explains how you become a citizen (birth/registration) and rights to dual citizenship."),
    ConstitutionalChapter(4, "The Bill of Rights", "Arts. 19–59", "Protects basic freedoms: right to life, health, housing, education, free speech, and equality."),
    ConstitutionalChapter(5, "Land & Environment", "Arts. 60–72", "Rules governing Public, Community, and Private land, and protection of natural resources."),
    ConstitutionalChapter(6, "Leadership & Integrity", "Arts. 73–80", "Requires state officers to maintain high ethical standards, avoid corruption, and serve the public."),
    ConstitutionalChapter(7, "Representation", "Arts. 81–92", "Rules for elections, voting rights, political parties, and the establishment of IEBC."),
    ConstitutionalChapter(8, "The Legislature", "Arts. 93–128", "Defines the roles of Parliament (National Assembly & Senate) and mandates public participation."),
    ConstitutionalChapter(9, "The Executive", "Arts. 129–158", "Outlines powers of the President, Deputy President, Cabinet Secretaries, and Attorney General."),
    ConstitutionalChapter(10, "Judiciary", "Arts. 159–173", "Powers of the Courts (Supreme Court, Court of Appeal, High Court) and the Judicial Service Commission."),
    ConstitutionalChapter(11, "Devolved Government", "Arts. 174–200", "Sets up the 47 County Governments (Governors and County Assemblies) to bring services closer to citizens."),
    ConstitutionalChapter(12, "Public Finance", "Arts. 201–231", "Controls how tax money is raised, budgeted, shared between National & County levels, and audited."),
    ConstitutionalChapter(13, "The Public Service", "Arts. 232–236", "Governs public officers, civil service standards, and agencies like PSC and TSC."),
    ConstitutionalChapter(14, "National Security", "Arts. 237–247", "Rules governing the Kenya Defence Forces (KDF), NIS, and National Police Service."),
    ConstitutionalChapter(15, "Commissions & Offices", "Arts. 248–254", "Sets up independent bodies like KNCHR, NGEC, CRA, Auditor-General, and Controller of Budget."),
    ConstitutionalChapter(16, "Amending the Constitution", "Arts. 255–257", "How to change the Constitution (Parliamentary path vs. Citizen Referendum / Popular Initiative)."),
    ConstitutionalChapter(17, "General Provisions", "Arts. 258–260", "Legal definitions and rules on how to interpret constitutional text in court."),
    ConstitutionalChapter(18, "Transitional Provisions", "Arts. 261–264", "Rules on how Kenya moved from the 1963/1969 Constitution to full implementation of 2010."),
]


def build_memorandum_text(
    citizen: CitizenProfile,
    bill_title: str,
    stance: str,
    citizen_points: str,
    lang: str = "English",
) -> str:
    clean_points = citizen_points.strip()

    if lang == "Kiswahili":
        return (
            "KWA: Karani wa Bunge la Kitaifa\n"
            "Majengo ya Bunge, Sanduku la Posta 41842-00100, Nairobi\n"
            "Barua pepe: clerk.nationalassembly@parliament.go.ke, cna@parliament.go.ke\n\n"
            f"KIHUSIKA: UWASILISHAJI WA WARAKA WA USHIRIKI WA UMMA KUHUSU {bill_title.upper()}\n\n"
            "Mheshimiwa,\n\n"
            "Kwa mujibu wa Ibara ya 10(2)(a) na Ibara ya 118(1)(b) za Katiba ya Kenya ya mwaka 2010, "
            "ninawasilisha maoni yangu rasmi kama mwananchi wa Kenya kuhusu swala lililotajwa hapo juu.\n\n"
            f"Msimamo wangu: {stance}\n\n"
            f"{clean_points}\n\n"
            "Ninaomba Kamati husika izingatie maoni haya kabla ya kuwasilisha ripoti yake. "
            "Niko tayari kutoa maelezo zaidi iwapo vikao vya usikilizaji wa umma vitaandaliwa.\n\n"
            "Wako mwaminifu,\n\n"
            f"{citizen.full_name}\n"
            f"Kitambulisho: {citizen.national_id}\n"
            f"Kaunti na Eneo Bunge: {citizen.county_constituency}\n"
            f"Simu: {citizen.phone_number} | Barua pepe: {citizen.email_address}\n"
        )

    return (
        "TO: The Clerk of the National Assembly\n"
        "Parliament Buildings, P.O. Box 41842-00100, Nairobi, Kenya.\n"
        "EMAIL: clerk.nationalassembly@parliament.go.ke, cna@parliament.go.ke\n\n"
        f"SUBJECT: SUBMISSION OF PUBLIC PARTICIPATION MEMORANDUM ON {bill_title.upper()}\n\n"
        "Dear Sir/Madam,\n\n"
        f"RE: CITIZEN SUBMISSION ON {bill_title.upper()}\n\n"
        "I am writing as a citizen of Kenya to exercise my constitutional right under Articles 10(2)(a) "
        "and 118(1)(b) of the Constitution of Kenya, 2010, which mandate public participation in the "
        "legislative process.\n\n"
        f"Position: {stance}\n\n"
        f"{clean_points}\n\n"
        "I urge the relevant Committee to consider this submission in its report and remain available "
        "should oral submissions be invited.\n\n"
        "Yours faithfully,\n\n"
        f"{citizen.full_name}\n"
        f"National ID: {citizen.national_id}\n"
        f"County/Constituency: {citizen.county_constituency}\n"
        f"Phone: {citizen.phone_number} | Email: {citizen.email_address}\n"
    )

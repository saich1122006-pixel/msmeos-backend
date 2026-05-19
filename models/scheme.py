"""
Scheme Model — Defines all MSME government schemes data.
Used by the matching engine to recommend best schemes based on user profile.
"""

SCHEMES = {'pmegp': {'id': 'pmegp',
           'name': 'PMEGP',
           'fullName': 'Prime Minister Employment Generation Programme',
           'icon': '🏭',
           'amount': 'Up to ₹50 Lakhs',
           'stage': 'Idea / Startup',
           'sector': 'All Sectors',
           'subsidy': '15–35% Margin Money Subsidy',
           'portal': 'https://www.kviconline.gov.in/pmegpeportal/',
           'eligibleIndustries': ['food', 'education', 'trading', 'software', 'manufacturing', 'other'],
           'eligibleStages': ['idea', 'startup'],
           'eligibleFunding': ['under5', '5to25', '25to1cr'],
           'eligibleStates': ['all'],
           'baseScore': 95,
           'color': '#F5A623',
           'desc': 'PMEGP is a credit-linked subsidy programme for setting up micro enterprises. It provides up to 35% '
                   'margin money subsidy (for rural areas and special categories) on project cost up to Γé╣50 lakhs '
                   'for manufacturing and Γé╣20 lakhs for service sector. Administered by KVIC, it targets unemployed '
                   'youth and traditional artisans.',
           'steps': [{'t': 'Online Application',
                      'd': 'Register at kviconline.gov.in, fill EDP form with business project details.'},
                     {'t': 'Project Report Submission',
                      'd': 'Submit detailed project report with cost estimates to local KVIC/KVIB/DIC office.'},
                     {'t': 'Interview & Verification',
                      'd': 'Attend interview at implementing agency. Field verification of business location.'},
                     {'t': 'Bank Loan Sanction',
                      'd': 'Identified bank sanctions remaining loan amount after subsidy margin.'},
                     {'t': 'Receive Subsidy',
                      'd': 'Subsidy amount locked in TDR for 3 years, released after compliance.'}],
           'docs': ['Aadhaar Card',
                    'PAN Card',
                    'Caste Certificate (if applicable)',
                    'Project Report',
                    '8th Pass Certificate',
                    'Experience Certificate',
                    'Site/Space Documents']},
 'mudra': {'id': 'mudra',
           'name': 'MUDRA',
           'fullName': 'Micro Units Development & Refinance Agency',
           'icon': '💰',
           'amount': 'Up to ₹10 Lakhs',
           'stage': 'All Stages',
           'sector': 'All Non-Farm Sectors',
           'subsidy': 'No Collateral Required',
           'portal': 'https://www.mudra.org.in/',
           'eligibleIndustries': ['food', 'education', 'trading', 'software', 'manufacturing', 'other'],
           'eligibleStages': ['idea', 'startup', 'small', 'growth'],
           'eligibleFunding': ['under5', '5to25'],
           'eligibleStates': ['all'],
           'baseScore': 88,
           'color': '#1B8EF8',
           'desc': 'MUDRA loans are categorized into three tiers: Shishu (up to Γé╣50,000), Kishor (Γé╣50,001ΓÇôΓé╣5 '
                   'lakhs), and Tarun (Γé╣5ΓÇôΓé╣10 lakhs). Provided through commercial banks, RRBs, MFIs, and NBFCs. '
                   'No collateral required. Covers manufacturing, trading, and service sector businesses.',
           'steps': [{'t': 'Choose Your Tier',
                      'd': 'Identify whether you need Shishu (<Γé╣50K), Kishor (<Γé╣5L) or Tarun (<Γé╣10L) based on '
                           'business need.'},
                     {'t': 'Visit Bank / MFI',
                      'd': 'Approach any commercial bank, NBFC, or MFI. Also available via PM SVANidhi for street '
                           'vendors.'},
                     {'t': 'Submit Application',
                      'd': 'Fill MUDRA loan application form with business details, identity proof, and income '
                           'details.'},
                     {'t': 'Business Plan',
                      'd': 'Submit brief business plan or project report explaining loan usage and repayment plan.'},
                     {'t': 'Loan Disbursement',
                      'd': 'After verification, loan disbursed directly to your account, typically within 7ΓÇô15 '
                           'days.'}],
           'docs': ['Identity Proof (Aadhaar/PAN)',
                    'Address Proof',
                    'Business Proof',
                    'Bank Statement 6 months',
                    'Quotations for purchase',
                    'Passport Photo']},
 'cgtmse': {'id': 'cgtmse',
            'name': 'CGTMSE',
            'fullName': 'Credit Guarantee Fund Trust for Micro & Small Enterprises',
            'icon': '🛡️',
            'amount': 'Up to ₹5 Crores',
            'stage': 'Growth Stage',
            'sector': 'Micro & Small Enterprises',
            'subsidy': 'Collateral-Free Credit Guarantee',
            'portal': 'https://www.cgtmse.in/',
            'eligibleIndustries': ['food', 'education', 'trading', 'software', 'manufacturing', 'other'],
            'eligibleStages': ['small', 'growth'],
            'eligibleFunding': ['25to1cr', 'above1cr'],
            'eligibleStates': ['all'],
            'baseScore': 82,
            'color': '#00C97C',
            'desc': 'CGTMSE provides collateral-free loans to micro and small enterprises by guaranteeing up to 85% of '
                    'the loan amount. Eliminates third-party guarantees or collateral. Available through member '
                    'lending institutions. Annual guarantee fee applies based on loan amount.',
            'steps': [{'t': 'Apply Through Member Bank',
                       'd': 'Approach any CGTMSE member lending institution with your project/business profile.'},
                      {'t': 'Bank Evaluates',
                       'd': 'Bank assesses your loan application independently. CGTMSE does not interfere in credit '
                            'decisions.'},
                      {'t': 'Bank Forwards to CGTMSE',
                       'd': 'Once bank approves, it forwards details to CGTMSE for guarantee cover registration.'},
                      {'t': 'Guarantee Registered',
                       'd': 'CGTMSE issues guarantee certificate. Annual Guarantee Fee (AGF) payable by '
                            'borrower/bank.'},
                      {'t': 'Loan Disbursement',
                       'd': 'Bank disburses the sanctioned collateral-free loan. Normal EMI repayment starts.'}],
            'docs': ['KYC Documents',
                     'Business Registration Certificate',
                     'Udyam Registration',
                     'Financial Statements 3yr',
                     'Bank Statements 6 months',
                     'Project Report',
                     'CA Certificate']},
 'clcss': {'id': 'clcss',
           'name': 'CLCSS',
           'fullName': 'Credit Linked Capital Subsidy Scheme',
           'icon': '⚙️',
           'amount': 'Up to ₹15 Lakhs Subsidy',
           'stage': 'Small Business',
           'sector': 'Manufacturing / Technology Upgrade',
           'subsidy': '15% Capital Subsidy on Tech Upgrade',
           'portal': 'https://msme.gov.in/',
           'eligibleIndustries': ['manufacturing', 'software'],
           'eligibleStages': ['small', 'growth'],
           'eligibleFunding': ['25to1cr', 'above1cr'],
           'eligibleStates': ['all'],
           'baseScore': 75,
           'color': '#8B5CF6',
           'desc': 'CLCSS provides 15% upfront capital subsidy for technology upgradation by small industries. Maximum '
                   'subsidy Γé╣15 lakhs on investment up to Γé╣1 crore in plant and machinery. Helps small '
                   'manufacturing units adopt modern, proven technology in 51 approved sub-sectors.',
           'steps': [{'t': 'Check Eligible Sub-Sector',
                      'd': 'Verify your industry is in the 51 approved sub-sectors on the CLCSS portal.'},
                     {'t': 'Apply Through Nodal Bank',
                      'd': 'Submit application through SIDBI, NABARD, or scheduled commercial banks (nodal agencies).'},
                     {'t': 'Purchase Equipment',
                      'd': 'Buy new plant and machinery from SIDBI/NABARD approved technology suppliers.'},
                     {'t': 'Submit Bills & Receipts',
                      'd': 'Submit proof of purchase. Bank verifies and recommends subsidy to nodal agency.'},
                     {'t': 'Subsidy Credit',
                      'd': '15% subsidy credited to your loan account or bank account directly.'}],
           'docs': ['Udyam Certificate',
                    'Project Report',
                    'Purchase Invoices of Machinery',
                    'Bank Loan Documents',
                    'CA-Certified Balance Sheet',
                    'SSI/MSME Registration']},
 'pli_food': {'id': 'pli_food',
              'name': 'PLI – Food Processing',
              'fullName': 'Production Linked Incentive Scheme for Food Processing',
              'icon': '🥫',
              'amount': '₹10,900 Crore Total Pool',
              'stage': 'Small / Growth',
              'sector': 'Food Processing',
              'subsidy': '4–10% Incentive on Incremental Sales',
              'portal': 'https://www.mofpi.gov.in/PLI',
              'eligibleIndustries': ['food'],
              'eligibleStages': ['small', 'growth'],
              'eligibleFunding': ['25to1cr', 'above1cr'],
              'eligibleStates': ['all'],
              'baseScore': 90,
              'color': '#F5A623',
              'desc': 'PLI Food Processing offers 4ΓÇô10% production-linked incentive on incremental sales above a '
                      'baseline year for food processing businesses. Targets innovative/organic products, millet-based '
                      'foods, ready-to-eat, marine products, and more. Minimum investment criteria apply per category.',
              'steps': [{'t': 'Check Eligibility Category',
                         'd': 'Review the 7 food processing categories ΓÇö innovative/organic, processing of '
                              'fruits/veg, marine, mozzarella etc.'},
                        {'t': 'Apply on MoFPI Portal',
                         'd': 'Submit online application on mofpi.gov.in with business financials and product '
                              'details.'},
                        {'t': 'Investment Commitment',
                         'd': 'Commit to minimum investment as per your category (Γé╣10L to Γé╣10Cr depending on '
                              'segment).'},
                        {'t': 'Sales Reporting',
                         'd': 'Report annual incremental sales to MoFPI. Incentive calculated on growth over base '
                              'year.'},
                        {'t': 'Incentive Disbursement',
                         'd': 'Incentive disbursed annually after verification of sales claims by MoFPI officials.'}],
              'docs': ['Udyam/IEM Registration',
                       'FSSAI License',
                       'Audited Financial Statements 3yr',
                       'Product Details & HS Code',
                       'Investment Plan',
                       'GST Returns']},
 'pmfme': {'id': 'pmfme',
           'name': 'PMFME Scheme',
           'fullName': 'PM Formalisation of Micro Food Processing Enterprises',
           'icon': '🏪',
           'amount': 'Up to ₹10 Lakhs Subsidy',
           'stage': 'Idea / Startup',
           'sector': 'Micro Food Processing',
           'subsidy': '35% Credit-Linked Capital Subsidy',
           'portal': 'https://pmfme.mofpi.gov.in/',
           'eligibleIndustries': ['food'],
           'eligibleStages': ['idea', 'startup'],
           'eligibleFunding': ['under5', '5to25'],
           'eligibleStates': ['all'],
           'baseScore': 88,
           'color': '#FF7534',
           'desc': 'PMFME Scheme supports existing micro food processing enterprises to formalize and upgrade. '
                   'Provides 35% credit-linked capital subsidy (max Γé╣10 lakhs per unit). Supports training, '
                   'branding, marketing, and common infrastructure. Focus on One District One Product (ODOP) approach.',
           'steps': [{'t': 'Identify ODOP Product',
                      'd': 'Check your district ODOP product list on pmfme.mofpi.gov.in.'},
                     {'t': 'Online Registration',
                      'd': 'Register on PMFME portal with Aadhaar, business details and product information.'},
                     {'t': 'Prepare DPR',
                      'd': 'Prepare Detailed Project Report with investment plan, machinery list, working capital '
                           'needs.'},
                     {'t': 'Bank Loan Application',
                      'd': 'Apply for bank loan. 35% subsidy will be front-ended/back-ended as per bank norms.'},
                     {'t': 'Subsidy Disbursement',
                      'd': 'After loan sanction and asset creation, 35% subsidy credited via bank.'}],
           'docs': ['Aadhaar Card',
                    'PAN Card',
                    'FSSAI Registration',
                    'Udyam Certificate',
                    'Land/Lease Agreement',
                    'DPR (Detailed Project Report)',
                    'Bank Account Details']},
 'startup_india': {'id': 'startup_india',
                   'name': 'Startup India',
                   'fullName': 'Startup India DPIIT Recognition & Benefits',
                   'icon': '🚀',
                   'amount': 'Tax Exemption + Fund of Funds',
                   'stage': 'Idea / Startup',
                   'sector': 'EdTech & Education Startups',
                   'subsidy': '3-Year Tax Holiday + IPR Support',
                   'portal': 'https://www.startupindia.gov.in/',
                   'eligibleIndustries': ['education', 'software'],
                   'eligibleStages': ['idea', 'startup'],
                   'eligibleFunding': ['under5', '5to25', '25to1cr'],
                   'eligibleStates': ['all'],
                   'baseScore': 85,
                   'color': '#F5A623',
                   'desc': 'DPIIT-recognised startups get 3-year income tax exemption under Section 80-IAC, '
                           'self-certification for 9 labour & environmental laws, IPR fast-tracking, and access to '
                           'Γé╣10,000 Crore Fund of Funds through SIDBI. EdTech startups building digital learning '
                           'platforms qualify strongly.',
                   'steps': [{'t': 'Incorporate Entity',
                              'd': 'Register as Pvt Ltd, LLP, or Partnership on MCA21. Must be less than 10 years '
                                   'old.'},
                             {'t': 'Apply on Startup India Hub',
                              'd': 'Submit DPIIT recognition application on startupindia.gov.in with business pitch '
                                   'deck.'},
                             {'t': 'Get DPIIT Recognition',
                              'd': 'Receive recognition number (usually within 2ΓÇô5 working days if documents are '
                                   'complete).'},
                             {'t': 'Apply for Tax Exemption',
                              'd': 'File application under Section 80-IAC through Income Tax portal after DPIIT '
                                   'recognition.'},
                             {'t': 'Access Fund of Funds',
                              'd': 'Apply through SIDBI-managed AIFs (Alternate Investment Funds) for equity '
                                   'funding.'}],
                   'docs': ['Certificate of Incorporation',
                            'MOA & AOA / LLP Agreement',
                            'PAN Card',
                            'Brief about Innovation/Scalability',
                            'Pitch Deck or Business Plan',
                            'Director/Partner Aadhaar & PAN']},
 'nsdc_skill': {'id': 'nsdc_skill',
                'name': 'NSDC Skill Loan',
                'fullName': 'National Skill Development Corporation Skill Loan Scheme',
                'icon': '🎓',
                'amount': 'Up to ₹1.5 Lakhs',
                'stage': 'Startup / New',
                'sector': 'Skill Training Institutes',
                'subsidy': 'Subsidised Skill Training Loan',
                'portal': 'https://www.nsdcindia.org/',
                'eligibleIndustries': ['education'],
                'eligibleStages': ['startup', 'small'],
                'eligibleFunding': ['under5', '5to25'],
                'eligibleStates': ['all'],
                'baseScore': 90,
                'color': '#1B8EF8',
                'desc': 'NSDC Skill Loan scheme (under Pradhan Mantri Kaushal Vikas Yojana) enables skill training '
                        'institutes to get subsidised loans for students who cannot afford fees. Institutes can also '
                        'avail NSDC partnership benefits including curriculum support, certification, and funding for '
                        'infrastructure.',
                'steps': [{'t': 'Partner with NSDC',
                           'd': 'Apply for NSDC Training Partner (TP) status on skillindiadigital.gov.in.'},
                          {'t': 'Get NSQF Aligned Courses',
                           'd': 'Align your courses to National Skills Qualifications Framework (NSQF) levels.'},
                          {'t': 'Register on PMKVY Portal',
                           'd': 'Register your training centre on pmkvyofficial.org for government-funded batches.'},
                          {'t': 'Run Government Batches',
                           'd': 'Train candidates under Short Term Training (STT) or Recognition of Prior Learning '
                                '(RPL).'},
                          {'t': 'Receive Training Cost',
                           'd': 'Government reimburses training cost per candidate after assessment and '
                                'certification.'}],
                'docs': ['MCA Registration (Pvt Ltd/LLP/Society)',
                         'Infrastructure Proof (photos)',
                         'Faculty Qualification Certificates',
                         'NSQF Course Alignment Document',
                         'PAN & GST Certificate',
                         'Bank Account Details']},
 'nsic_trading': {'id': 'nsic_trading',
                  'name': 'NSIC Support',
                  'fullName': 'National Small Industries Corporation – Marketing & Credit Support',
                  'icon': '🏬',
                  'amount': 'Credit Facilitation + Tender Support',
                  'stage': 'All Stages',
                  'sector': 'Trading / Manufacturing',
                  'subsidy': 'Free Tender Document + Govt Purchase Preference',
                  'portal': 'https://www.nsic.co.in/',
                  'eligibleIndustries': ['trading', 'manufacturing'],
                  'eligibleStages': ['idea', 'startup', 'small', 'growth'],
                  'eligibleFunding': ['under5', '5to25', '25to1cr', 'above1cr'],
                  'eligibleStates': ['all'],
                  'baseScore': 88,
                  'color': '#F5A623',
                  'desc': 'NSIC provides marketing and credit support to MSMEs. Key benefits: free tender documents '
                          'from government PSUs, single point registration for government procurement (25% of all '
                          'central government purchases reserved for MSMEs), raw material assistance, and bill '
                          'discounting facility.',
                  'steps': [{'t': 'NSIC Single Point Registration',
                             'd': 'Apply for SPRS on nsic.co.in. Allows bidding for government tenders without EMD.'},
                            {'t': 'Udyam Registration',
                             'd': 'Mandatory prerequisite. Register at udyamregistration.gov.in.'},
                            {'t': 'Apply for Raw Material Assistance',
                             'd': 'NSIC arranges bulk purchase of raw materials at competitive prices through '
                                  'empanelled suppliers.'},
                            {'t': 'Bill Discounting',
                             'd': 'Submit receivable invoices to NSIC for immediate liquidity via bill discounting '
                                  'facility.'},
                            {'t': 'Marketing Support',
                             'd': 'Participate in NSIC-organised buyer-seller meets, trade fairs, and export promotion '
                                  'events.'}],
                  'docs': ['Udyam Certificate',
                           'PAN & GST',
                           'Audited Financials 2yr',
                           'Bank Statement',
                           'Product/Goods Details',
                           'Tender/Order Copy (for bill discounting)',
                           'Director KYC']},
 'gem_portal': {'id': 'gem_portal',
                'name': 'GeM Portal',
                'fullName': 'Government e-Marketplace – MSME Seller Registration',
                'icon': '🛒',
                'amount': '₹2 Lakh Crore Annual Opportunity',
                'stage': 'All Stages',
                'sector': 'Trading / Products',
                'subsidy': 'Zero Commission for MSME Sellers',
                'portal': 'https://gem.gov.in/',
                'eligibleIndustries': ['trading', 'manufacturing'],
                'eligibleStages': ['startup', 'small', 'growth'],
                'eligibleFunding': ['under5', '5to25', '25to1cr'],
                'eligibleStates': ['all'],
                'baseScore': 85,
                'color': '#00C97C',
                'desc': 'GeM is the government e-marketplace where all central government departments and PSUs must '
                        'purchase goods and services. MSMEs get preference, zero seller commission, and faster payment '
                        '(within 10 days). Over Γé╣2 lakh crore annual procurement ΓÇö massive opportunity for '
                        'product-based traders.',
                'steps': [{'t': 'Register as Seller',
                           'd': 'Go to gem.gov.in and register as seller with Aadhaar, PAN, and Udyam certificate.'},
                          {'t': 'List Your Products',
                           'd': 'Add product listings with photos, specifications, MRP, and delivery terms.'},
                          {'t': 'Get Price Verified',
                           'd': 'GeM auto-verifies price competitiveness. Ensure pricing is competitive vs market.'},
                          {'t': 'Receive Orders',
                           'd': 'Government buyers raise purchase orders directly. Accept and confirm within 2 days.'},
                          {'t': 'Deliver & Get Paid',
                           'd': 'Deliver goods. Upload e-bill. Payment within 10 working days through PFMS.'}],
                'docs': ['Aadhaar Card',
                         'PAN Card',
                         'Udyam Certificate',
                         'GST Certificate',
                         'Bank Account Details',
                         'Product Photos & Specs',
                         'Trade Mark / BIS Certificate (if applicable)']},
 'meity_tide': {'id': 'meity_tide',
                'name': 'MeitY TIDE 2.0',
                'fullName': 'Technology Incubation and Development of Entrepreneurs 2.0',
                'icon': '💻',
                'amount': 'Up to ₹15 Lakhs per Startup',
                'stage': 'Idea / Startup',
                'sector': 'IT / Deep Tech / AI',
                'subsidy': 'Seed Funding + Incubation Support',
                'portal': 'https://meitystartuphub.in/',
                'eligibleIndustries': ['software'],
                'eligibleStages': ['idea', 'startup'],
                'eligibleFunding': ['under5', '5to25'],
                'eligibleStates': ['all'],
                'baseScore': 92,
                'color': '#1B8EF8',
                'desc': 'MeitY TIDE 2.0 supports IT/tech startups through 51 incubators across India. Provides up to '
                        'Γé╣15 lakhs seed funding per startup, mentoring, co-working space, cloud credits, and market '
                        'linkage. Focus areas: AI/ML, IoT, cybersecurity, healthcare IT, agriculture tech, fintech.',
                'steps': [{'t': 'Find TIDE 2.0 Incubator',
                           'd': 'Visit tide20.meity.gov.in to find participating incubator in your city/state.'},
                          {'t': 'Apply to Incubator',
                           'd': 'Submit startup application to chosen incubator with business plan and prototype '
                                'details.'},
                          {'t': 'Screening & Selection',
                           'd': 'Incubator screens applications. Present pitch to selection committee.'},
                          {'t': 'Incubation Agreement',
                           'd': 'Sign incubation agreement. Get seat allocation, mentors, and initial Γé╣5L seed '
                                'funding.'},
                          {'t': 'Milestone-Based Funding',
                           'd': 'Receive remaining seed funding (up to Γé╣15L) on achieving pre-set product/revenue '
                                'milestones.'}],
                'docs': ['DPIIT Startup Recognition',
                         'Incorporation Certificate',
                         'Pitch Deck',
                         'Prototype/Demo Video',
                         'Founder Aadhaar & PAN',
                         'Technology Description',
                         'Market Validation Evidence']},
 'stpi': {'id': 'stpi',
          'name': 'STPI Membership',
          'fullName': 'Software Technology Parks of India – Benefits & Facilities',
          'icon': '🖥️',
          'amount': 'Tax Exemption + Infrastructure',
          'stage': 'All Stages',
          'sector': 'Software / IT Export',
          'subsidy': '100% Income Tax Exemption on Export Profits',
          'portal': 'https://www.stpi.in/',
          'eligibleIndustries': ['software'],
          'eligibleStages': ['startup', 'small', 'growth'],
          'eligibleFunding': ['5to25', '25to1cr', 'above1cr'],
          'eligibleStates': ['all'],
          'baseScore': 88,
          'color': '#00C97C',
          'desc': 'STPI provides 100% FDI, high-speed internet, IT infrastructure, and export facilitation for '
                  'software exporters. STPI-registered units get 100% income tax exemption on export profits (under '
                  'Sec 10A). Also provides single-window clearance, import duty exemptions on capital goods, and '
                  'SOFTEX form filing.',
          'steps': [{'t': 'Apply for STPI Registration',
                     'd': 'Apply online at stpi.in for Letter of Approval (LoA) as STP unit.'},
                    {'t': 'Submit Project Report',
                     'd': 'Submit detailed project report with software product/service details, export projections.'},
                    {'t': 'LoA Issuance',
                     'd': 'STPI issues Letter of Approval within 30 days. Register lease/premises with STPI.'},
                    {'t': 'Import Capital Goods',
                     'd': 'Import duty-free IT hardware under STPI LoA. Install and commission equipment.'},
                    {'t': 'File SOFTEX Forms',
                     'd': 'File SOFTEX form monthly for each software export transaction. Maintain FIRC records.'}],
          'docs': ['MCA Incorporation Certificate',
                   'PAN & GST',
                   'Project Report',
                   'Lease Agreement for Premises',
                   'Director KYC',
                   'Software Export Contracts/LOIs',
                   'Audited Financials (for renewal)']},
 'sidbi_startup': {'id': 'sidbi_startup',
                   'name': 'SIDBI Startup Mitra',
                   'fullName': 'SIDBI Startup Mitra – Collateral-Free Tech Loans',
                   'icon': '💡',
                   'amount': 'Up to ₹2 Crores',
                   'stage': 'Startup / Growth',
                   'sector': 'Tech Startups & IT Companies',
                   'subsidy': 'Collateral-Free Loan + CGTMSE Cover',
                   'portal': 'https://www.sidbi.in/en/startup-mitra',
                   'eligibleIndustries': ['software'],
                   'eligibleStages': ['startup', 'small', 'growth'],
                   'eligibleFunding': ['25to1cr', 'above1cr'],
                   'eligibleStates': ['all'],
                   'baseScore': 85,
                   'color': '#FF7534',
                   'desc': 'SIDBI Startup Mitra provides collateral-free term loans and working capital to '
                           'DPIIT-recognised tech startups and IT MSMEs. Loans up to Γé╣2 crore with CGTMSE guarantee. '
                           'No physical collateral required. Quick processing with digital evaluation of startup '
                           'metrics and revenue projections.',
                   'steps': [{'t': 'DPIIT Recognition',
                              'd': 'Obtain DPIIT Startup recognition at startupindia.gov.in ΓÇö mandatory '
                                   'prerequisite.'},
                             {'t': 'Apply on SIDBI Portal',
                              'd': 'Submit online application on sidbi.in with business plan and financial '
                                   'projections.'},
                             {'t': 'Digital Evaluation',
                              'd': 'SIDBI evaluates using digital metrics ΓÇö MRR, growth rate, customer traction, '
                                   'team quality.'},
                             {'t': 'Loan Offer',
                              'd': 'SIDBI issues term sheet with loan amount, rate (typically 9ΓÇô12% p.a.) and '
                                   'tenure.'},
                             {'t': 'Disbursement',
                              'd': 'Loan disbursed within 15ΓÇô20 working days after agreement execution and CGTMSE '
                                   'coverage.'}],
                   'docs': ['DPIIT Recognition Certificate',
                            'Incorporation Certificate',
                            'Audited/CA-certified Financials',
                            'Bank Statement 12 months',
                            'Revenue Proof (invoices/MRR)',
                            'Pitch Deck / Business Plan',
                            'Director KYC']},
 'standup_india': {'id': 'standup_india',
                   'name': 'Stand-Up India',
                   'fullName': 'Stand-Up India Scheme for SC/ST/Women Entrepreneurs',
                   'icon': '🙋\u200d♀️',
                   'amount': '₹10 Lakhs – ₹1 Crore',
                   'stage': 'Startup / New',
                   'sector': 'All Sectors (SC/ST/Women)',
                   'subsidy': 'Composite Loan – No Collateral up to ₹25L',
                   'portal': 'https://www.standupmitra.in/',
                   'eligibleIndustries': ['manufacturing', 'food', 'trading', 'other'],
                   'eligibleStages': ['idea', 'startup'],
                   'eligibleFunding': ['5to25', '25to1cr'],
                   'eligibleStates': ['all'],
                   'baseScore': 90,
                   'color': '#E91E63',
                   'desc': 'Stand-Up India facilitates bank loans between Γé╣10 lakhs and Γé╣1 crore to at least one '
                           'SC/ST and one Woman borrower per bank branch for setting up greenfield enterprises in '
                           'manufacturing, services, or trading. Covers 75% project cost as term loan and working '
                           'capital. RBI mandated all scheduled banks to participate.',
                   'steps': [{'t': 'Check Eligibility',
                              'd': 'Must be SC/ST or Woman, 18+ years, setting up a new (greenfield) enterprise. No '
                                   'existing loans for same purpose.'},
                             {'t': 'Register on Stand-Up Mitra Portal',
                              'd': 'Register at standupmitra.in, create profile, and find nearest bank branch and loan '
                                   'details.'},
                             {'t': 'Submit Loan Application to Bank',
                              'd': 'Approach identified bank branch with project report. Bank must process within 15 '
                                   'days.'},
                             {'t': 'Bank Appraisal & Sanction',
                              'd': 'Bank evaluates project, conducts site visit. Loan sanctioned with up to 25% margin '
                                   'money from subsidy schemes.'},
                             {'t': 'Loan Disbursement',
                              'd': 'Loan disbursed in stages. Repayment tenure up to 7 years with max 18-month '
                                   'moratorium.'}],
                   'docs': ['SC/ST Certificate or Woman ID',
                            'Aadhaar & PAN',
                            'Project Report',
                            'Business Registration',
                            'Address Proof',
                            'Bank Statement 6 months',
                            'Quotations for machinery/equipment']},
 'zed_cert': {'id': 'zed_cert',
              'name': 'ZED Certification',
              'fullName': 'Zero Defect Zero Effect Certification for MSMEs',
              'icon': '✅',
              'amount': 'Up to 80% Subsidy on Certification',
              'stage': 'All Stages',
              'sector': 'Manufacturing',
              'subsidy': '₹1–5 Lakhs Subsidy + Quality Recognition',
              'portal': 'https://zed.msme.gov.in/',
              'eligibleIndustries': ['manufacturing'],
              'eligibleStages': ['startup', 'small', 'growth'],
              'eligibleFunding': ['under5', '5to25', '25to1cr'],
              'eligibleStates': ['all'],
              'baseScore': 85,
              'color': '#00C97C',
              'desc': 'ZED Certification is a quality and sustainability certification by Ministry of MSME. It has 3 '
                      'levels ΓÇö Bronze, Silver, Gold. MSMEs get up to 80% subsidy on certification cost (micro: 80%, '
                      'small: 60%, medium: 50%). ZED-certified MSMEs get priority in government procurement, lending '
                      'benefits, and international recognition.',
              'steps': [{'t': 'Register on ZED Portal',
                         'd': 'Create account at zed.msme.gov.in with Udyam Registration number.'},
                        {'t': 'Self-Assessment',
                         'd': 'Complete online self-assessment questionnaire covering 20 quality parameters.'},
                        {'t': 'Desktop Assessment',
                         'd': 'ZED assessor conducts desktop review of submitted documents and processes.'},
                        {'t': 'Site Assessment',
                         'd': 'Physical visit by certified ZED assessor to verify manufacturing processes and quality '
                              'systems.'},
                        {'t': 'Certification & Subsidy',
                         'd': 'Receive ZED Bronze/Silver/Gold certificate. Subsidy credited after certification.'}],
              'docs': ['Udyam Certificate',
                       'Quality Manual',
                       'Process Flow Charts',
                       'Product Test Reports',
                       'Environmental Compliance',
                       'Factory Layout Plan',
                       'Aadhaar & PAN']},
 'sri_fund': {'id': 'sri_fund',
              'name': 'SRI Fund',
              'fullName': 'Self-Reliant India (SRI) Fund',
              'icon': '📈',
              'amount': '₹50,000 Crore Pool',
              'stage': 'Growth Stage',
              'sector': 'All Sectors',
              'subsidy': 'Equity / Quasi-Equity Funding',
              'portal': 'https://www.nsic.co.in/SRIFund',
              'eligibleIndustries': ['food', 'education', 'trading', 'software', 'manufacturing', 'other'],
              'eligibleStages': ['small', 'growth'],
              'eligibleFunding': ['25to1cr', 'above1cr'],
              'eligibleStates': ['all'],
              'baseScore': 80,
              'color': '#1B8EF8',
              'desc': 'SRI Fund is a "Fund of Funds" that invests in Daughter Funds, which in turn invest in MSMEs for '
                      'equity/quasi-equity. Ideal for high-growth MSMEs looking for expansion capital without the '
                      'burden of monthly EMIs. Helps MSMEs transition to larger enterprises and potentially list on '
                      'stock exchanges.',
              'steps': [{'t': 'Identify Daughter Funds',
                         'd': 'Check NSIC website for list of approved Daughter Funds (Private Equity/VC funds) under '
                              'SRI.'},
                        {'t': 'Prepare Investment Pitch',
                         'd': 'Develop a strong business plan, growth projections, and valuation report.'},
                        {'t': 'Approach Fund Manager',
                         'd': 'Submit your investment proposal directly to the Daughter Fund managers.'},
                        {'t': 'Due Diligence',
                         'd': 'Funds will conduct rigorous financial, legal, and technical due diligence.'},
                        {'t': 'Investment & Scaling',
                         'd': 'Receive equity investment. Use funds for expansion. Fund exits via IPO or buyback '
                              'later.'}],
              'docs': ['Pitch Deck',
                       'Audited Financials (3 years)',
                       'Business Plan',
                       'Company Valuation Report',
                       'KYC of Promoters',
                       'Growth Strategy Doc']},
 'pms_scheme': {'id': 'pms_scheme',
                'name': 'PMS Scheme',
                'fullName': 'Procurement and Marketing Support Scheme',
                'icon': '📢',
                'amount': 'Up to ₹1.5 Lakhs',
                'stage': 'All Stages',
                'sector': 'Manufacturing / Services',
                'subsidy': 'Stall Rent Subsidy for Exhibitions',
                'portal': 'https://pms.msme.gov.in/',
                'eligibleIndustries': ['manufacturing', 'other'],
                'eligibleStages': ['startup', 'small', 'growth'],
                'eligibleFunding': ['under5', '5to25'],
                'eligibleStates': ['all'],
                'baseScore': 78,
                'color': '#00C97C',
                'desc': 'Assists MSMEs in market promotion and development. Provides financial assistance for '
                        'participating in domestic and international trade fairs, exhibitions, and buyer-seller meets. '
                        'Also supports digital marketing, e-commerce adoption, and packaging workshops.',
                'steps': [{'t': 'Check Event Calendar',
                           'd': 'View the list of approved trade fairs and exhibitions on the PMS portal.'},
                          {'t': 'Online Application',
                           'd': 'Apply at pms.msme.gov.in at least 30 days before the event.'},
                          {'t': 'Get Approval',
                           'd': 'Ministry of MSME issues approval letter for participation with subsidy.'},
                          {'t': 'Participate in Event',
                           'd': 'Set up your stall, showcase products, and network with buyers.'},
                          {'t': 'Submit Claim',
                           'd': 'Submit expenditure bills and participation report online for reimbursement.'}],
                'docs': ['Udyam Certificate',
                         'Event Brochure',
                         'Stall Quotation',
                         'PAN/GST',
                         'Cancelled Cheque',
                         'Participation Photo']},
 'sfurti': {'id': 'sfurti',
            'name': 'SFURTI',
            'fullName': 'Scheme of Fund for Regeneration of Traditional Industries',
            'icon': '🧺',
            'amount': 'Up to ₹5 Crores per Cluster',
            'stage': 'Cluster Stage',
            'sector': 'Traditional Industries',
            'subsidy': 'Soft Loan + Grant for Common Facilities',
            'portal': 'https://sfurti.msme.gov.in/',
            'eligibleIndustries': ['food', 'other'],
            'eligibleStages': ['small', 'growth'],
            'eligibleFunding': ['above1cr'],
            'eligibleStates': ['all'],
            'baseScore': 72,
            'color': '#8B5CF6',
            'desc': 'SFURTI supports traditional industries like khadi, village industries, and coir clusters by '
                    'setting up Common Facility Centres (CFCs). Provides soft loans and grants for shared machinery, '
                    'training, raw material banks, and marketing. Minimum 50 artisans per cluster required.',
            'steps': [{'t': 'Form a Cluster Group',
                       'd': 'Aggregate minimum 50 artisans/producers in your area around a common traditional '
                            'product.'},
                      {'t': 'Identify Nodal Agency',
                       'd': 'Approach KVIC, Coir Board, or any notified implementing agency as your nodal body.'},
                      {'t': 'Prepare Cluster DPR',
                       'd': 'Prepare Diagnostic Study Report and DPR for the CFC, training, and marketing plan.'},
                      {'t': 'Submit to MSME Ministry',
                       'd': 'Nodal agency submits project to MSME ministry for approval and fund release.'},
                      {'t': 'Implement & Operate CFC',
                       'd': 'Set up Common Facility Centre, conduct EDP training, and start production.'}],
            'docs': ['Cluster Formation Certificate',
                     'List of 50+ Artisans with Aadhaar',
                     'DPR & Diagnostic Study',
                     'Nodal Agency Letter',
                     'Land for CFC',
                     'Bank Account of Cluster Group']},
 'pm_vishwakarma': {'id': 'pm_vishwakarma',
                    'name': 'PM Vishwakarma',
                    'fullName': 'PM Vishwakarma Scheme for Artisans',
                    'icon': '🛠️',
                    'amount': '₹3 Lakhs Credit Support',
                    'stage': 'Artisan Stage',
                    'sector': 'Traditional Crafts',
                    'subsidy': '5% Interest Subvention + Toolkit Grant',
                    'portal': 'https://pmvishwakarma.gov.in/',
                    'eligibleIndustries': ['manufacturing', 'other'],
                    'eligibleStages': ['idea', 'startup'],
                    'eligibleFunding': ['under5', '5to25'],
                    'eligibleStates': ['all'],
                    'baseScore': 92,
                    'color': '#FF7534',
                    'desc': 'PM Vishwakarma Scheme provides end-to-end support to artisans and craftspeople who work '
                            'with their hands. It offers collateral-free enterprise development loans of up to ₹3 '
                            'Lakhs, skill training, toolkit incentives, and digital transaction incentives.',
                    'steps': [{'t': 'Artisan Registration',
                               'd': 'Apply online at pmvishwakarma.gov.in or through a local Common Service Centre '
                                    '(CSC) with Aadhaar and craft details.'},
                              {'t': 'Gram Panchayat Verification',
                               'd': 'Your artisan status is verified by the local Gram Panchayat or Urban Local Body.'},
                              {'t': 'Skill Training & Assessment',
                               'd': 'Undergo 5-7 days basic training. Get a daily stipend of ₹500 during training.'},
                              {'t': 'Receive Toolkit & Certificate',
                               'd': 'Receive a toolkit incentive of ₹15,000 and the PM Vishwakarma Certificate & ID '
                                    'Card.'},
                              {'t': 'Loan Disbursement',
                               'd': 'Apply for the first tranche of loan up to ₹1 Lakh at 5% interest rate. Pay back '
                                    'to unlock the second tranche of ₹2 Lakhs.'}],
                    'docs': ['Aadhaar Card',
                             'Mobile Number linked with Aadhaar',
                             'Bank Account Details',
                             'Ration Card (if applicable)',
                             'Evidence of Traditional Craft/Trade']},
 'scst_hub': {'id': 'scst_hub',
              'name': 'SC-ST Hub',
              'fullName': 'National SC-ST Hub',
              'icon': '🤝',
              'amount': 'Multiple Benefits',
              'stage': 'All Stages',
              'sector': 'SC/ST Entrepreneurs',
              'subsidy': 'Procurement Preference + Training',
              'portal': 'https://www.scsthub.in/',
              'eligibleIndustries': ['food', 'education', 'trading', 'software', 'manufacturing', 'other'],
              'eligibleStages': ['idea', 'startup', 'small', 'growth'],
              'eligibleFunding': ['under5', '5to25', '25to1cr'],
              'eligibleStates': ['all'],
              'baseScore': 85,
              'color': '#FF7534',
              'desc': 'Provides professional support to SC/ST entrepreneurs to fulfill the 4% procurement mandate by '
                      'CPSEs. Offers free training, vendor development programs, marketing assistance, and help with '
                      'credit facilitation. Hub offices located across India provide one-on-one handholding.',
              'steps': [{'t': 'Register with Hub',
                         'd': 'Visit scsthub.in or nearest Hub office to register as SC/ST entrepreneur.'},
                        {'t': 'Vendor Registration',
                         'd': 'Get assistance in registering as a vendor with major CPSEs like ONGC, BHEL, etc.'},
                        {'t': 'Skill Training',
                         'd': 'Enroll in free management and technical training programs specially for SC/ST MSMEs.'},
                        {'t': 'Market Access',
                         'd': 'Participate in special Vendor Development Programs (VDPs) and exhibitions with 100% '
                              'subsidy.'},
                        {'t': 'Credit Linkage',
                         'd': 'Hub helps in preparing project reports and securing loans from banks/SIDBI.'}],
              'docs': ['Caste Certificate (Mandatory)',
                       'Udyam Registration',
                       'Aadhaar & PAN',
                       'Business Address Proof',
                       'Bank Account']},
 'aspire': {'id': 'aspire',
            'name': 'ASPIRE',
            'fullName': 'Scheme for Promotion of Innovation, Rural Industries & Entrepreneurship',
            'icon': '💡',
            'amount': 'Up to ₹1 Crore for Incubation Centres',
            'stage': 'Idea / Startup',
            'sector': 'Agro-Rural / Innovation',
            'subsidy': 'Grant for Livelihood Business Incubators',
            'portal': 'https://aspire.msme.gov.in/',
            'eligibleIndustries': ['food', 'other'],
            'eligibleStages': ['idea', 'startup'],
            'eligibleFunding': ['25to1cr'],
            'eligibleStates': ['all'],
            'baseScore': 75,
            'color': '#00C97C',
            'desc': 'ASPIRE promotes innovation and rural entrepreneurship through Livelihood Business Incubators '
                    '(LBIs) and Technology Business Incubators (TBIs). Sets up incubators in partnership with host '
                    'institutes for agro-rural manufacturing. Also supports individual entrepreneurs through these '
                    'incubators.',
            'steps': [{'t': 'Find Nearest ASPIRE Incubator',
                       'd': 'Check aspire.msme.gov.in for list of approved LBIs and TBIs in your state.'},
                      {'t': 'Apply to Incubator',
                       'd': 'Submit your rural manufacturing/innovation idea to the nearest ASPIRE incubator.'},
                      {'t': 'Incubation Support',
                       'd': 'Selected startups get workspace, mentoring, prototyping support, and seed funding.'},
                      {'t': 'Product Development',
                       'd': 'Develop and test your product/service with incubator support over 12ΓÇô18 months.'},
                      {'t': 'Market Linkage',
                       'd': 'ASPIRE helps with market linkage, buyer-seller meets, and scaling support.'}],
            'docs': ['Business Idea Document',
                     'Aadhaar & PAN',
                     'Educational Certificates',
                     'Prototype/Sample (if any)',
                     'Bank Account',
                     'Address Proof']},
 'design_clinic': {'id': 'design_clinic',
                   'name': 'Design Clinic',
                   'fullName': 'Design Clinic Scheme for MSMEs',
                   'icon': '🎨',
                   'amount': 'Up to ₹40 Lakhs',
                   'stage': 'All Stages',
                   'sector': 'Manufacturing',
                   'subsidy': '60-75% Funding for Design Projects',
                   'portal': 'https://msme.gov.in/',
                   'eligibleIndustries': ['manufacturing'],
                   'eligibleStages': ['small', 'growth'],
                   'eligibleFunding': ['5to25', '25to1cr'],
                   'eligibleStates': ['all'],
                   'baseScore': 70,
                   'color': '#FF4466',
                   'desc': 'Design Clinic Scheme promotes design-led innovation and competitiveness in MSMEs. It '
                           'provides financial assistance of up to 60-75% for design projects to improve product '
                           'design, packaging, and branding, linking MSMEs with professional design consultants.',
                   'steps': [{'t': 'Project Proposal',
                              'd': 'Prepare a design project proposal detailing the product, design requirements, and '
                                   'cost estimates.'},
                             {'t': 'Submit Application',
                              'd': 'Apply online or through MSME Development Institutes with the project proposal and '
                                   'credentials.'},
                             {'t': 'Evaluation by Panel',
                              'd': 'The Design Clinic project evaluation committee reviews and approves the project '
                                   'and funding.'},
                             {'t': 'Consultant Engagement',
                              'd': 'Hire a professional design consultant/firm from the approved panel or register '
                                   'yours.'},
                             {'t': 'Implement & Get Grant',
                              'd': 'Complete the design project. Submit final design reports and invoices to claim the '
                                   '60-75% grant subsidy.'}],
                   'docs': ['Udyam Certificate',
                            'Detailed Design Project Proposal',
                            'Design Consultant Profile & Quotation',
                            'Audited Financials (2 years)',
                            'Pan Card & GSTIN']},
 'mse_cdp': {'id': 'mse_cdp',
             'name': 'MSE-CDP',
             'fullName': 'Micro & Small Enterprises Cluster Development Programme',
             'icon': '🏙️',
             'amount': 'Up to ₹30 Crores for Common Facility Centres',
             'stage': 'Cluster Stage',
             'sector': 'All Sectors (Cluster Based)',
             'subsidy': '70-90% Project Cost Grant',
             'portal': 'https://msme.gov.in/',
             'eligibleIndustries': ['manufacturing', 'food', 'other'],
             'eligibleStages': ['small', 'growth'],
             'eligibleFunding': ['above1cr'],
             'eligibleStates': ['all'],
             'baseScore': 65,
             'color': '#8B5CF6',
             'desc': 'MSE-CDP supports setting up Common Facility Centres (CFCs) in identified industrial clusters. '
                     'Government contributes 70% (general) to 90% (special category) of project cost. Supports shared '
                     'testing labs, design centres, common raw material stores, effluent treatment plants, and '
                     'technology upgradation in clusters.',
             'steps': [{'t': 'Form Cluster SPV',
                        'd': 'Form a Special Purpose Vehicle (SPV) with minimum 20 micro/small enterprises in the '
                             'cluster.'},
                       {'t': 'Diagnostic Study',
                        'd': 'Conduct diagnostic study to identify common needs ΓÇö testing, design, technology, '
                             'infrastructure.'},
                       {'t': 'Prepare DPR for CFC',
                        'd': 'Prepare Detailed Project Report for Common Facility Centre with cost estimates and '
                             'sustainability plan.'},
                       {'t': 'Submit to MSME Ministry',
                        'd': 'Submit DPR through state MSME Department to central MSE-CDP steering committee.'},
                       {'t': 'Implementation',
                        'd': 'After approval, implement CFC with 70ΓÇô90% government grant. Manage through cluster '
                             'SPV.'}],
             'docs': ['Cluster SPV Registration',
                      'List of 20+ Member MSMEs with Udyam',
                      'Diagnostic Study Report',
                      'DPR for CFC',
                      'Land Documents',
                      'State Government Recommendation',
                      'Bank Account of SPV']},
 'lean_mfg': {'id': 'lean_mfg',
              'name': 'Lean Mfg',
              'fullName': 'Lean Manufacturing Competitiveness Scheme',
              'icon': '📈',
              'amount': '80% Subsidy on Consultant Fees',
              'stage': 'All Stages',
              'sector': 'Manufacturing',
              'subsidy': 'Up to ₹36 Lakhs per Cluster',
              'portal': 'https://msme.gov.in/',
              'eligibleIndustries': ['manufacturing'],
              'eligibleStages': ['small', 'growth'],
              'eligibleFunding': ['5to25', '25to1cr'],
              'eligibleStates': ['all'],
              'baseScore': 68,
              'color': '#4A90E2',
              'desc': 'Lean Manufacturing Competitiveness Scheme helps MSMEs implement lean manufacturing techniques '
                      '(like 5S, Kaizen, Kanban, TPM) to reduce waste, increase productivity, and lower production '
                      'costs. It provides up to 80% subsidy on lean consultant fees.',
              'steps': [{'t': 'Form a Lean Cluster',
                         'd': 'Form a cluster of 6 to 10 MSME units (usually located in the same region or sector).'},
                        {'t': 'Select Lean Consultant',
                         'd': 'Choose a registered lean manufacturing consultant from the National Productivity '
                              'Council (NPC) panel.'},
                        {'t': 'Apply to NPC/MSME',
                         'd': 'Submit the application through the National Productivity Council or implementing '
                              'agency.'},
                        {'t': 'Lean Implementation',
                         'd': 'Implement lean techniques in phases (Diagnostic Study, 5S implementation, optimization) '
                              'over 12-18 months.'},
                        {'t': 'Claim Fee Subsidy',
                         'd': 'Submit progress reports at each milestone to claim the 80% subsidy on consultant '
                              'fees.'}],
              'docs': ['Udyam Certificate for all cluster units',
                       'Cluster Formation Agreement',
                       'Lean Consultant Engagement Letter',
                       'Diagnostic Study Report',
                       'Milestone Completion Certificates']},
 'ic_scheme': {'id': 'ic_scheme',
               'name': 'IC Scheme',
               'fullName': 'International Cooperation (IC) Scheme',
               'icon': '🌐',
               'amount': 'Financial Assistance for Foreign Expos',
               'stage': 'Growth Stage',
               'sector': 'Export Oriented',
               'subsidy': 'Airfare + Stall Rent Reimbursement',
               'portal': 'https://msme.gov.in/',
               'eligibleIndustries': ['manufacturing', 'food', 'software', 'other'],
               'eligibleStages': ['small', 'growth'],
               'eligibleFunding': ['25to1cr', 'above1cr'],
               'eligibleStates': ['all'],
               'baseScore': 74,
               'color': '#00C97C',
               'desc': 'International Cooperation (IC) Scheme facilitates technology upgrade, joint ventures, and '
                       'export promotion for MSMEs by providing financial assistance to participate in international '
                       'exhibitions, trade fairs, buyer-seller meets, and seminars abroad.',
               'steps': [{'t': 'Select Event',
                          'd': 'Identify an approved international trade fair, exhibition, or delegation you wish to '
                               'participate in.'},
                         {'t': 'Submit Application',
                          'd': 'Apply online at the IC portal (ic.msme.gov.in) at least 60 days before the event start '
                               'date.'},
                         {'t': 'Approval by Committee',
                          'd': "The MSME Ministry's screening committee reviews the application and sanctions the "
                               'travel and stall assistance.'},
                         {'t': 'Participate in Event',
                          'd': 'Attend the international exhibition, set up your stall, and engage in business '
                               'matchmaking.'},
                         {'t': 'Reimbursement Claim',
                          'd': 'Within 45 days of returning, submit air tickets, visa copies, stall invoices, and '
                               'photos to claim reimbursement.'}],
               'docs': ['Udyam Certificate',
                        'IEC (Import Export Code) License',
                        'Stall Booking Invoice & Payment Proof',
                        'Boarding Passes & Air Ticket Invoices',
                        'Visa Copy & Passport Stamps',
                        'GST Registration Certificate']}}


def match_schemes(industry, stage, funding, state):
    """
    Match user profile against all schemes and return ranked results.
    Returns list of schemes sorted by match score (highest first).
    """
    results = []
    
    # Map detailed industries to core categories for matching compatibility
    sector_mappings = {
        "agri": "food",
        "food": "food",
        "education": "education",
        "trading": "trading",
        "software": "software",
        "auto": "manufacturing",
        "chem": "manufacturing",
        "elec": "manufacturing",
        "leather": "manufacturing",
        "machinery": "manufacturing",
        "manufacturing": "manufacturing",
        "paper": "manufacturing",
        "rubber": "manufacturing",
        "textile": "manufacturing",
        "wood": "manufacturing",
        "const": "other",
        "handicraft": "other",
        "health": "other",
        "hosp": "other",
        "logistics": "other",
        "media": "other",
        "prof": "other",
        "other": "other"
    }
    mapped_industry = sector_mappings.get(industry, "other")

    # Map detailed stages to core categories
    stage_mappings = {
        "idea": "idea",
        "startup": "startup",
        "small": "small",
        "growth": "growth",
        "mature": "growth"
    }
    mapped_stage = stage_mappings.get(stage, "startup")
    
    funding_tiers = ["under5", "5to25", "25to1cr", "above1cr"]
    try:
        user_funding_idx = funding_tiers.index(funding)
    except ValueError:
        user_funding_idx = 1

    for scheme_id, scheme in SCHEMES.items():
        score = 0
        reasons = []

        # 1. Sector Relevance (Max 35 points)
        if mapped_industry in scheme.get("eligibleIndustries", []):
            score += 35
            reasons.append(f"Highly relevant for your sector")
        elif "all" in scheme.get("eligibleIndustries", []):
            score += 25
            reasons.append("Suitable for all business sectors")
        else:
            score += 5
            reasons.append("Sector mismatch")

        # 2. Stage Alignment (Max 30 points)
        if mapped_stage in scheme.get("eligibleStages", []):
            score += 30
            reasons.append(f"Perfect fit for your business stage")
        elif "all" in scheme.get("eligibleStages", []):
            score += 20
            reasons.append("Supports businesses at any stage")
        else:
            score += 5

        # 3. Funding Fit (Max 25 points)
        scheme_funding = scheme.get("eligibleFunding", [])
        if funding in scheme_funding:
            score += 25
            reasons.append("Matches your exact funding requirements")
        else:
            # Check proximity
            closest_diff = 4
            for sf in scheme_funding:
                try:
                    idx = funding_tiers.index(sf)
                    diff = abs(idx - user_funding_idx)
                    if diff < closest_diff:
                        closest_diff = diff
                except ValueError:
                    pass
            if closest_diff == 1:
                score += 15
                reasons.append("Close match for funding amount")
            else:
                score += 5
                
        # 4. State/Location (Max 10 points)
        if state in scheme.get("eligibleStates", []) or "all" in scheme.get("eligibleStates", []):
            score += 10
            reasons.append("Available in your location")

        # Cap at 98% for realism, min 30%
        score = min(98, max(30, score))

        # Only include if score is at least 40
        if score >= 40:
            scheme_data = {k: v for k, v in scheme.items() if k not in ["eligibleIndustries", "eligibleStages", "eligibleFunding", "eligibleStates", "baseScore"]}
            scheme_data["matchScore"] = score
            scheme_data["matchReasons"] = reasons
            results.append(scheme_data)

    # Sort descending by match score
    results.sort(key=lambda x: x["matchScore"], reverse=True)
    return results

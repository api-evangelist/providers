---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 245
  human_in_the_loop: 0
  name: Patsnap Agentic Access
  operation_count: 356
  slug: patsnap-agentic-access
  summary_line: 356 operations · 245 acting
api_count: 1
apis:
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: AI Translation APIs.
  name: Patsnap AI Translation API
  phrasing_intents:
  - id: t010HiroTranslationTranslate
    intent: Translate text between languages
    question: How do I translate a patent document from English into Japanese?
  - id: ai61AiTranslation
    intent: Translate text with the AI translation API
    question: Can my app auto-detect the language of text and translate it to Chinese?
  phrasing_ops: 2
  slug: patsnap-ai-translation-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Bio-Pharma Encyclopedia Q&A APIs.
  name: Patsnap Bio-Pharma Encyclopedia Q&A API
  phrasing_intents:
  - id: ai68-1ChatAiLsChat
    intent: Start a biomedical encyclopedia Q&A chat
    question: How do I start a biomedical Q&A chat that searches papers, patents and clinical trials?
  - id: ai68-2ChatAiLsStream
    intent: Get biomedical encyclopedia Q&A results
    question: How do I get the biomedical encyclopedia answer to a question I already started?
  phrasing_ops: 2
  slug: patsnap-bio-pharma-encyclopedia-q-a-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Biopharmaceutical Dictionary Data APIs.
  name: Patsnap Biopharmaceutical Dictionary Data API
  phrasing_intents:
  - id: b058DiseaseTherapeuticArea
    intent: Get a disease's therapeutic area
    question: What therapeutic area does a given disease belong to?
  - id: b049DrugTypeAutocomplete
    intent: Find a drug type ID by name
    question: How do I get the drug type ID for a drug class name?
  - id: b050DiseaseAutocomplete
    intent: Find a disease ID by name
    question: How do I get the disease ID for a condition name?
  - id: b051TargetAutocomplete
    intent: Find a target ID by name
    question: How do I get the target ID for a protein or gene name?
  - id: b052OrganizationAutocomplete
    intent: Find an organization ID by name
    question: How do I get the organization ID for a company or institution name?
  - id: b054MechanismActionAutocomplete
    intent: Find a mechanism action ID by name
    question: How do I get the mechanism action ID for a MOA name?
  - id: b055OutcomeAutocomplete
    intent: Find an outcome ID by name
    question: How do I get the outcome ID for a clinical trial result name?
  - id: b053DrugAutocomplete
    intent: Find a drug's ID by name
    question: How do I get a drug's ID when I only know its name?
  phrasing_ops: 10
  slug: patsnap-biopharmaceutical-dictionary-data-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Chemical and Bio Data APIs.
  name: Patsnap Chemical and Bio Data API
  phrasing_intents:
  - id: b067-1TaskSubmit
    intent: Recognize chemical structures in a document
    question: Can I upload a PDF or image to extract chemical structures mentioned in it?
  - id: b067-2OcsrTask
    intent: Check an OCSR structure recognition task
    question: Has my OCSR structure recognition task finished?
  - id: b068-2DocanalyzerGetextractmaterial
    intent: Get triplet results from a document analyzer job
    question: How do I retrieve the extracted chemical triplets from a document analyzer job?
  - id: b068-1DocanalyzerSubmitpdf
    intent: Start a triplet recognition task on a document
    question: Can I upload a patent or research paper to extract chemical triplets?
  - id: b001ChemicalOpenapiCompound
    intent: Search chemical structures by name, formula or SMILES
    question: How do I find a compound by its SMILES string?
  - id: b0034JobResult
    intent: Get sequence search results by job ID
    question: How do I page through the results of a sequence search job?
  - id: b003MotifJob
    intent: Search sequences for a motif
    question: Can I find patents containing a protein motif sequence?
  - id: b002CompoundPatents
    intent: List patents for a chemical structure
    question: Which patents mention a given InChIKey?
  phrasing_ops: 25
  slug: patsnap-chemical-and-bio-data-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Chemical SAR Extract APIs.
  name: Patsnap Chemical SAR Extract API
  phrasing_intents:
  - id: fileExtract
    intent: Extract SAR from a patent file
    question: How do I get SAR data from a patent number or PDF?
  - id: fileDetail
    intent: Get SAR extraction results
    question: Has my SAR extraction finished and what did it return?
  phrasing_ops: 2
  slug: patsnap-chemical-sar-extract-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Custom Aggregate Data APIs.
  name: Patsnap Custom Aggregate Data API
  phrasing_intents:
  - id: d005QuerySearchPatentV3
    intent: Search patents with a text query
    question: How do I search PatSnap's global patent database with a text query?
  - id: d101ReportdataLifeCycle
    intent: Get patent application trends over 10 years
    question: How many patent applications were filed each year over the last decade?
  - id: d007BasicPatentDataPatentDetail
    intent: Get a single patent's details
    question: How do I look up one patent by its patent number?
  - id: d102ReportdataApplicantRank
    intent: Rank applicants by patent count
    question: Who are the top patent applicants in a given technology area?
  - id: d103ReportdataApplicantTechnologyAnalysis
    intent: Analyze applicants' top IPC groups
    question: Which IPC main groups do the top applicants focus on?
  - id: d104ReportdataApplicantTrend
    intent: Show applicants' patent application trends
    question: How have the top applicants' patent filings changed year by year?
  - id: d105ReportdataCooperationApplicantAnalysis
    intent: Analyze applicants' cooperative partners
    question: Which applicants collaborate most with a given company?
  - id: d106ReportdataPatentTrend
    intent: Show patent filings, grants and grant rates over 10 years
    question: What has been the patent grant rate over the last decade?
  phrasing_ops: 25
  slug: patsnap-custom-aggregate-data-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Design Infringement 1v1 APIs.
  name: Patsnap Design Infringement 1v1 API
  phrasing_intents:
  - id: ai67-1AiInfringementDetection1v1Creation
    intent: Search design patents for infringement
    question: How do I check whether a product design infringes a design patent?
  - id: ai67-2AiInfringementDetection1v1Query
    intent: Get design infringement search results
    question: Where do I get the results of a design infringement search?
  phrasing_ops: 2
  slug: patsnap-design-infringement-1v1-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Design Infringement Search APIs.
  name: Patsnap Design Infringement Search API
  phrasing_intents:
  - id: ai39-1ImageSearchSubmit
    intent: Submit a design patent infringement search by image
    question: How do I check whether a product design infringes existing design patents?
  - id: ai39-2ImageSearchReport
    intent: Get a design infringement search result
    question: What did the design patent search find?
  phrasing_ops: 2
  slug: patsnap-design-infringement-search-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Drug Basic Data APIs.
  name: Patsnap Drug Basic Data API
  phrasing_intents:
  - id: b018DrugDetail
    intent: Get a drug's basic information
    question: What is the target and disease for a drug?
  - id: b020DrugDevStatus
    intent: Get a drug's development status
    question: What phase is a drug in, and in which country?
  - id: b019DrugApproval
    intent: Get a drug's approval information
    question: Has a drug been approved, and by which agency?
  - id: b040TargetDetail
    intent: Get a target's basic information
    question: What is the short name and alias of a target?
  - id: b021DrugSpecialApproval
    intent: Get a drug's special review status
    question: Has a drug been granted special review in a country?
  - id: b047DrugXdc
    intent: Get a drug's xDC details
    question: What targeting moiety, payload and linker does an xDC drug have?
  - id: b041TargetAnalysis
    intent: Analyze a target by organization, disease or drug type
    question: Which organizations are targeting a given target?
  - id: b059ApprovalFile
    intent: Download a drug approval file
    question: Can I download the approval file for a drug approval?
  phrasing_ops: 8
  slug: patsnap-drug-basic-data-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Drug Clinical Trial Data APIs.
  name: Patsnap Drug Clinical Trial Data API
  phrasing_intents:
  - id: b027ClinicalTrialContact
    intent: Get a clinical trial contact
    question: Who is the contact for a clinical trial?
  - id: b024ClinicalTrialDescription
    intent: Get a clinical trial description
    question: What is the description of a clinical trial?
  - id: b022ClinicalTrialDetail
    intent: Get basic information about a clinical trial
    question: What are the basic details of a clinical trial?
  - id: b026ClinicalTrialDesign
    intent: Get a clinical trial design
    question: What is the design of a clinical trial?
  - id: b025ClinicalTrialEligibility
    intent: Get a clinical trial's eligibility criteria
    question: Who is eligible to join a clinical trial?
  - id: b023ClinicalTrialRelatedEntity
    intent: Get related entities of a clinical trial
    question: Which companies or drugs are related to a clinical trial?
  - id: b032CtResultDetail
    intent: Get basic information about a clinical result
    question: What are the basic details of a drug clinical trial result?
  - id: b048CtResultGroup
    intent: Get group information for a clinical result
    question: What are the group-level results of a clinical trial?
  phrasing_ops: 8
  slug: patsnap-drug-clinical-trial-data-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Drug Mining Data APIs.
  name: Patsnap Drug Mining Data API
  phrasing_intents:
  - id: b031SynapseNews
    intent: Get a medical news article
    question: What does a specific medical news article say about a drug?
  - id: b039SynapseDrugDeal
    intent: Get a drug deal
    question: Who are the partners in a specific drug deal, and when was it announced?
  - id: b028PatentDetail
    intent: Get a patented drug and patent type
    question: Which patent covers a particular drug, and what type is it?
  - id: b070MedicineDetail
    intent: Get a translational medicine detail
    question: What are the details of a translational medicine project?
  - id: b030PaperDetail
    intent: Get a medical literature paper
    question: What is the title, journal and publication date of a medical paper?
  - id: b066AffinitySearch
    intent: Get antibody-antigen affinity details
    question: What antibody sequence and test conditions are recorded for an antibody-antigen pair?
  - id: b065AntibodySearch
    intent: Find antibody sequences for an antigen
    question: Which antibody sequences bind to a given antigen name?
  phrasing_ops: 7
  slug: patsnap-drug-mining-data-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Drug R&D Orgnization APIs.
  name: Patsnap Drug R&D Orgnization API
  phrasing_intents:
  - id: b033OrganizationPipeline
    intent: Get a company's drug pipeline
    question: What drug candidates is a biotech company developing?
  - id: b034OrganizationBasicInfo
    intent: Get a company's basic information
    question: What stock symbol and founding date does a company have?
  - id: b036OrganizationGrantFunding
    intent: Get a company's grant funding
    question: Which government grants has a company received?
  - id: b035OrganizationProfit
    intent: Get a company's profit and market cap
    question: What is a company's market cap and revenue?
  - id: b037OrganizationInvestment
    intent: Get a company's investment deals
    question: Which investors have backed a company?
  - id: b038OrganizationFinancing
    intent: Get a company's financing rounds
    question: What venture capital rounds has a company raised?
  phrasing_ops: 6
  slug: patsnap-drug-r-d-orgnization-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Drug Visual Analysis APIs.
  name: Patsnap Drug Visual Analysis  API
  phrasing_intents:
  - id: b057SynapseBullEyesPlot
    intent: Plot a bull's-eye view of drug development
    question: Can I see where a drug stands in development across organizations, targets, diseases or regions?
  - id: b064-1DrugSearchCreate
    intent: Create a drug monitoring alert
    question: How do I get alerts when a drug I'm tracking hits a milestone?
  - id: b064-2DrugSearchEdit
    intent: Edit a drug monitoring alert
    question: Can I change the events or frequency of an existing drug alert?
  - id: b074DrugMilestone
    intent: Get a drug's development milestones
    question: What milestones has a drug reached, and which organization is behind each?
  - id: b064-3DrugSearchQuery
    intent: Check a drug monitoring alert
    question: Has my drug monitoring alert fired yet?
  phrasing_ops: 5
  slug: patsnap-drug-visual-analysis-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Enterprise Basic Data APIs.
  name: Patsnap Enterprise Basic Data API
  phrasing_intents:
  - id: c002CompanyOutboundInvestment
    intent: Get outbound investment data for a company
    question: What outbound investment activity has a company been involved in?
  - id: c020CompanyStandardInformation
    intent: List a company's standards
    question: Which national, industry and local standards has a company been recognized for?
  - id: c013CompanyFinancingInformation
    intent: Get a company's financing events
    question: What financing rounds has a company raised?
  - id: c019CompanyIpoProcess
    intent: Get a company's IPO declaration information
    question: Has a company declared an IPO, and what stage is it at?
  - id: c021CompanyQualificationCertificate
    intent: List a company's certificates
    question: Which quality and safety certificates has a company obtained?
  - id: c001CompanyRegistrationInformation
    intent: Get a company's registration details
    question: What is a company's registered capital and status?
  - id: c003CompanyShareholderInformation
    intent: List a company's shareholders
    question: Who are the shareholders of a company?
  - id: c014CompanyTechnologyQualification
    intent: List a company's technology qualifications
    question: Which scientific and technological qualifications has a company been awarded?
  phrasing_ops: 14
  slug: patsnap-enterprise-basic-data-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Enterprise IP Data APIs.
  name: Patsnap Enterprise IP Data API
  phrasing_intents:
  - id: c034NewPlantVarietyApplication
    intent: Get new plant variety protection applications
    question: Which new plant variety protection applications has a company filed?
  - id: c034NewPlantVarietyIssue
    intent: Get new plant variety protection issues
    question: What plant variety protection issues has a company received?
  - id: c033SpecialIpDataIcDesign
    intent: Get integrated circuit layout designs
    question: Which integrated circuit layout designs have science and technology innovation enterprises registered?
  - id: c031SpecialIpDataEnterpriseTrademark
    intent: Get science and technology enterprise trademarks
    question: Which trademarks have science and technology innovation enterprises registered?
  - id: c032SpecialIpDataSoftwareCopyright
    intent: Get software copyright data
    question: Which software copyrights have science and technology innovation enterprises registered?
  - id: c046PatentPotentialBuyer
    intent: Find potential buyers for a patent
    question: Who might be interested in buying a particular patent?
  phrasing_ops: 6
  slug: patsnap-enterprise-ip-data-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Enterprise Persona Data APIs.
  name: Patsnap Enterprise Persona Data API
  phrasing_intents:
  - id: c007CompanyIndustryClassification
    intent: Classify a company by industry
    question: Which national economic sector is a company in, per GBC?
  - id: c005CompanyTechnologyLabel
    intent: Get a company's science and tech qualification labels
    question: What scientific and technological qualifications has a company been awarded?
  - id: c010CompanyStandardDevelopment
    intent: Get a company's standard formulation label
    question: Which standard formulation label does a company have?
  - id: c004CompanyAttribute
    intent: Get a company's attributes
    question: What is a company's tax credit rating and latest financing?
  - id: c009CompanyIndustrialTechnologyChain
    intent: Get a company's industrial technology chain labels
    question: Which industry chain nodes does a company belong to, and how many patents does it hold in each?
  - id: c011CompanyIntellectualProperty
    intent: Get a company's IP counts
    question: How many patents, trademarks and software copyrights does a company hold?
  - id: c006CompanyAwards
    intent: Get a company's awards
    question: Which science and technology, talent and patent awards has a company won?
  - id: c008CompanyProductTechnicalClassification
    intent: Classify a company's products and patents
    question: How are a company's products and patents classified?
  phrasing_ops: 8
  slug: patsnap-enterprise-persona-data-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Enterprise Tech Analysis APIs.
  name: Patsnap Enterprise Tech Analysis API
  phrasing_intents:
  - id: c114CompanyIndustryUniversityResearch
    intent: Count industry-university research cooperation
    question: How many industry-university research cooperation instances has a company had?
  - id: c112CompanyCorePatent
    intent: List a company's top 10 core patents
    question: What are the top 10 most valuable patents of a company?
  - id: c115CompanyIndustryUniversityResearchIpc
    intent: See R&D IPC groups in industry-university research
    question: Which IPC groups are the top industry-university research applicants in?
  - id: c116CompanyIndustryUniversityResearchRegionDistribution
    intent: See industry-university research by region
    question: Which regions lead industry-university research cooperation?
  phrasing_ops: 4
  slug: patsnap-enterprise-tech-analysis-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Enterprise Tech Evaluation APIs.
  name: Patsnap Enterprise Tech Evaluation API
  phrasing_intents:
  - id: c028CompanyEnterprisePatentRiskWarningBacktracking
    intent: Backtrack patent risk warnings for an enterprise
    question: Can I see an enterprise's patent pledge and litigation history for a past date?
  - id: c029CompanyEnterprisePatentRiskWarningTrend
    intent: Track changes in an enterprise's patent risk warnings
    question: Has a company's patent pledge or litigation risk increased over time?
  - id: c027CompanyEnterprisePatentRiskWarning
    intent: Get an enterprise's current patent risk warnings
    question: Is a company currently under patent pledge, litigation or invalid rejection risk?
  - id: c024CompanyTechnologyEvaluationIndicators
    intent: Get the index pool for a tech evaluation
    question: What index pool underlies a company's scientific and technological evaluation?
  - id: c022CompanyTechnologyEvaluation
    intent: Evaluate a company's tech innovation capability
    question: How innovative is a company's scientific and technological capability?
  - id: c023CompanyTechnologyIndicators
    intent: Get indicators for a tech evaluation
    question: Which indicators make up a company's scientific and technological evaluation?
  - id: c025CompanyCompanyGroupTechnologyEvaluationIndicators
    intent: Evaluate a company group's tech innovation
    question: How has a company group's technological innovation capability been penetrated?
  - id: c026CompanyTechnologyEvaluationIndicatorsBacktracking
    intent: Backtrack a company's tech evaluation indicators
    question: Can I see a company's historical tech evaluation indicators?
  phrasing_ops: 8
  slug: patsnap-enterprise-tech-evaluation-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Feasibility Analysis Assistant APIs.
  name: Patsnap Feasibility Analysis Assistant API
  phrasing_intents:
  - id: ai40-1AiFeasibilityAnalysisCreation
    intent: Generate a feasibility report for a technical solution
    question: Can an AI assistant assess whether a technical solution is feasible?
  - id: ai40-2AiFeasibilityAnalysisQuery
    intent: Get a feasibility analysis result
    question: Has my feasibility analysis finished?
  phrasing_ops: 2
  slug: patsnap-feasibility-analysis-assistant-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Formulation Assistant APIs.
  name: Patsnap Formulation Assistant API
  phrasing_intents:
  - id: m001-1AiFormulationAgentCreation
    intent: Assess a technical requirement for formulation
    question: Can I get an assistant report on a formulation requirement?
  - id: m001-2AiFormulationAgentQuery
    intent: Get a formulation agent's task results
    question: Did the formulation agent finish its assessment?
  phrasing_ops: 2
  slug: patsnap-formulation-assistant-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: FTO Search APIs.
  name: Patsnap FTO Search API
  phrasing_intents:
  - id: ai66-1FtoSubmit
    intent: Start a freedom-to-operate search
    question: How do I start a freedom-to-operate search from my product description?
  - id: ai66-2FeatureExtract
    intent: Extract technical features from an FTO task
    question: Which technical features did the AI extract from my product description?
  - id: ai66-3FeatureConfirm
    intent: Confirm technical features for an FTO search
    question: How do I confirm the technical features the FTO agent found?
  - id: ai66-4SearchAgent
    intent: Start the FTO patent search agent
    question: How do I kick off the patent search once my features are confirmed?
  - id: ai66-6ReportCreate
    intent: Create a freedom-to-operate report
    question: How do I generate a finished FTO report from my search results?
  - id: ai66-7ReportGet
    intent: Download an FTO search report
    question: Where do I download the finished FTO report?
  - id: ai66-8FeatureComparison
    intent: Add a comparison patent to an FTO task
    question: How do I manually add a patent to an FTO search?
  - id: ai66-5AgentResult
    intent: Get FTO search results
    question: What patent search results did the FTO agent return?
  phrasing_ops: 8
  slug: patsnap-fto-search-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Insights Company Report APIs.
  name: Patsnap Insights Company Report API
  phrasing_intents:
  - id: landscapeApiJobs
    intent: Submit a Landscape analysis job
    question: How do I start a Landscape analysis on a patent collection?
  - id: jobIdResult
    intent: Get the result of a Landscape job
    question: What did my Landscape job return?
  - id: jobIdStatus
    intent: Check the status of a Landscape job
    question: Is my Landscape job finished?
  - id: facetsFacetType
    intent: List all values of a Landscape facet
    question: What values exist for a Landscape facet type?
  - id: jobIdPatents
    intent: List all patents in a Landscape job
    question: Which patents are in my Landscape job?
  - id: facetTypeDetail
    intent: List patents for one Landscape facet
    question: Which patents belong to a particular Landscape facet?
  phrasing_ops: 6
  slug: patsnap-insights-company-report-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Literature Data APIs.
  name: Patsnap Literature Data API
  phrasing_intents:
  - id: l011LiteratureAuthorAffiliation
    intent: Get authors and affiliations for a paper
    question: Who are the authors and institutions behind a given paper?
  - id: l010LiteratureBibliography
    intent: Get bibliographic data for a paper
    question: What are the publication details of a paper?
  - id: l012LiteratureCitation
    intent: Get citation data for a paper
    question: How many times has a paper been cited?
  - id: l014LiteratureJournal
    intent: Get the journal a paper was published in
    question: Which journal published a given paper?
  - id: l001LiteratureQuerySearch
    intent: Search the literature database
    question: How do I search the literature database by title or abstract?
  phrasing_ops: 5
  slug: patsnap-literature-data-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: LS Search APIs.
  name: Patsnap LS Search API
  phrasing_intents:
  - id: b043NewsSearch
    intent: Search medical news
    question: What news articles exist about a drug or target?
  - id: b045DrugDealSearch
    intent: Search drug deals
    question: Which companies have licensed a drug for a disease?
  - id: b012ClinicalTrialSearch
    intent: Search clinical trials
    question: Which clinical trials are recruiting for a disease?
  - id: b044CtResultSearch
    intent: Search clinical trial results
    question: What were the outcomes of a trial for a drug?
  - id: b009CoreSearch
    intent: Search core drug patents
    question: Which core patents exist for a drug?
  - id: b007DrugSearch
    intent: Search drugs
    question: Which drugs are in development for a disease?
  - id: b011PaperSearch
    intent: Search medical literature
    question: Which research papers exist about a drug or target?
  - id: b069MedicineSearch
    intent: Search translational medicine data
    question: What translational medicine data exists for a drug or target?
  phrasing_ops: 9
  slug: patsnap-ls-search-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Novelty Check Assistant APIs.
  name: Patsnap Novelty Check Assistant API
  phrasing_intents:
  - id: m002-1AiNoveltyCheckAgentCreation
    intent: Assess a solution's novelty
    question: Can I get a novelty report for a technical solution I write?
  - id: m002-2AiNoveltyCheckAgentQuery
    intent: Get a novelty check result
    question: Where do I get the novelty report after submitting a solution?
  phrasing_ops: 2
  slug: patsnap-novelty-check-assistant-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Novelty Search APIs.
  name: Patsnap Novelty Search API
  phrasing_intents:
  - id: ai35-1NoveltySearchSubmit
    intent: Submit a technical solution for a novelty search
    question: How do I start a novelty search on a new invention idea?
  - id: ai35-2TechSolutionGet
    intent: Summarize the technical solution for a novelty check
    question: Can I get a concise summary of my technical solution for the novelty search?
  - id: ai35-3TechSolutionUpdate
    intent: Confirm the summarized technical solution
    question: How do I confirm the AI's summary of my technical solution?
  - id: ai35-5FeatureConfirm
    intent: Confirm the technical features for a novelty check
    question: How do I confirm the technical features extracted from my invention?
  - id: ai35-7NoveltySearchAgentSearch
    intent: Confirm search elements for a novelty check
    question: How do I confirm the keywords and classification numbers used in the novelty search?
  - id: ai35-4FeatureExtract
    intent: Extract technical features from a novelty task
    question: What technical features does the AI extract from my invention description?
  - id: ai35-6RetrievalElements
    intent: Generate search elements from confirmed features
    question: How do I generate keywords and classification numbers from my confirmed features?
  - id: ai35-10NoveltySearchExport
    intent: Create a novelty search report
    question: How do I generate a complete novelty search report?
  phrasing_ops: 12
  slug: patsnap-novelty-search-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Others APIs.
  name: Patsnap Others API
  phrasing_intents:
  - id: ai71AgentExportLink
    intent: Get an export link for an AI agent report
    question: How do I get a link to download an AI agent's report?
  - id: ai01NerDdtNer
    intent: Extract drug, disease and target names from text
    question: Can I pull out drug, disease and target names from a patent or news article?
  - id: ai72AgentHistory
    intent: Get a user's AI agent history
    question: Where can I see the history of AI agent tasks a user ran?
  - id: l016DocumentsDocParsing
    intent: Parse a document with OCR and layout detection
    question: How do I turn a scanned patent or lab report into searchable text?
  - id: l017DocumentsLayoutParsing
    intent: Detect a document's layout without OCR
    question: Can I get a document's layout structure without extracting its text?
  - id: ai72AgentBatchHistory
    intent: Batch-get AI agent history for several users
    question: How do I pull AI agent history for many users under one company at once?
  - id: ai88-1TechMonitorApiCompanyMonitors
    intent: List a company's tech monitors
    question: Which tech monitors exist for my company?
  - id: ai03NerNewsNer
    intent: Recognize entities in news text
    question: Can I identify companies, people and institutions mentioned in a news article?
  phrasing_ops: 11
  slug: patsnap-others-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Patent Basic Data APIs.
  name: Patsnap Patent Basic Data API
  phrasing_intents:
  - id: p021BasicPatentDataAbstractImage
    intent: Get a patent's front-page abstract image
    question: Where is the front-page abstract image of a patent?
  - id: p020BasicPatentDataPdfData
    intent: Get a patent's PDF document path
    question: How do I get the PDF of a patent?
  - id: p015BasicPatentDataBackwardCitation
    intent: Get patents that cite a patent
    question: Which patents cite this one?
  - id: p041BasicPatentDataSimpleLegalStatus
    intent: Get a patent's simple legal status
    question: Is this patent active, pending or inactive?
  - id: p042BasicPatentDataFulltextImage
    intent: Get fulltext images of a patent
    question: Can I page through a patent's fulltext images?
  - id: p016AdvancedPatentDataForwardCitation
    intent: Get detailed forward citation data
    question: Who cites this patent, and how?
  - id: p013BasicPatentDataLegalStatus
    intent: Get a patent's full legal status
    question: What is the full legal status of a patent?
  - id: p018BasicPatentDataClaimData
    intent: Get a patent's claims
    question: How many claims and independent claims does a patent have?
  phrasing_ops: 17
  slug: patsnap-patent-basic-data-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Patent Data Search APIs.
  name: Patsnap Patent Data Search API
  phrasing_intents:
  - id: p062ImageSearchSingleBatchResult
    intent: Get results of a batch image search job
    question: How do I fetch the results of an image batch search I submitted earlier?
  - id: p072ClassificationHelperSearch
    intent: Look up IPC, CPC or LOC classification details
    question: What IPC or CPC code matches a given patent classification term?
  - id: p071ClassificationHelperSectionSubclass
    intent: List subcategories of a classification code
    question: What subcategories exist under a given IPC or CPC code?
  - id: p075PatentNestedSearch
    intent: Search patents with nested facets
    question: Can I run a nested facet search on patents with a formula?
  - id: p001PatentQuerySearchCount
    intent: Count patents matching a query
    question: How many patents match a given text query?
  - id: p002PatentQuerySearch
    intent: Search patents with a formula
    question: Can I search the patent database with a formula and sort the results?
  - id: p004PatentCompanySearch
    intent: Find patents by original applicant
    question: Which patents were originally filed by a given company?
  - id: p005PatentCurrentSearch
    intent: Find patents by current assignee
    question: Which patents are currently assigned to a company?
  phrasing_ops: 19
  slug: patsnap-patent-data-search-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Patent Legal Data APIs.
  name: Patsnap Patent Legal Data API
  phrasing_intents:
  - id: p033AdvancedPatentDataSepData
    intent: Get standard essential patent data
    question: Which standards is a given patent declared essential to?
  - id: p031AdvancedPatentDataCustomsData
    intent: Get customs record data
    question: Has a patent been cited in a customs record?
  - id: p046AdvancedPatentDataStatusOfUnifiedPatentCourt
    intent: Get Unified Patent Court status
    question: Has a patent opted out of the Unified Patent Court?
  - id: p026AdvancedPatentDataLegalData
    intent: Get detailed patent legal data
    question: What legal status and events are recorded for a patent?
  - id: p030AdvancedPatentDataPledgeData
    intent: Get patent pledge data
    question: Who holds a patent as collateral, and when does the pledge start?
  - id: p047FeeGetFee
    intent: Get patent fee data by ticket
    question: How do I retrieve patent fee data once I have a ticket?
  - id: p032AdvancedPatentDataAwardData
    intent: Get patent award data
    question: Has a patent won any awards?
  - id: p028AdvancedPatentDataLicenseData
    intent: Get patent license data
    question: Who licenses a patent, and when does the license start?
  phrasing_ops: 13
  slug: patsnap-patent-legal-data-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Patent Mining Data APIs.
  name: Patsnap Patent Mining Data API
  phrasing_intents:
  - id: p023HighValueDataApplicationDomain
    intent: Classify a patent's application domain
    question: What application domain does a patent belong to?
  - id: p025HighValueDataTechProblemAndBenefitSummary
    intent: Summarize a patent's problem, benefit and approach
    question: What technical problem and benefit does a patent solve?
  - id: p022HighValueDataSeicClassification
    intent: Classify a patent into strategic industries
    question: Which strategic emerging industry does a patent fall into?
  - id: p024HighValueDataTechnologyTopic
    intent: Classify a patent's technology topic
    question: What technology topic does a patent cover?
  - id: p066HighValueDataPatentClassificationDescription
    intent: Describe patent classification codes
    question: What does a given IPC or CPC classification code mean?
  - id: p064BasicPatentDataPatentEnhancedData
    intent: Get enhanced patent bibliographic data
    question: What enhanced bibliographic data is available for a patent?
  - id: p101MaterialMaterialOntology
    intent: Extract material ontology labels from a patent
    question: Which material ontology labels appear in a patent's text?
  - id: p100MaterialPatentPum
    intent: Extract PUM data from a patent
    question: What property, unit and measurement data does a patent contain?
  phrasing_ops: 11
  slug: patsnap-patent-mining-data-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Patent Monitor and Export APIs.
  name: Patsnap Patent Monitor and Export API
  phrasing_intents:
  - id: p055PatentSearchTask
    intent: Get patent export results by task ID
    question: Where do I download the patent search results after my export task finishes?
  - id: p059PatentAlertDelete
    intent: Delete a patent monitor project
    question: How do I stop a patent monitor project I no longer need?
  - id: p055PatentSearchExport
    intent: Export patent search results
    question: How do I download a batch of patents matching a search query?
  - id: p057PatentAlertCheck
    intent: Check a patent monitor project for updates
    question: Has my patent monitor project found any new patents?
  - id: p056PatentAlertCreate
    intent: Create a patent monitor project
    question: How do I set up a patent alert that notifies me of new patents?
  - id: p058PatentAlertUpdate
    intent: Edit a patent monitor project
    question: How do I change the search query of an existing patent alert?
  phrasing_ops: 6
  slug: patsnap-patent-monitor-and-export-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Patent Valuation Data APIs.
  name: Patsnap Patent Valuation Data API
  phrasing_intents:
  - id: p040PatentValuationDataEconomicIndicators
    intent: Get a patent's economic valuation score
    question: What is the economic valuation score for a patent?
  - id: p037PatentValuationDataLegalIndicators
    intent: Get a patent's legal valuation score
    question: What is the legal valuation score of a patent?
  - id: p038PatentValuationDataMarketIndicators
    intent: Get a patent's market valuation score
    question: What is the market valuation score of a patent?
  - id: p035PatentValuationDataPatentValuation
    intent: Get a patent's overall valuation
    question: What is the overall valuation of a patent?
  - id: p051PatentValuationDataPatentAbility
    intent: Evaluate patentability from similar patents
    question: How patentable is a technology based on similar patents?
  - id: p039PatentValuationDataStrategicIndicators
    intent: Get a patent's strategic valuation score
    question: What is the strategic valuation score of a patent?
  - id: p036PatentValuationDataTechnologyIndicators
    intent: Get a patent's technology valuation score
    question: What is the technology valuation score of a patent?
  - id: p053PatentValuationDataOperationSituation
    intent: Evaluate a technology's operation situation
    question: How many of a technology's similar patents are still in force?
  phrasing_ops: 10
  slug: patsnap-patent-valuation-data-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Patsnap Academy Course APIs.
  name: Patsnap Academy Course API
  phrasing_intents:
  - id: ac01AcademyCourseList
    intent: List courses in the academy
    question: What courses are available in the Patsnap Academy for my company?
  - id: ac02AcademyCourseDetails
    intent: Get an academy course's details
    question: What does a particular academy course cover?
  - id: ac03AcademyAttachDownload
    intent: Get a courseware file for download
    question: Can I download the course materials for a patent course?
  phrasing_ops: 3
  slug: patsnap-patsnap-academy-course-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Patsnap Analysis Report APIs.
  name: Patsnap Analysis Report API
  phrasing_intents:
  - id: r001TaskCreateNoLogo
    intent: Generate an enterprise innovation report without the logo
    question: How do I get an enterprise innovation capability report without Patsnap's logo?
  - id: r001TaskCreate
    intent: Generate an enterprise innovation report with the logo
    question: How do I generate a company innovation report with Patsnap's logo?
  - id: r002TaskCreate
    intent: Generate a patent value report with the logo
    question: How do I get a patent value report with Patsnap's logo?
  - id: r002JobIdStatus
    intent: Download a patent value report
    question: How do I download a patent value report once its job is done?
  - id: r001JobIdStatus
    intent: Download an enterprise innovation report
    question: How do I download an enterprise innovation report once its job is done?
  - id: r003PatentValuationDataPrePatentEvaluationCreate
    intent: Evaluate a patent idea before filing
    question: How do I get a pre-patent evaluation of a technology solution before filing?
  - id: r003PatentValuationDataPrePatentEvaluationExport
    intent: Download a pre-patent evaluation report
    question: How do I download a pre-patent evaluation report?
  - id: r004-3JobIdStatus
    intent: Download a technical idea validation report
    question: How do I download a technical idea validation report?
  phrasing_ops: 11
  slug: patsnap-patsnap-analysis-report-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Patsnap LLM APIs.
  name: Patsnap LLM API
  phrasing_intents:
  - id: ai07ChatCcGptStream
    intent: Ask a general question with CC GPT
    question: Can I ask a general question through the CC GPT model?
  - id: ai50ChatPatGptStream
    intent: Ask a patent question with Pat GPT
    question: Can Pat GPT answer technical questions about patents?
  - id: ai20ChatPharmGptStream
    intent: Ask a life sciences question with Hiro-LS
    question: Can Hiro-LS answer questions about clinical trials or drug patents?
  phrasing_ops: 3
  slug: patsnap-patsnap-llm-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: R&D solution search APIs.
  name: Patsnap R&D solution search API
  phrasing_intents:
  - id: methodServicesSolutionSearch
    intent: Find related solution cases for a technical question
    question: Can I find related solution cases from the solution library for a technical problem?
  phrasing_ops: 1
  slug: patsnap-r-d-solution-search-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Specification Drafting APIs.
  name: Patsnap Specification Drafting API
  phrasing_intents:
  - id: ai37-2InitResultCnipa
    intent: Get initialization result for a CNIPA patent draft
    question: How do I get the initialization result for a CNIPA patent drafting task?
  - id: ai37-3ExtractFeatureCnipa
    intent: Extract technical features for a CNIPA patent draft
    question: How do I extract the technical features of a CNIPA patent draft?
  - id: ai37-1InitCnipa
    intent: Start a Chinese patent specification draft
    question: How do I kick off patent specification drafting from my disclosure and claims?
  - id: ai37-4GenerateReportCnipa
    intent: Generate a CNIPA patent specification report
    question: How do I generate a complete CNIPA patent specification report?
  - id: ai37-5SpecificationDownloadReport
    intent: Download a CNIPA patent specification report
    question: How do I download the finished CNIPA patent specification report?
  phrasing_ops: 5
  slug: patsnap-specification-drafting-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Tech Pre-research Report APIs.
  name: Patsnap Tech Pre-research Report API
  phrasing_intents:
  - id: ai34-2CreationCustomDir
    intent: Create a pre-research report from a custom directory
    question: How do I generate a pre-research report from a directory I already set up?
  - id: ai34-3QuickSearchReportQuery
    intent: Check a quick-search report's generation status
    question: Has my quick-search report finished generating?
  - id: ai34-1QuickSearchReportCreation
    intent: Create a pre-research report from a question
    question: How do I get a pre-research report by asking a question about a technology?
  phrasing_ops: 3
  slug: patsnap-tech-pre-research-report-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Tech Solution Exploration APIs.
  name: Patsnap Tech Solution Exploration API
  phrasing_intents:
  - id: ai33-1Step1V3
    intent: Start a technical solution generation task
    question: How do I kick off a multi-step technical solution generation process?
  - id: ai33-2Step2V3
    intent: Get solution recommendation options
    question: What solution recommendations does the AI offer for my task?
  - id: ai33-5Step4V3
    intent: Select solution directions and generate the final solution
    question: How do I pick technical directions and finish generating the final solution?
  - id: ai33-4Step3QueryV3
    intent: Get direction results for a solution task
    question: What technical direction results did the solution task produce?
  - id: ai33-3Step3SubmitV3
    intent: Select solution recommendations and generate directions
    question: How do I pick a solution recommendation and start direction generation?
  - id: ai33-6Step5V3
    intent: Get the final technical solution
    question: What is the final technical solution generated for my task?
  phrasing_ops: 6
  slug: patsnap-tech-solution-exploration-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Tech Solution Exploration(Materials) APIs.
  name: Patsnap Tech Solution Exploration(Materials) API
  phrasing_intents:
  - id: ai73-2FindSolutionRecommend
    intent: Get recommended technical solutions for a task
    question: What technical solutions does the AI recommend for my materials task?
  - id: ai73-3FindSolutionConfirmRecommend
    intent: Confirm recommended solutions and start a mind map
    question: How do I confirm the recommended solutions and start generating a mind map?
  - id: ai73-1FindSolutionSubmit
    intent: Submit a materials problem to find solutions
    question: How do I submit a materials problem for the AI to find solutions?
  - id: ai73-6FindSolutionCitationReferenceList
    intent: List citations for a mind map node
    question: Which references support a particular node in my materials mind map?
  - id: ai73-7FindSolutionNodeReference
    intent: Get reference details for a mind map node
    question: What technical principle and engineering reliability does a mind map node have?
  - id: ai73-4FindSolutionThinking
    intent: Get the AI's thinking process for a task
    question: How did the AI break down my materials problem?
  - id: ai73-9FindSolutionImplementationResponse
    intent: Get the implementation plan for a node
    question: What does the generated implementation plan say for a specific node?
  - id: ai73-5FindSolutionMind
    intent: Get the materials technical mind map
    question: Can I see the generated materials technical mind map?
  phrasing_ops: 9
  slug: patsnap-tech-solution-exploration-materials-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Technical Disclosure APIs.
  name: Patsnap Technical Disclosure API
  phrasing_intents:
  - id: ai32-3PatentDisclosureDownload
    intent: Download a generated patent technical disclosure
    question: How do I download the technical disclosure document after AI writes it?
  - id: ai32-2PatentDisclosureGenerate
    intent: Generate a patent technical disclosure from highlights
    question: Can AI draft a patent technical disclosure from the highlights I gave it?
  - id: ai32-1PatentDisclosureTechMeans
    intent: Extract key technical elements from a solution
    question: Can I extract the technical means from a long program description?
  phrasing_ops: 3
  slug: patsnap-technical-disclosure-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Technical Q&A APIs.
  name: Patsnap Technical Q&A API
  phrasing_intents:
  - id: ai36-1TechnicalQaSubmit
    intent: Ask a technical question and get an answer
    question: How do I ask an AI a technical question and get a generated answer?
  - id: ai36-2TechnicalQaReport
    intent: Get the answer to a submitted technical question
    question: Where do I get the answer to a technical question I submitted earlier?
  phrasing_ops: 2
  slug: patsnap-technical-q-a-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Technology Key Report APIs.
  name: Patsnap Technology Key Report API
  phrasing_intents:
  - id: a011InsightsPatentTypeTrend
    intent: Compare patent type trends over time
    question: How has the number of invention, utility model and design patents changed over the last decade?
  - id: a106InsightsCompanyMostCitedLatest
    intent: Find a company's most cited patents
    question: Which patents in a company's portfolio have been cited most often?
  - id: a104InsightsCompanyPatentTrends
    intent: Show a company's patent application and issue trend
    question: How has a company's patent filing and grant rate changed over time?
  - id: a109InsightsCompanySimpleLegalStatus
    intent: Break down a company's patent legal status
    question: What proportion of a company's patents are active, pending or inactive?
  - id: a010InsightsPortfolioValue
    intent: Assess a technology space's patent valuation
    question: How valuable is a particular technology space based on patent valuation?
  - id: a007InsightsApplicantRanking
    intent: Rank companies by patent portfolio size
    question: Who are the largest patent holders in a technology field?
  - id: a009InsightsMostAsserted
    intent: Find the most litigated patents
    question: Which patents have been involved in the most litigation?
  - id: a003InsightsWheelOfInnovation
    intent: Map keywords in a technology space
    question: What keywords and phrases are common in a technology space?
  phrasing_ops: 24
  slug: patsnap-technology-key-report-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Telecom APIs.
  name: Patsnap Telecom API
  phrasing_intents:
  - id: t001TaskAicc
    intent: Get an AI SEP analysis for a patent
    question: Is this patent a standard essential patent according to AI?
  phrasing_ops: 1
  slug: patsnap-telecom-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: TFFI Enterprise Evaluation (Level5) APIs.
  name: Patsnap TFFI Enterprise Evaluation (Level5) API
  phrasing_intents:
  - id: dp004EstimateCompanyIndexWarning
    intent: Get innovation company risk warnings
    question: Does this company have any risk warnings for its innovation evaluation?
  - id: dp003InnovationCompanyWarning
    intent: Look up risk warnings for innovation companies
    question: Has there been an early risk warning for a science and tech company?
  - id: dp002InnovationCompanyValuationIndicators
    intent: Get innovation company valuation indicators
    question: What specific indicators make up an innovation company's evaluation score?
  - id: dp001InnovationCompanyValuation
    intent: Get innovation company comprehensive evaluation
    question: What is the overall innovation evaluation score for a company?
  - id: dp005EstimateCompanyIndex
    intent: Get innovation company evaluation score and indicators
    question: What is the innovation evaluation score and its indicator breakdown for a company?
  phrasing_ops: 5
  slug: patsnap-tffi-enterprise-evaluation-level5-api
- baseURL: https://connect.patsnap.com
  baseurl_source: declared
  description: Trademark Data APIs.
  name: Patsnap Trademark Data API
  phrasing_intents:
  - id: t002TrademarkImageSearch
    intent: Search for similar trademarks by image
    question: How do I find trademarks similar to a logo I have as a file?
  - id: t001TrademarkSearch
    intent: Search trademarks by name, applicant or number
    question: Can I search trademarks by applicant name?
  - id: t010DataDetail
    intent: Get a trademark's full details
    question: What are the full details of a trademark by its application number?
  phrasing_ops: 3
  slug: patsnap-trademark-data-api
artifact_total: 106
collections:
- collection_type: open
  name: Patsnap Open Platform AI Translation API
  slug: open-patsnap-ai-translation-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Bio-Pharma Encyclopedia Q&A API
  slug: open-patsnap-bio-pharma-encyclopedia-q-a-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Biopharmaceutical Dictionary Data API
  slug: open-patsnap-biopharmaceutical-dictionary-data-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Chemical and Bio Data API
  slug: open-patsnap-chemical-and-bio-data-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Chemical SAR Extract API
  slug: open-patsnap-chemical-sar-extract-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Custom Aggregate Data API
  slug: open-patsnap-custom-aggregate-data-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Design Infringement 1v1 API
  slug: open-patsnap-design-infringement-1v1-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Design Infringement Search API
  slug: open-patsnap-design-infringement-search-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Drug Basic Data API
  slug: open-patsnap-drug-basic-data-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Drug Clinical Trial Data API
  slug: open-patsnap-drug-clinical-trial-data-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Drug Mining Data API
  slug: open-patsnap-drug-mining-data-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Drug R&D Orgnization API
  slug: open-patsnap-drug-r-d-orgnization-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Drug Visual Analysis API
  slug: open-patsnap-drug-visual-analysis-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Enterprise Basic Data API
  slug: open-patsnap-enterprise-basic-data-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Enterprise IP Data API
  slug: open-patsnap-enterprise-ip-data-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Enterprise Persona Data API
  slug: open-patsnap-enterprise-persona-data-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Enterprise Tech Analysis API
  slug: open-patsnap-enterprise-tech-analysis-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Enterprise Tech Evaluation API
  slug: open-patsnap-enterprise-tech-evaluation-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Feasibility Analysis Assistant API
  slug: open-patsnap-feasibility-analysis-assistant-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Formulation Assistant API
  slug: open-patsnap-formulation-assistant-api
- collection_type: open
  name: Patsnap Open Platform AI Translation FTO Search API
  slug: open-patsnap-fto-search-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Insights Company Report API
  slug: open-patsnap-insights-company-report-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Literature Data API
  slug: open-patsnap-literature-data-api
- collection_type: open
  name: Patsnap Open Platform AI Translation LS Search API
  slug: open-patsnap-ls-search-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Novelty Check Assistant API
  slug: open-patsnap-novelty-check-assistant-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Novelty Search API
  slug: open-patsnap-novelty-search-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Others API
  slug: open-patsnap-others-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Patent Basic Data API
  slug: open-patsnap-patent-basic-data-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Patent Data Search API
  slug: open-patsnap-patent-data-search-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Patent Legal Data API
  slug: open-patsnap-patent-legal-data-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Patent Mining Data API
  slug: open-patsnap-patent-mining-data-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Patent Monitor and Export API
  slug: open-patsnap-patent-monitor-and-export-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Patent Valuation Data API
  slug: open-patsnap-patent-valuation-data-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Patsnap Academy Course API
  slug: open-patsnap-patsnap-academy-course-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Patsnap Analysis Report API
  slug: open-patsnap-patsnap-analysis-report-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Patsnap LLM API
  slug: open-patsnap-patsnap-llm-api
- collection_type: open
  name: Patsnap Open Platform AI Translation R&D solution search API
  slug: open-patsnap-r-d-solution-search-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Specification Drafting API
  slug: open-patsnap-specification-drafting-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Tech Pre-research Report API
  slug: open-patsnap-tech-pre-research-report-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Tech Solution Exploration API
  slug: open-patsnap-tech-solution-exploration-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Tech Solution Exploration(Materials) Tech Solution Exploration(Materials) Tech Solution Exploration(Materials) API
  slug: open-patsnap-tech-solution-exploration-materials-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Technical Disclosure API
  slug: open-patsnap-technical-disclosure-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Technical Q&A API
  slug: open-patsnap-technical-q-a-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Technology Key Report API
  slug: open-patsnap-technology-key-report-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Telecom API
  slug: open-patsnap-telecom-api
- collection_type: open
  name: Patsnap Open Platform AI Translation TFFI Enterprise Evaluation (Level5) TFFI Enterprise Evaluation (Level5) TFFI Enterprise Evaluation (Level5) API
  slug: open-patsnap-tffi-enterprise-evaluation-level5-api
- collection_type: open
  name: Patsnap Open Platform AI Translation Trademark Data API
  slug: open-patsnap-trademark-data-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.patsnap.com/pricing
- group: commercial
  href: https://artifacts.apis.io/patsnap/plans/patsnap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/patsnap-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.patsnap.com/media/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.patsnap.com/feed/
- group: other
  href: https://artifacts.apis.io/patsnap/capabilities/patsnap-capability-edges.yml
  title: Patsnap Business Capability Map
  type: CapabilityMap
  url: capabilities/patsnap-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/patsnap/mcp/patsnap-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/patsnap-mcp.yml
- group: agent
  href: https://artifacts.apis.io/patsnap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/patsnap/llms/patsnap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/patsnap-llms.txt
- group: other
  href: https://artifacts.apis.io/patsnap/overlays/patsnap-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/patsnap-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/patsnap/conventions/patsnap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/patsnap-conventions.yml
- group: design
  href: https://artifacts.apis.io/patsnap/errors/patsnap-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/patsnap-error-codes.yml
- group: design
  href: https://artifacts.apis.io/patsnap/lifecycle/patsnap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/patsnap-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/patsnap/conformance/patsnap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/patsnap-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://open.patsnap.com/
- group: design
  href: https://artifacts.apis.io/patsnap/components/patsnap-components.yml
  title: ''
  type: Components
  url: components/patsnap-components.yml
- group: design
  href: https://artifacts.apis.io/patsnap/data-model/patsnap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/patsnap-data-model.yml
- group: agent
  href: https://artifacts.apis.io/patsnap/well-known/patsnap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/patsnap-well-known.yml
- group: auth
  href: https://artifacts.apis.io/patsnap/well-known/patsnap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/patsnap-security.txt
- group: auth
  title: ''
  type: Security
  url: https://patsnap.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/patsnap/security/patsnap-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/patsnap-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/patsnap/security/patsnap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patsnap-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/patsnap/agentic-access/patsnap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/patsnap-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://patsnap.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.patsnap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://open.patsnap.com/devportal/guides
- group: docs
  title: ''
  type: APIReference
  url: https://open.patsnap.com/devportal/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://open.patsnap.com/devportal/guides/authentication
- group: start
  title: ''
  type: Sandbox
  url: https://open.patsnap.com/devportal/api-sandbox
- group: operate
  title: ''
  type: Support
  url: https://help.patsnap.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.patsnap.com/resources/blog/
- group: start
  title: ''
  type: SignUp
  url: https://open.patsnap.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.patsnap.com/legal
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.patsnap.com/legal
- group: other
  href: https://artifacts.apis.io/patsnap/compliance/patsnap-compliance.yml
  title: ''
  type: Attestations
  url: compliance/patsnap-compliance.yml
created: '2026-07-17'
description: Patsnap is an AI-native innovation intelligence platform for patent, R&D and life-sciences data, serving more than 18,000 innovators worldwide. Its Eureka Open Platform exposes 300+ REST API endpoints (patent search, patent legal and mining data, enterprise and drug intelligence, and Eureka AI/LLM capabilities) across 210M+ patents and 2B+ structured data points, plus hosted MCP servers, 140+ Agent Skills and embeddable UI widgets. Backed by SoftBank Vision Fund and Hongshan (Sequoia China), Patsnap is headquartered in Singapore with offices in London, Tokyo, Shanghai and Toronto.
finops:
- has_sources: true
  method: derived
  name: Patsnap Finops
  primary_unit: credits
  service_category: ''
  slug: patsnap-finops
  template: false
image: https://www.patsnap.com/favicon.ico
layout: provider
mcp_servers:
- description: Patsnap operates a hosted (remote) MCP surface as part of the Eureka Open Platform. Each MCP server is a domain-scoped bundle of Patsnap tools (patent search, life-sciences, R&D intelligence) that age
  name: Patsnap MCP Server
  slug: patsnap-eureka
modified: '2026-10-06'
name: Patsnap
nav: Providers
network: true
overview: 'Patsnap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including AI Translation API, Bio-Pharma Encyclopedia Q&A API, Biopharmaceutical Dictionary Data API, and 44 more. Tagged areas include Company, Technology, Patents, Intellectual Property, and Innovation Intelligence.


  The Patsnap catalog on APIs.io includes 1 Spectral governance ruleset.


  Patsnap''s developer surface includes pricing, engineering blog, documentation, API reference, getting-started guide, sandbox, support, and 27 more developer resources.'
plans:
- name: Patsnap Plans Pricing
  plan_count: 8
  slug: patsnap-plans-pricing
- name: Patsnap Price Estimates
  plan_count: 0
  slug: patsnap-price-estimates
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Patsnap API Rules
  rule_count: 58
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 11
  slug: patsnap-rules
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 12.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.68
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 59.8
    developer_ergonomics: 62.2
    discoverability: 68.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 56.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 47
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/patsnap/patsnap-2026-08-07T191600.png
security:
- kind: authentication
  name: Patsnap Authentication
  slug: patsnap-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Patsnap Domain Security
  slug: patsnap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Patsnap Vulnerability Disclosure
  slug: patsnap-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Analyze a company's patent portfolio
  slug: patsnap-company-patent-portfolio
  url: https://artifacts.apis.io/patsnap/skills/patsnap-company-patent-portfolio.md
- name: Search patents and retrieve bibliography and legal status
  slug: patsnap-patent-search-and-details
  url: https://artifacts.apis.io/patsnap/skills/patsnap-patent-search-and-details.md
- name: Run a semantic prior-art / similarity search
  slug: patsnap-semantic-prior-art-search
  url: https://artifacts.apis.io/patsnap/skills/patsnap-semantic-prior-art-search.md
slug: patsnap
tags:
- Company
- Technology
- Patents
- Intellectual Property
- Innovation Intelligence
- Patent Search
- Life Sciences
- R&D
- Analytics
- Artificial Intelligence
website: https://patsnap.com
---

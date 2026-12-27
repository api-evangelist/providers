---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Cdisc Agentic Access
  operation_count: 59
  slug: cdisc-agentic-access
  summary_line: 59 operations · 14 acting
api_count: 1
apis:
- description: CDISC CORE (Checks and Rules Engine) is an open-source rules engine for validating clinical data against CDISC conformance rules. It enables automated validation of SDTM, ADaM, and other study data ar
  name: CDISC CORE (Checks and Rules Engine) API
  slug: cdisc-core-api
- baseURL: https://library.cdisc.org/api
  baseurl_source: declared
  description: Analysis Data Model standards
  name: cdisc ADaM API
  phrasing_intents:
  - id: listAdamVersions
    intent: List ADaM standard versions
    question: Which versions of the ADaM analysis model standard are published?
  - id: getAdamVersion
    intent: Get an ADaM standard version
    question: How do I get the ADaM standard metadata for a specific version?
  phrasing_ops: 2
  slug: cdisc-adam-api
- baseURL: https://library.cdisc.org/api
  baseurl_source: declared
  description: CDISC Biomedical Concepts (COSMOS)
  name: cdisc Biomedical Concepts API
  phrasing_intents:
  - id: listBiomedicalConcepts
    intent: List biomedical concepts
    question: What biomedical concepts are in the CDISC COSMOS catalog?
  - id: getBiomedicalConcept
    intent: Get a biomedical concept
    question: What is the definition of a biomedical concept?
  phrasing_ops: 2
  slug: cdisc-biomedical-concepts-api
- baseURL: https://library.cdisc.org/api
  baseurl_source: declared
  description: Clinical Data Acquisition Standards Harmonization
  name: cdisc CDASH API
  phrasing_intents:
  - id: listCdashVersions
    intent: List published CDASH standard versions
    question: Which versions of the CDASH standard are published?
  phrasing_ops: 1
  slug: cdisc-cdash-api
- baseURL: https://library.cdisc.org/api
  baseurl_source: declared
  description: CDISC standards product catalog
  name: cdisc Products API
  phrasing_intents:
  - id: listProducts
    intent: List all CDISC standards products
    question: What SDTM, ADaM and CDASH standards products are available?
  phrasing_ops: 1
  slug: cdisc-products-api
- baseURL: https://library.cdisc.org/api
  baseurl_source: declared
  description: Study Data Tabulation Model standards
  name: cdisc SDTM API
  phrasing_intents:
  - id: listSdtmVersions
    intent: List SDTM standard versions
    question: Which versions of the SDTM standard are published?
  - id: getSdtmVersion
    intent: Get SDTM standard metadata for a version
    question: What does the SDTM standard look like in version 3-4?
  - id: listSdtmClasses
    intent: List SDTM domain classes for a version
    question: What domain classes does SDTM version 3-3 include?
  - id: listSdtmDatasets
    intent: List SDTM domains for a version
    question: Which SDTM domains (AE, CM, DM, etc.) are in version 3-4?
  - id: getSdtmDataset
    intent: Get an SDTM domain specification
    question: What variables make up the AE domain in SDTM 3-3?
  phrasing_ops: 5
  slug: cdisc-sdtm-api
- baseURL: https://library.cdisc.org/api
  baseurl_source: declared
  description: CDISC controlled terminology
  name: cdisc Terminology API
  phrasing_intents:
  - id: listTerminologyPackages
    intent: List controlled terminology packages
    question: Which CDISC controlled terminology packages are published?
  - id: listCodelists
    intent: List codelists in a terminology package
    question: What codelists are in a specific controlled terminology package?
  phrasing_ops: 2
  slug: cdisc-terminology-api
- baseURL: https://library.cdisc.org/api
  baseurl_source: declared
  description: The About API from Cdisc — 1 operation(s) for about.
  name: Cdisc About API
  phrasing_intents:
  - id: about_about_get
    intent: Get information about the API
    question: What does the Dataset-JSON API document say about itself?
  phrasing_ops: 1
  slug: cdisc-about-api
- baseURL: https://virtserver.swaggerhub.com/CDISC1/cdisc-library/1.5
  baseurl_source: contract
  description: The Analysis Results Standards (ARS) API from Cdisc — 17 operation(s) for analysis results standards (ars).
  name: Cdisc Analysis Results Standards (ARS) API
  phrasing_intents:
  - id: api.products.ars.get_packages
    intent: List ARS packages
    question: Which Analysis Results Standard packages are available?
  - id: api.products.ars.get_package_reportingevents
    intent: List reporting events in an ARS package
    question: What reporting events does a given ARS package contain?
  - id: api.products.ars.get_package_reportingevent
    intent: Get a reporting event
    question: What does a specific reporting event in an ARS package contain?
  - id: api.products.ars.get_package_reportingevent_analysisset
    intent: Get an analysis set for a reporting event
    question: What analysis sets are defined for a reporting event?
  - id: api.products.ars.get_package_reportingevent_datasubset
    intent: Get a data subset for a reporting event
    question: What data subsets are defined for a reporting event?
  - id: api.products.ars.get_package_reportingevent_analysisgrouping
    intent: Get an analysis grouping for a reporting event
    question: What analysis groupings are defined for a reporting event?
  - id: api.products.ars.get_package_reportingevent_analysisgrouping_analysisgrou
    intent: Get an analysis group in a grouping
    question: What does a single analysis group in a grouping contain?
  - id: api.products.ars.get_package_reportingevent_method
    intent: Get an analysis method for a reporting event
    question: What method is used for a reporting event?
  phrasing_ops: 17
  slug: cdisc-analysis-results-standards-ars-api
- baseURL: https://library.cdisc.org/api
  baseurl_source: declared
  description: Routes that form the production specification.
  name: Cdisc Production API
  phrasing_intents:
  - id: create_study_v3_studyDefinitions_post
    intent: Create a study definition
    question: How do I create a new study with its full definition in one call?
  - id: update_study_v3_studyDefinitions__studyId__put
    intent: Update a study definition
    question: How do I replace a study's full definition?
  - id: read_full_study_v3_studyDefinitions__studyId__get
    intent: Get a study definition
    question: How do I fetch a study with all its child elements?
  - id: read_study_history_v3_studyDefinitions__studyId__history_get
    intent: Get a study's change history
    question: What changes have been made to a study over time?
  - id: search_study_design_v3_studyDesigns_get
    intent: List a study's designs
    question: What study designs exist for a given study?
  phrasing_ops: 5
  slug: cdisc-production-api
- baseURL: https://library.cdisc.org/api
  baseurl_source: declared
  description: The Studies API from Cdisc — 11 operation(s) for studies.
  name: Cdisc Studies API
  phrasing_intents:
  - id: studies_studies_get
    intent: List studies
    question: Which CDISC studies do I have in Dataset-JSON?
  - id: add_study_studies_post
    intent: Create a study
    question: How do I add a new study to Dataset-JSON?
  - id: study_studies__studyOID__get
    intent: Get a study
    question: What are the details of one study?
  - id: update_study_studies__studyOID__put
    intent: Update a study
    question: How do I rename an existing study?
  - id: delete_study_studies__studyOID__delete
    intent: Delete a study
    question: How do I delete a study?
  - id: add_snapshot_studies__studyOID__snapshots_post
    intent: Take a study snapshot
    question: How do I capture a study's state as a snapshot?
  - id: snapshots_studies__studyOID__snapshots_get
    intent: List a study's snapshots
    question: What snapshots exist for a study?
  - id: snapshot_studies__studyOID__snapshots__snapshotID__get
    intent: Get a study snapshot
    question: What does one snapshot of a study contain?
  phrasing_ops: 23
  slug: cdisc-studies-api
artifact_total: 30
collections:
- collection_type: open
  name: CDISC Library ADaM API
  slug: open-cdisc-adam-api
- collection_type: open
  name: CDISC Library ADaM Biomedical Concepts API
  slug: open-cdisc-biomedical-concepts-api
- collection_type: open
  name: CDISC Library ADaM CDASH API
  slug: open-cdisc-cdash-api
- collection_type: open
  name: CDISC Library API
  slug: open-cdisc-library
- collection_type: open
  name: CDISC Library ADaM Products API
  slug: open-cdisc-products-api
- collection_type: open
  name: CDISC Library ADaM SDTM API
  slug: open-cdisc-sdtm-api
- collection_type: open
  name: CDISC Library ADaM Terminology API
  slug: open-cdisc-terminology-api
common:
- group: other
  href: https://artifacts.apis.io/cdisc/capabilities/cdisc-capability-edges.yml
  title: Cdisc Business Capability Map
  type: CapabilityMap
  url: capabilities/cdisc-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/cdisc/overview
- group: other
  href: https://artifacts.apis.io/cdisc/overlays/cdisc-ars-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cdisc-ars-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cdisc/overlays/cdisc-dataset-json-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cdisc-dataset-json-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cdisc/overlays/cdisc-usdm-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cdisc-usdm-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cdisc/agentic-access/cdisc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cdisc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cdisc/security/cdisc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cdisc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cdisc/authentication/cdisc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cdisc-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cdisc-org
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cdisc
- group: company
  title: ''
  type: Website
  url: https://www.cdisc.org/
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/cdisc/refs/heads/main/json-schema/cdisc-dataset-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/cdisc/refs/heads/main/json-ld/cdisc-context.jsonld
- group: start
  title: ''
  type: Portal
  url: https://www.cdisc.org/cdisc-library
- group: start
  title: ''
  type: GettingStarted
  url: https://www.cdisc.org/cdisc-library/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://www.cdisc.org/cdisc-library/api-documentation
- group: auth
  title: ''
  type: Authentication
  url: https://api.developer.library.cdisc.org/
- group: operate
  title: ''
  type: Support
  url: https://jira.cdisc.org/servicedesk/customer/portal/2
- group: operate
  title: ''
  type: ChangeLog
  url: https://wiki.cdisc.org/display/LIBSUPRT/Release+Notes
- group: start
  title: ''
  type: Signup
  url: https://www.cdisc.org/cdisc-library/api-account-request
- group: build
  title: ''
  type: Integrations
  url: https://www.cdisc.org/partners
- group: company
  title: ''
  type: Blog
  url: https://www.cdisc.org/news/whats-new
- group: build
  href: https://artifacts.apis.io/cdisc/packages/cdisc-packages.yml
  title: ''
  type: Packages
  url: packages/cdisc-packages.yml
- group: build
  href: https://artifacts.apis.io/cdisc/packages/cdisc-packages.yml
  title: ''
  type: SDKs
  url: packages/cdisc-packages.yml
- group: build
  href: https://artifacts.apis.io/cdisc/cli/cdisc-cli.yml
  title: ''
  type: CLI
  url: cli/cdisc-cli.yml
- group: design
  href: https://artifacts.apis.io/cdisc/conventions/cdisc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cdisc-conventions.yml
- group: design
  href: https://artifacts.apis.io/cdisc/errors/cdisc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cdisc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cdisc/lifecycle/cdisc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cdisc-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://cdisc.statuspage.io
- group: operate
  href: https://artifacts.apis.io/cdisc/changelog/cdisc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cdisc-changelog.yml
- group: design
  href: https://artifacts.apis.io/cdisc/conformance/cdisc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cdisc-conformance.yml
- group: design
  href: https://artifacts.apis.io/cdisc/data-model/cdisc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cdisc-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cdisc/llms/cdisc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cdisc-llms.txt
- group: agent
  href: https://artifacts.apis.io/cdisc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/cdisc/plans/cdisc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cdisc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cdisc/rate-limits/cdisc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cdisc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cdisc/finops/cdisc-finops.yml
  title: ''
  type: FinOps
  url: finops/cdisc-finops.yml
- group: design
  href: https://artifacts.apis.io/cdisc/rules/cdisc-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/cdisc-jsonschema-spectral-rules.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://www.cdisc.org/cdisc-roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cdisc.org/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cdisc.org/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/cdisc/terms/cdisc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cdisc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cdisc/privacy/cdisc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cdisc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cdisc/eligibility/cdisc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cdisc-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cdisc/data-license/cdisc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cdisc-data-license.yml
created: '2026-04-07'
description: CDISC Library uses linked data and a REST API to deliver CDISC standards metadata to software applications that automate standards-based processes. CDISC Library provides access to new relationships between standards as well as a substantially increased number of versioned CDISC standards and controlled terminology packages.
finops:
- has_sources: true
  method: derived
  name: Cdisc Finops
  primary_unit: ''
  service_category: ''
  slug: cdisc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cdisc.png
json_schemas:
- name: CDISC Dataset (Domain)
  property_count: 9
  slug: cdisc-dataset
jsonld:
- class_count: 6
  name: Cdisc Context
  property_count: 16
  slug: cdisc-context
layout: provider
modified: '2026-09-17'
name: Cdisc
nav: Providers
network: true
overview: 'Cdisc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including ADaM API, Biomedical Concepts API, CDASH API, and 8 more. Tagged areas include Clinical Trials, Standards, Life Sciences, Pharma, and Healthcare.


  The Cdisc catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cdisc''s developer surface includes authentication, developer portal, getting-started guide, documentation, support, changelog, signup flow, and 38 more developer resources.'
plans:
- name: Cdisc Plans Pricing
  plan_count: 0
  slug: cdisc-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Cdisc Rate Limits
  slug: cdisc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Cdisc — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cdisc-jsonschema-spectral-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.79
  coverage:
    artifact_dirs: 40
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 14.4
    contract_quality: 65.9
    developer_ergonomics: 70.3
    discoverability: 66.1
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 70.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cdisc/cdisc-2026-06-20T174105.png
security:
- kind: authentication
  name: Cdisc Authentication
  slug: cdisc-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cdisc Domain Security
  slug: cdisc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: cdisc-read-analysis-results
  slug: cdisc-read-analysis-results
  url: https://artifacts.apis.io/cdisc/skills/cdisc-read-analysis-results.md
- name: cdisc-resolve-variable-terminology
  slug: cdisc-resolve-variable-terminology
  url: https://artifacts.apis.io/cdisc/skills/cdisc-resolve-variable-terminology.md
- name: cdisc-validate-with-core
  slug: cdisc-validate-with-core
  url: https://artifacts.apis.io/cdisc/skills/cdisc-validate-with-core.md
slug: cdisc
tags:
- Clinical Trials
- Standards
- Life Sciences
- Pharma
- Healthcare
- Metadata
- Controlled Terminology
- Data Exchange
- Non-Profit
- Clinical Research
website: https://www.cdisc.org/
---

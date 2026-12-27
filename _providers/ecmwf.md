---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: ECMWF Agentic Access
  operation_count: 54
  slug: ecmwf-agentic-access
  summary_line: 54 operations · 16 acting
api_count: 6
apis:
- baseURL: https://cds.climate.copernicus.eu/api/retrieve/v1
  baseurl_source: declared
  conformant_ops: 4
  description: OGC API - Processes compliant REST API that enables the submission of processing tasks (data retrieval) to the ECMWF Data Stores system (Climate, Atmosphere and Early Warning Data Stores), with job mo
  name: ECMWF Data Stores Processing API
  phrasing_intents:
  - id: GetLandingPage__get
    intent: Open the data stores processing landing page
    question: What does the data stores processing API's landing page say?
  - id: GetConformance_conformance_get
    intent: Read the API conformance declaration
    question: Which conformance classes does the data stores processing API support?
  - id: GetProcesses_processes_get
    intent: List the available data retrieval processes
    question: Which datasets can I retrieve data from through the data stores processing API?
  - id: GetProcess_processes__process_id__get
    intent: Describe a data retrieval process
    question: What does a specific data stores process do and what inputs does it expect?
  - id: PostProcessExecute_processes__process_id__execute_post
    intent: Submit a data retrieval job
    question: How do I submit a job to retrieve data from a dataset?
  - id: PostProcessExecution_processes__process_id__execution_post
    intent: Request a data retrieval execution
    question: Can I request a data retrieval execution through the execution endpoint?
  - id: GetJobs_jobs_get
    intent: List submitted data retrieval jobs
    question: Which data retrieval jobs have I submitted?
  - id: GetJob_jobs__job_id__get
    intent: Check the status of a data retrieval job
    question: Has my data retrieval job finished yet?
  phrasing_ops: 15
  slug: ecmwf-data-stores-processing-api
- baseURL: https://cds.climate.copernicus.eu/api/catalogue/v1
  baseurl_source: declared
  conformant_ops: 11
  description: STAC compliant API to access the ECMWF Data Stores catalogues - dataset collections, search, licences and keyword vocabularies, and dataset messages and changelogs.
  name: ECMWF Data Stores STAC Catalogue API
  phrasing_intents:
  - id: Landing_Page__get
    intent: Open the data stores catalogue landing page
    question: What does the data stores catalogue's landing page say?
  - id: Conformance_Classes_conformance_get
    intent: List the catalogue conformance classes
    question: Which STAC conformance classes does the catalogue support?
  - id: Get_Collections_collections_get
    intent: List data stores collections
    question: Which collections are available in the data stores catalogue?
  - id: Get_Collection_collections__collection_id__get
    intent: Get a data stores collection
    question: What are the details of one data collection?
  - id: Datasets_Search_datasets_get
    intent: Search data sets by keyword
    question: How do I find datasets by keyword?
  - id: Datasets_Search_datasets_post
    intent: Search data sets with a POST body
    question: Can I send a POST body to search datasets?
  - id: Ping__mgmt_ping_get
    intent: Ping the catalogue service
    question: Is the catalogue service up?
  - id: Health__mgmt_health_get
    intent: Check catalogue service health
    question: Is the catalogue service healthy?
  phrasing_ops: 21
  slug: ecmwf-data-stores-stac-catalogue-api
- baseURL: https://cds.climate.copernicus.eu/api/profiles/v1
  baseurl_source: declared
  conformant_ops: 4
  description: REST API to handle user authentication and users' data for the ECMWF Data Stores (OIDC and personal access token verification, licence acceptance, starred datasets and profile vocabularies).
  name: ECMWF Data Stores Profile API
  phrasing_intents:
  - id: handle_metrics_metrics_get
    intent: Expose Prometheus metrics
    question: How do I get the Prometheus metrics for the Data Stores service?
  - id: get_licences_account_licences_get
    intent: List my licences
    question: Which licences have I accepted?
  - id: accept_licences_account_licences_patch
    intent: Accept my licences
    question: How do I accept the licences I was presented with?
  - id: accept_licence_account_licences__licence_uid__put
    intent: Accept one licence revision
    question: How do I accept a single licence when several revisions exist?
  - id: Verify_Personal_API_Token_account_verification_pat_post
    intent: Verify my personal API token
    question: How do I check that my personal API token is valid?
  - id: Verify_OIDC_Token_account_verification_oidc_post
    intent: Verify my OIDC token
    question: How do I validate the JWT token from my identity provider?
  - id: Get_personal_API_Token_account_pat_get
    intent: Get my personal API token
    question: What is my current personal API token?
  - id: Generate_a_new_personal_API_Token_account_pat_put
    intent: Generate a new personal API token
    question: How do I generate a fresh personal API token?
  phrasing_ops: 18
  slug: ecmwf-data-stores-profile-api
- description: Programmatic access to ECMWF data archives (MARS and public datasets) through the ECMWF Web API at api.ecmwf.int, used by the ecmwf-api-client Python library with a personal API key. No machine-readab
  name: ECMWF Web API
  slug: ecmwf-web-api
artifact_total: 36
common:
- group: other
  href: https://artifacts.apis.io/ecmwf/capabilities/ecmwf-capability-edges.yml
  title: ECMWF Business Capability Map
  type: CapabilityMap
  url: capabilities/ecmwf-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ecmwf/agentic-access/ecmwf-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ecmwf-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ecmwf/rules/ecmwf-rules.yml
  title: ''
  type: Spectral
  url: rules/ecmwf-rules.yml
- group: design
  href: https://artifacts.apis.io/ecmwf/json-ld/ecmwf-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ecmwf-context.jsonld
- group: design
  href: https://artifacts.apis.io/ecmwf/vocabulary/ecmwf-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ecmwf-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ecmwf/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ecmwf/data-model/ecmwf-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ecmwf-data-model.yml
- group: design
  href: https://artifacts.apis.io/ecmwf/conventions/ecmwf-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ecmwf-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ecmwf/authentication/ecmwf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ecmwf-authentication.yml
- group: design
  href: https://artifacts.apis.io/ecmwf/lifecycle/ecmwf-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ecmwf-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ecmwf/errors/ecmwf-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ecmwf-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ecmwf/conformance/ecmwf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ecmwf-conformance.yml
- group: other
  href: https://artifacts.apis.io/ecmwf/overlays/ecmwf-catalogue-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ecmwf-catalogue-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ecmwf/well-known/ecmwf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecmwf-well-known.yml
- group: other
  href: https://artifacts.apis.io/ecmwf/hosts/ecmwf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecmwf-hosts.yml
- group: build
  href: https://artifacts.apis.io/ecmwf/integrations/ecmwf-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ecmwf-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/ecmwf/packages/ecmwf-packages.yml
  title: ''
  type: SDKs
  url: packages/ecmwf-packages.yml
- group: build
  href: https://artifacts.apis.io/ecmwf/packages/ecmwf-packages.yml
  title: ''
  type: Packages
  url: packages/ecmwf-packages.yml
- group: auth
  href: https://artifacts.apis.io/ecmwf/security/ecmwf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecmwf-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ecmwf.int/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ecmwf.int/en/forecasts/documentation-and-support
- group: docs
  title: ''
  type: APIReference
  url: https://www.ecmwf.int/en/computing/software/ecmwf-web-api
- group: docs
  title: ECMWF Web API (Confluence)
  type: Documentation
  url: https://confluence.ecmwf.int/display/WEBAPI
- group: other
  title: ''
  type: OpenData
  url: https://data.ecmwf.int/
- group: operate
  title: ''
  type: Support
  url: https://www.ecmwf.int/en/support
- group: company
  title: ''
  type: Blog
  url: https://www.ecmwf.int/en/about/media-centre/science-blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.ecmwf.int/en/about/media-centre/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ecmwf
- group: commercial
  title: Licences available
  type: Pricing
  url: https://www.ecmwf.int/en/forecasts/accessing-forecasts/licences-available
- group: start
  title: ''
  type: SignUp
  url: https://www.ecmwf.int/user/register
- group: start
  title: ''
  type: Login
  url: https://www.ecmwf.int/user/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ecmwf.int/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ecmwf.int/en/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ecmwf.int/en/privacy
- group: commercial
  href: https://artifacts.apis.io/ecmwf/terms/ecmwf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ecmwf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ecmwf/privacy/ecmwf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ecmwf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ecmwf/eligibility/ecmwf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ecmwf-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ecmwf/data-license/ecmwf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ecmwf-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ecmwf/ecmwf-weather-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ecmwf/codex
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ecmwf/ecmwf-multi-agents
created: '2026-10-18'
description: ECMWF, the European Centre for Medium-Range Weather Forecasts, is an intergovernmental organisation that is both a research institute and a 24/7 operational service, producing global numerical weather predictions and other data for its Member and Co-operating States and the broader community. It operates one of the largest supercomputer facilities and meteorological data archives in the world, and offers programmatic data access through the ECMWF Web API and its Free & Open Data portal.
finops:
- has_sources: true
  method: derived
  name: ECMWF Finops
  primary_unit: ''
  service_category: ''
  slug: ecmwf-finops
  template: true
image: https://www.ecmwf.int/themes/ecmwf/logo.svg
json_schemas:
- name: Collection
  property_count: 13
  slug: ecmwf-collection
- name: Collections
  property_count: 4
  slug: ecmwf-collections
- name: Content
  property_count: 8
  slug: ecmwf-content
- name: DeleteJob
  property_count: 12
  slug: ecmwf-delete-job
- name: FormData
  property_count: 8
  slug: ecmwf-form-data
- name: GetJob
  property_count: 12
  slug: ecmwf-get-job
- name: GetProcess
  property_count: 12
  slug: ecmwf-get-process
- name: LandingPage
  property_count: 8
  slug: ecmwf-landing-page
- name: Licence
  property_count: 9
  slug: ecmwf-licence
- name: MinimalUserInfo
  property_count: 4
  slug: ecmwf-minimal-user-info
- name: PostProcessExecute
  property_count: 12
  slug: ecmwf-post-process-execute
- name: PostProcessExecution
  property_count: 12
  slug: ecmwf-post-process-execution
- name: RequestCost
  property_count: 6
  slug: ecmwf-request-cost
- name: ThematicActivities
  property_count: 1
  slug: ecmwf-thematic-activities
- name: UserCreationData
  property_count: 7
  slug: ecmwf-user-creation-data
- name: UserData
  property_count: 6
  slug: ecmwf-user-data
- name: UserInfo
  property_count: 16
  slug: ecmwf-user-info
- name: UserPAT
  property_count: 3
  slug: ecmwf-user-pat
jsonld:
- class_count: 102
  name: Ecmwf Context
  property_count: 176
  slug: ecmwf-context
layout: provider
modified: '2026-10-18'
name: ECMWF
nav: Providers
network: true
overview: 'ECMWF publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Data Stores Processing API, Data Stores STAC Catalogue API, Data Stores Profile API, and 1 more. Tagged areas include Company, Weather, Meteorology, Forecasting, and Climate.


  The ECMWF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ECMWF''s developer surface includes authentication, documentation, API reference, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: ECMWF Plans Pricing
  plan_count: 0
  slug: ecmwf-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: ECMWF Rate Limits
  slug: ecmwf-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: ECMWF API Rules
  rule_count: 12
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 5
  slug: ecmwf-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 13.3
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.83
  coverage:
    artifact_dirs: 43
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 72.0
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ecmwf/ecmwf-2026-11-03T131300.png
security:
- kind: authentication
  name: ECMWF Authentication
  slug: ecmwf-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ECMWF Domain Security
  slug: ecmwf-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 6
skills:
- name: ecmwf-accept-dataset-licences
  slug: ecmwf-accept-dataset-licences
  url: https://artifacts.apis.io/ecmwf/skills/ecmwf-accept-dataset-licences.md
- name: ecmwf-discover-datasets
  slug: ecmwf-discover-datasets
  url: https://artifacts.apis.io/ecmwf/skills/ecmwf-discover-datasets.md
- name: ecmwf-execute-process-and-retrieve-results
  slug: ecmwf-execute-process-and-retrieve-results
  url: https://artifacts.apis.io/ecmwf/skills/ecmwf-execute-process-and-retrieve-results.md
- name: ecmwf-manage-account-and-token
  slug: ecmwf-manage-account-and-token
  url: https://artifacts.apis.io/ecmwf/skills/ecmwf-manage-account-and-token.md
- name: ecmwf-manage-jobs
  slug: ecmwf-manage-jobs
  url: https://artifacts.apis.io/ecmwf/skills/ecmwf-manage-jobs.md
- name: ecmwf-retrieve-dataset
  slug: ecmwf-retrieve-dataset
  url: https://artifacts.apis.io/ecmwf/skills/ecmwf-retrieve-dataset.md
slug: ecmwf
tags:
- Company
- Weather
- Meteorology
- Forecasting
- Climate
- Open Data
- Research
- Intergovernmental
website: https://www.ecmwf.int/
---

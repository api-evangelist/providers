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
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: UK Power Networks Agentic Access
  operation_count: 32
  slug: uk-power-networks-agentic-access
  summary_line: 32 operations
api_count: 2
apis:
- baseURL: https://ukpowernetworks.opendatasoft.com/api/explore/v2.1
  baseurl_source: declared
  conformant_ops: 0
  description: API to enumerate datasets
  name: UK Power Networks Catalog API
  phrasing_intents:
  - id: getDatasets
    intent: List datasets in the UK Power Networks catalog
    question: Which datasets are available in the UK Power Networks open data catalog?
  - id: listExportFormats
    intent: List export formats available for catalog data
    question: Which file formats can I export OpenDataSoft catalog data as?
  - id: exportDatasets
    intent: Export the catalog in a given format
    question: How do I export the whole catalog as CSV or JSON?
  - id: exportCatalogCSV
    intent: Export the catalog as CSV
    question: How do I download the catalog as a CSV file?
  - id: exportCatalogDCAT
    intent: Export the catalog as DCAT RDF/XML
    question: How do I export the catalog as DCAT RDF/XML?
  - id: getDatasetsFacets
    intent: List facet values for catalog datasets
    question: What values can I refine or exclude when browsing catalog datasets?
  - id: getDataset
    intent: Get information about one catalog dataset
    question: What endpoints does a specific dataset expose?
  phrasing_ops: 7
  slug: uk-power-networks-catalog-api
- baseURL: https://ukpowernetworks.opendatasoft.com/api/explore/v2.1
  baseurl_source: declared
  conformant_ops: 1
  description: API to work on records
  name: UK Power Networks Dataset API
  phrasing_intents:
  - id: getRecords
    intent: Query a dataset's records
    question: How do I pull records from a dataset that match a filter?
  - id: listDatasetExportFormats
    intent: List export formats for a dataset
    question: Which file formats can I export a dataset to?
  - id: exportRecords
    intent: Export a dataset in a given format
    question: How do I download a dataset as CSV, JSON or Excel?
  - id: exportRecordsCSV
    intent: Export a dataset as CSV
    question: How do I export a dataset as a CSV file?
  - id: exportRecordsParquet
    intent: Export a dataset as Parquet
    question: How do I export a dataset as a Parquet file?
  - id: exportRecordsGPX
    intent: Export a dataset as GPX
    question: How do I export a dataset as GPX for GPS devices?
  - id: getRecordsFacets
    intent: List facet values for a dataset
    question: What values exist for a field in a dataset, for filtering?
  - id: getDatasetAttachments
    intent: List a dataset's attachments
    question: What attachments are available for a dataset?
  phrasing_ops: 9
  slug: uk-power-networks-dataset-api
artifact_total: 19
collections:
- collection_type: open
  name: Explore API
  slug: open-uk-power-networks-explore-api-v2-0
- collection_type: open
  name: Explore API
  slug: open-uk-power-networks-explore-api-v2-1
common:
- group: other
  href: https://artifacts.apis.io/uk-power-networks/capabilities/uk-power-networks-capability-edges.yml
  title: UK Power Networks Business Capability Map
  type: CapabilityMap
  url: capabilities/uk-power-networks-capability-edges.yml
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/UKPN-DSO/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/UKPN-DSO/ukpyn/blob/main/CONTRIBUTING.md
- group: other
  href: https://artifacts.apis.io/uk-power-networks/overlays/uk-power-networks-explore-api-v2-1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/uk-power-networks-explore-api-v2-1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/uk-power-networks/overlays/uk-power-networks-explore-api-v2-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/uk-power-networks-explore-api-v2-0-overlay.yaml
- group: commercial
  title: CC-BY-4.0
  type: License
  url: https://github.com/UKPN-DSO/ukpyn/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/uk-power-networks/agentic-access/uk-power-networks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uk-power-networks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uk-power-networks/security/uk-power-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uk-power-networks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uk-power-networks/authentication/uk-power-networks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uk-power-networks-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.ukpowernetworks.co.uk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UKPN-DSO
- group: start
  title: ''
  type: Portal
  url: https://ukpowernetworks.opendatasoft.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ukpowernetworks.co.uk/our-company/open-data-portal
- group: start
  title: ''
  type: Console
  url: https://ukpowernetworks.opendatasoft.com/api-console/explore/v2.1/
- group: start
  title: ''
  type: Signup
  url: https://ukpowernetworks.opendatasoft.com/signup/
- group: start
  title: ''
  type: Login
  url: https://ukpowernetworks.opendatasoft.com/login/
- group: other
  title: ''
  type: Glossary
  url: https://ukpowernetworks.opendatasoft.com/pages/glossary/
- group: auth
  title: ''
  type: Compliance
  url: https://ukpowernetworks.opendatasoft.com/pages/data-best-practice/
- group: other
  title: ''
  type: Regulation
  url: https://www.ofgem.gov.uk/decision/decision-updates-data-best-practice-guidance-and-digitalisation-strategy-and-action-plan-guidance
- group: other
  title: ''
  type: Data
  url: https://ukpowernetworks.opendatasoft.com/explore/
- group: other
  title: ''
  type: DSO
  url: https://dso.ukpowernetworks.co.uk/
- group: build
  title: ''
  type: SDK
  url: https://pypi.org/project/ukpyn/
- group: other
  title: ''
  type: Showcase
  url: https://ukpowernetworks.opendatasoft.com/pages/reuses/
- group: build
  href: https://artifacts.apis.io/uk-power-networks/packages/uk-power-networks-packages.yml
  title: ''
  type: Packages
  url: packages/uk-power-networks-packages.yml
- group: build
  href: https://artifacts.apis.io/uk-power-networks/packages/uk-power-networks-packages.yml
  title: ''
  type: SDKs
  url: packages/uk-power-networks-packages.yml
- group: agent
  href: https://artifacts.apis.io/uk-power-networks/well-known/uk-power-networks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uk-power-networks-well-known.yml
- group: auth
  href: https://artifacts.apis.io/uk-power-networks/well-known/uk-power-networks-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uk-power-networks-security.txt
- group: agent
  href: https://artifacts.apis.io/uk-power-networks/mcp/uk-power-networks-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/uk-power-networks-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uk-power-networks/llms/uk-power-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uk-power-networks-llms.txt
- group: design
  href: https://artifacts.apis.io/uk-power-networks/conformance/uk-power-networks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uk-power-networks-conformance.yml
- group: design
  href: https://artifacts.apis.io/uk-power-networks/errors/uk-power-networks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uk-power-networks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uk-power-networks/lifecycle/uk-power-networks-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uk-power-networks-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/uk-power-networks/lifecycle/uk-power-networks-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/uk-power-networks-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/uk-power-networks/conventions/uk-power-networks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uk-power-networks-conventions.yml
- group: design
  href: https://artifacts.apis.io/uk-power-networks/conventions/uk-power-networks-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/uk-power-networks-conventions.yml
- group: operate
  href: https://artifacts.apis.io/uk-power-networks/changelog/uk-power-networks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uk-power-networks-changelog.yml
- group: build
  href: https://artifacts.apis.io/uk-power-networks/cli/uk-power-networks-cli.yml
  title: ''
  type: CLI
  url: cli/uk-power-networks-cli.yml
- group: design
  href: https://artifacts.apis.io/uk-power-networks/data-model/uk-power-networks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uk-power-networks-data-model.yml
- group: operate
  href: https://artifacts.apis.io/uk-power-networks/rate-limits/uk-power-networks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uk-power-networks-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/uk-power-networks/vocabulary/uk-power-networks-business-glossary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uk-power-networks-business-glossary.yml
- group: build
  href: https://artifacts.apis.io/uk-power-networks/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: auth
  href: https://artifacts.apis.io/uk-power-networks/security/uk-power-networks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uk-power-networks-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/UKPN-DSO/ukpyn/blob/main/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/uk-power-networks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ukpowernetworks.opendatasoft.com/
- group: docs
  title: ''
  type: APIReference
  url: https://ukpowernetworks.opendatasoft.com/api-console/explore/v2.1/
- group: start
  title: ''
  type: GettingStarted
  url: https://ukpn-dso.github.io/ukpyn/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://github.com/UKPN-DSO/ukpyn/issues
- group: start
  title: ''
  type: SignUp
  url: https://ukpowernetworks.opendatasoft.com/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.huwise.com/en/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.huwise.com/en/privacy-policy.html
- group: start
  title: ''
  type: Sandbox
  url: https://ukpowernetworks.opendatasoft.com/api-console/explore/v2.1/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/UKPN-DSO/ukpyn
- group: learn
  title: ''
  type: Tutorials
  url: https://ukpn-dso.github.io/ukpyn/tutorials/
- group: commercial
  href: https://artifacts.apis.io/uk-power-networks/terms/uk-power-networks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/uk-power-networks-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/uk-power-networks/data-license/uk-power-networks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/uk-power-networks-data-license.yml
created: '2026-07-27'
description: 'UK Power Networks is the distribution network operator for London, the South East and the East of England, running three electricity distribution licence areas — London Power Networks (LPN), South Eastern Power Networks (SPN) and Eastern Power Networks (EPN) — and the Distribution System Operator function that sits on top of them. It is a poles-and-wires business: it owns the substations, cables and overhead lines, holds the network capacity and connection queue, and handles more than 70,000 connection enquiries a year, but it does not sell electricity and has no retail customer relationship to expose. Its API posture is the exact inverse of the usual utility story. Britain never legislated a consumer energy data right — there is no CDR equivalent, no Green Button obligation, and the one thing the UK did mandate was infrastructure (the Smart DCC carrying smart-meter traffic under the Smart Energy Code), which produces no public API. What did produce an API was Ofgem''s Data
  Best Practice and digitalisation obligation on network licensees, and UK Power Networks has actually implemented it: a live Opendatasoft-hosted Open Data Portal serving 136 datasets over a documented, versioned REST API with a real OpenAPI 3.0.3 contract published at its own domain, a DCAT-AP catalogue export, and an official open-source Python client (ukpyn) on PyPI. So the split is unusually sharp and unusually positive on one side: market and network data is genuinely open and genuinely queryable — live faults, carbon intensity, embedded capacity register, substation and feeder-level smart meter aggregates, LTDS tables, flexibility dispatches, curtailment events — while consumer data is not merely closed but absent, because as a DNO it holds no billable customer account to hand over. The gate is free and self-serve rather than open: the catalogue and 36 of 136 datasets answer anonymously, but the other 99 return HTTP 403 until you register a free account and mint an API key.'
examples:
- key_count: 10
  name: UK Power Networks Getdataset Live Faults Response
  slug: uk-power-networks-getDataset-live-faults-response
- key_count: 2
  name: UK Power Networks Getdatasets Response
  slug: uk-power-networks-getDatasets-response
- key_count: 2
  name: UK Power Networks Getdatasetsfacets Response
  slug: uk-power-networks-getDatasetsFacets-response
- key_count: 2
  name: UK Power Networks Getrecords Carbon Intensity Response
  slug: uk-power-networks-getRecords-carbon-intensity-response
- key_count: 2
  name: UK Power Networks Getrecords Live Faults Response
  slug: uk-power-networks-getRecords-live-faults-response
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-27'
name: UK Power Networks
nav: Providers
network: true
overview: 'UK Power Networks publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Catalog API and Dataset API. Tagged areas include Energy, United Kingdom, Utilities, Electricity, and Grid.


  The UK Power Networks catalog on APIs.io includes 1 Spectral governance ruleset.


  UK Power Networks'' developer surface includes authentication, developer portal, documentation, developer console, signup flow, SDKs, changelog, and 49 more developer resources.'
random_paper: 4
rate_limits:
- limit_count: 1
  name: UK Power Networks Rate Limits
  slug: uk-power-networks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: UK Power Networks API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 2
  slug: uk-power-networks-rules
score:
  band: strong
  composite: 65.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.66
      facet: regulatory
      mean: 13.2
      score: 30.9
      weight: 0.15
    base: 62.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.05
  coverage:
    artifact_dirs: 33
    catalog_earned: 54.5
    catalog_earned_first_party: 13.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 47.0
    contract_quality: 66.7
    developer_ergonomics: 87.8
    discoverability: 73.2
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 65.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/uk-power-networks/uk-power-networks-2026-08-17T082541.png
security:
- kind: authentication
  name: UK Power Networks Authentication
  slug: uk-power-networks-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: UK Power Networks Domain Security
  slug: uk-power-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: UK Power Networks Vulnerability Disclosure
  slug: uk-power-networks-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: Discover UK Power Networks datasets and resolve their field schema
  slug: uk-power-networks-discover-datasets
  url: https://artifacts.apis.io/uk-power-networks/skills/uk-power-networks-discover-datasets.md
- name: Bulk-export a UK Power Networks dataset
  slug: uk-power-networks-export-dataset
  url: https://artifacts.apis.io/uk-power-networks/skills/uk-power-networks-export-dataset.md
- name: Harvest the UK Power Networks catalogue as DCAT-AP
  slug: uk-power-networks-harvest-catalogue
  url: https://artifacts.apis.io/uk-power-networks/skills/uk-power-networks-harvest-catalogue.md
- name: Query and aggregate UK Power Networks dataset records
  slug: uk-power-networks-query-records
  url: https://artifacts.apis.io/uk-power-networks/skills/uk-power-networks-query-records.md
slug: uk-power-networks
tags:
- Energy
- United Kingdom
- Utilities
- Electricity
- Grid
- Distribution Network
- Open Data
- Smart Metering
- DER
- EV Charging
- Carbon
- Energy Markets
website: https://www.ukpowernetworks.co.uk/
---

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
    cli: na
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
    openapi_examples: verified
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
  score: 30.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: FERC Agentic Access
  operation_count: 18
  slug: ferc-agentic-access
  summary_line: 18 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.data.ferc.gov/v1
  baseurl_source: declared
  description: The Data API from FERC — 1 operation(s) for data.
  name: FERC Data API
  phrasing_intents:
  - id: data-id
    intent: Fetch the rows of a dataset
    question: How do I pull the actual data rows for a dataset I found?
  phrasing_ops: 1
  slug: ferc-data-api
- baseURL: https://api.data.ferc.gov/v1
  baseurl_source: declared
  description: The Data-Assets API from FERC — 1 operation(s) for data-assets.
  name: FERC Data Assets API
  phrasing_intents:
  - id: data-asset-id
    intent: List data assets and their datasets
    question: Which datasets are available for me to explore?
  phrasing_ops: 1
  slug: ferc-data-assets-api
- baseURL: https://api.data.ferc.gov/v1
  baseurl_source: declared
  description: The Details API from FERC — 1 operation(s) for details.
  name: FERC Details API
  phrasing_intents:
  - id: detail-id
    intent: Get a dataset's metadata and row count
    question: What is the description, industry and last update of a dataset?
  phrasing_ops: 1
  slug: ferc-details-api
- baseURL: https://api.data.ferc.gov/v1
  baseurl_source: declared
  description: The Dictionary API from FERC — 1 operation(s) for dictionary.
  name: FERC Dictionary API
  phrasing_intents:
  - id: dictionary-id
    intent: Get a dataset's column definitions
    question: What does each column in a dataset mean?
  phrasing_ops: 1
  slug: ferc-dictionary-api
- baseURL: https://api.data.ferc.gov/v1
  baseurl_source: declared
  description: Credentialed machine-to-machine submission of XBRL filings.
  name: FERC Filing API
  phrasing_intents:
  - id: getFilerToken
    intent: Get a bearer token for eForms filings
    question: How do I exchange my eRegistration credentials for a bearer token to file?
  - id: postExternalFiling
    intent: Submit a zipped XBRL filing
    question: How do I submit an XBRL filing for a company's form?
  - id: getFilerClaims
    intent: List my eForms claims
    question: Which companies am I authorized to file for?
  - id: listFilerSubmissionHistory
    intent: List my eForms submission history
    question: What filings have I submitted in eForms?
  phrasing_ops: 4
  slug: ferc-filing-api
- baseURL: https://api.data.ferc.gov/v1
  baseurl_source: declared
  description: Anonymous read access to the public FERC eForms submission record.
  name: FERC Public Filings API
  phrasing_intents:
  - id: listPublicSubmissionHistory
    intent: List the public eForms filing history
    question: What has been filed in the public eForms record?
  - id: getSubmissionDetail
    intent: Get a public filing's detail and attachments
    question: What does a single public filing contain?
  phrasing_ops: 2
  slug: ferc-public-filings-api
- baseURL: https://api.data.ferc.gov/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Form lists and submission constraints.
  name: FERC Reference API
  phrasing_intents:
  - id: listForms
    intent: List eForms and their identifiers
    question: Which eForms are available for filing, and what are their numeric IDs?
  - id: getTestStatus
    intent: Check test mode and submission limits
    question: Is the eForms environment currently in test mode?
  - id: listFaq
    intent: List eForms FAQ entries
    question: What are the frequently asked questions about eForms filings?
  phrasing_ops: 3
  slug: ferc-reference-api
- baseURL: https://api.data.ferc.gov/v1
  baseurl_source: declared
  conformant_ops: 1
  description: XBRL taxonomy versions, packages and sample forms for the FERC eForms.
  name: FERC Taxonomy API
  phrasing_intents:
  - id: listTaxonomyHistory
    intent: List published XBRL taxonomy versions
    question: Which XBRL taxonomy versions cover which reporting windows?
  - id: getTaxonomyFile
    intent: Download a taxonomy file bundle
    question: How do I download the XBRL schema files for a taxonomy version?
  - id: getTaxonomySampleForm
    intent: Download sample blank forms for a version
    question: Can I download blank rendered forms for a taxonomy version?
  - id: getTaxonomyReleaseFiles
    intent: Get the taxonomy release notes PDF
    question: Where are the current taxonomy release notes?
  - id: listTaxonomyRevisions
    intent: List taxonomy revisions
    question: What administrative taxonomy revisions exist?
  phrasing_ops: 5
  slug: ferc-taxonomy-api
arazzos:
- description: 'The full happy path against the FERC Open Data API: list the catalog, resolve a dataset ID from the nested data-sets array, read its metadata and record count, fetch the column dictionary so the rows '
  name: FERC open data — discover a dataset and retrieve it
  slug: ferc-dataset-discovery-and-retrieval
artifact_total: 25
collections:
- collection_type: open
  name: API Endpoints
  slug: open-ferc-data-api
- collection_type: open
  name: FERC eForms (eCollection) API
  slug: open-ferc-eforms-api-openapi-derived
common:
- group: design
  href: https://artifacts.apis.io/ferc/rules/ferc-rules.yml
  title: ''
  type: Spectral
  url: rules/ferc-rules.yml
- group: design
  href: https://artifacts.apis.io/ferc/json-ld/ferc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ferc-context.jsonld
- group: design
  href: https://artifacts.apis.io/ferc/vocabulary/ferc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ferc-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/ferc/lifecycle/ferc-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/ferc-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/ferc/hosts/ferc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ferc-hosts.yml
- group: other
  href: https://artifacts.apis.io/ferc/vendors/ferc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ferc-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ferc.gov/news-events/news/decisions-notices?new=
- group: docs
  href: https://artifacts.apis.io/ferc/openapi/_original/ferc-data-api-openapi.json
  title: FERC Open Data API — OpenAPI 3.0 published by FERC
  type: OpenAPI
  url: openapi/_original/ferc-data-api-openapi.json
- group: docs
  href: https://artifacts.apis.io/ferc/openapi/_ae-authored/ferc-eforms-api-openapi-derived.yml
  title: FERC eForms API — OpenAPI 3.1 derived by API Evangelist
  type: OpenAPI
  url: openapi/_ae-authored/ferc-eforms-api-openapi-derived.yml
- group: other
  href: https://artifacts.apis.io/ferc/overlays/ferc-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ferc-data-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ferc/agentic-access/ferc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ferc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ferc/security/ferc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ferc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ferc/authentication/ferc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ferc-authentication.yml
- group: design
  href: https://artifacts.apis.io/ferc/conventions/ferc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ferc-conventions.yml
- group: design
  href: https://artifacts.apis.io/ferc/errors/ferc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ferc-problem-types.yml
- group: build
  href: https://artifacts.apis.io/ferc/examples/ferc-data-api-examples.yml
  title: ''
  type: Examples
  url: examples/ferc-data-api-examples.yml
- group: build
  href: https://artifacts.apis.io/ferc/examples/ferc-eforms-api-examples.yml
  title: ''
  type: Examples
  url: examples/ferc-eforms-api-examples.yml
- group: operate
  href: https://artifacts.apis.io/ferc/rate-limits/ferc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ferc-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ferc/lifecycle/ferc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ferc-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ferc/changelog/ferc-changelog.yml
  title: FERC eForms XBRL taxonomy release history
  type: ChangeLog
  url: changelog/ferc-changelog.yml
- group: design
  href: https://artifacts.apis.io/ferc/data-model/ferc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ferc-data-model.yml
- group: design
  href: https://artifacts.apis.io/ferc/conformance/ferc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ferc-conformance.yml
- group: start
  href: https://artifacts.apis.io/ferc/sandbox/ferc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ferc-sandbox.yml
- group: start
  title: No official SDKs — registries probed, community packages recorded
  type: Console
  url: https://data.ferc.gov/developer/apiendpoints/
- group: agent
  href: https://artifacts.apis.io/ferc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ferc/arazzo/ferc-dataset-discovery-and-retrieval.yml
  title: Discover a FERC dataset and retrieve it
  type: Arazzo
  url: arazzo/ferc-dataset-discovery-and-retrieval.yml
- group: build
  href: https://artifacts.apis.io/ferc/collections/ferc-xbrl-submission-api.postman_collection.json
  title: FERC-XBRL submission collection published by FERC
  type: Postman
  url: collections/ferc-xbrl-submission-api.postman_collection.json
- group: company
  title: ''
  type: Website
  url: https://www.ferc.gov
- group: start
  title: ''
  type: Portal
  url: https://data.ferc.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://data.ferc.gov/developer/gettingstarted/
- group: docs
  title: ''
  type: APIReference
  url: https://data.ferc.gov/developer/apiendpoints/
- group: start
  title: ''
  type: GettingStarted
  url: https://data.ferc.gov/developer/gettingstarted/understanding-our-apis/
- group: other
  title: ''
  type: DataCatalog
  url: https://data.ferc.gov/datacatalog/
- group: start
  title: ''
  type: SignUp
  url: https://data.ferc.gov/developer/gettingstarted/sign-up-form/
- group: auth
  title: ''
  type: Authentication
  url: https://data.ferc.gov/developer/gettingstarted/api-key-usage/
- group: operate
  title: ''
  type: RateLimits
  url: https://data.ferc.gov/developer/gettingstarted/api-key-usage/
- group: operate
  title: ''
  type: Support
  url: https://data.ferc.gov/developer/helpandsupport/
- group: operate
  title: ''
  type: FAQ
  url: https://data.ferc.gov/developer/helpandsupport/api-faqs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.ferc.gov/disclaimer/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ferc.gov/privacy
- group: auth
  title: FERC Vulnerability Disclosure Policy v3.0 (CISA BOD 20-01)
  type: Security
  url: https://www.ferc.gov/media/ferc-vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/ferc/security/ferc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ferc-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.ferc.gov/vulnerability-disclosure-policy
- group: other
  title: ''
  type: Strategy
  url: https://www.ferc.gov/about/what-ferc/digital-strategy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/federal-energy-regulatory-commission
- group: docs
  title: eLibrary document repository (web only, no public API)
  type: Documentation
  url: https://www.ferc.gov/ferc-online/elibrary
- group: docs
  title: Electric Quarterly Reports (EQR) — bulk download, no public API
  type: Documentation
  url: https://www.ferc.gov/power-sales-and-markets/electric-quarterly-reports-eqr
- group: commercial
  href: https://artifacts.apis.io/ferc/terms/ferc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ferc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ferc/privacy/ferc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ferc-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/ferc/data-license/ferc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ferc-data-license.yml
created: '2026-07-27'
description: The Federal Energy Regulatory Commission (FERC) is the independent United States federal agency that regulates the interstate transmission of electricity, natural gas, and oil, licenses hydropower projects, and oversees the wholesale power markets run by the seven ISOs and RTOs. FERC sits on the wholesale side of the US energy value chain — it does not regulate retail utility service, retail rates, or the customer relationship, which remain with the fifty state public utility commissions. That jurisdictional line defines FERC's API posture exactly. FERC operates a real, self-serve open data API at api.data.ferc.gov, documented at data.ferc.gov with a published OpenAPI 3.0 description, a free 40-character API key issued from a sign-up form, a 1,000-request-per-hour rate limit, and X-Api-Key header or api_key query authentication on the api.data.gov API Umbrella stack — genuinely open market and regulatory data covering the Market-Based Rate Database, FERC Form No. 552 natural
  gas transactions, FERC Form 556 qualifying facility certifications, Company Registration, Annual Charges, Information Collections Management, and the NEPA infrastructure schedule. FERC also runs a credentialed OAuth2 XBRL submission API at ecollection.ferc.gov for the mandated eForms filings (Form Nos. 1, 2, 3-Q, 6, 60, 552, 714). What FERC does NOT do is any part of consumer energy data — there is no Green Button, no ESPI, no consumer data right, and no individual customer usage or billing API anywhere in FERC's surface, because retail customer data is outside its statutory reach. FERC is therefore an open-market-data, zero-consumer-data regulator, and it publishes a better documented API than most of the utilities it indirectly touches.
image: https://ecollection.ferc.gov/assets/images/ferc-logo/ferc%20logo.png
json_schemas:
- name: FormList
  property_count: 3
  slug: ferc-form-list
- name: PublicSubmission
  property_count: 11
  slug: ferc-public-submission
- name: SubmissionDetail
  property_count: 7
  slug: ferc-submission-detail
- name: TaxonomyVersion
  property_count: 11
  slug: ferc-taxonomy-version
- name: TestStatus
  property_count: 6
  slug: ferc-test-status
jsonld:
- class_count: 6
  name: Ferc Context
  property_count: 38
  slug: ferc-context
layout: provider
modified: '2026-09-16'
name: FERC
nav: Providers
network: true
overview: 'FERC publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Data API, Data Assets API, Details API, and 5 more. Tagged areas include Energy, United States, Energy Markets, Electricity, and Natural Gas.


  The FERC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FERC''s developer surface includes authentication, code examples, changelog, sandbox, developer console, developer portal, documentation, and 43 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 1
  name: FERC Rate Limits
  slug: ferc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: FERC API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: ferc-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.22
      facet: regulatory
      mean: 13.2
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.66
  coverage:
    artifact_dirs: 37
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 51.5
    developer_ergonomics: 63.4
    discoverability: 67.9
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 55.6
      derived: 5
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ferc/ferc-2026-08-07T165243.png
security:
- kind: authentication
  name: FERC Authentication
  slug: ferc-authentication
  summary_line: apiKey/oauth2/http · 4 schemes
- kind: domain-security
  name: FERC Domain Security
  slug: ferc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FERC Vulnerability Disclosure
  slug: ferc-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 2
skills:
- name: ferc-retrieve-open-data-dataset
  slug: ferc-retrieve-open-data-dataset
  url: https://artifacts.apis.io/ferc/skills/ferc-retrieve-open-data-dataset.md
- name: ferc-track-eforms-taxonomy
  slug: ferc-track-eforms-taxonomy
  url: https://artifacts.apis.io/ferc/skills/ferc-track-eforms-taxonomy.md
slug: ferc
tags:
- Energy
- United States
- Energy Markets
- Electricity
- Natural Gas
- Grid
- Regulator
- Government
- Open Data
- Wholesale Power Markets
- Hydro Power
- Oil Pipelines
website: https://www.ferc.gov
---

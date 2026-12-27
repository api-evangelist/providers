---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 22.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GEMI General Commercial Registry (Greece) Agentic Access
  operation_count: 12
  slug: businessportal-gr-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://opendata-api.businessportal.gr/api/opendata/v1
  baseurl_source: declared
  description: Επιχειρήσεις μέλη ΓΕΜΗ
  name: GEMI General Commercial Registry (Greece) Companies API
  slug: businessportal-gr-companies-api
- baseURL: https://opendata-api.businessportal.gr/api/opendata/v1
  baseurl_source: declared
  description: Έγγραφα εταιρειών ΓΕΜΗ
  name: GEMI General Commercial Registry (Greece) Company Documents API
  slug: businessportal-gr-companydocuments-api
- baseURL: https://opendata-api.businessportal.gr/api/opendata/v1
  baseurl_source: declared
  description: The DownloadFile API from GEMI General Commercial Registry (Greece) — 1 operation(s) for downloadfile.
  name: GEMI General Commercial Registry (Greece) Download File API
  slug: businessportal-gr-downloadfile-api
- baseURL: https://opendata-api.businessportal.gr/api/opendata/v1
  baseurl_source: declared
  description: Metadata και συστημικά δεδομένα Παραμετρικά αρχεία που αφορούν κριτήρια ή αναφορές από τα αποτελέσματα του API. Προτείνεται να αποθηκεύονται τακτικά στο σύστημά σας, μιας και αλλάζουν σπάνια
  name: GEMI General Commercial Registry (Greece) Metadata API
  slug: businessportal-gr-metadata-api
- baseURL: https://opendata-api.businessportal.gr/api/opendata/v1
  baseurl_source: declared
  description: The Misc API from GEMI General Commercial Registry (Greece) — 1 operation(s) for misc.
  name: GEMI General Commercial Registry (Greece) Misc API
  slug: businessportal-gr-misc-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/businessportal-gr/capabilities/businessportal-gr-capability-edges.yml
  title: GEMI General Commercial Registry (Greece) Business Capability Map
  type: CapabilityMap
  url: capabilities/businessportal-gr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/businessportal-gr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/businessportal-gr/agentic-access/businessportal-gr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/businessportal-gr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/businessportal-gr/rules/businessportal-gr-rules.yml
  title: ''
  type: Spectral
  url: rules/businessportal-gr-rules.yml
- group: design
  href: https://artifacts.apis.io/businessportal-gr/vocabulary/businessportal-gr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/businessportal-gr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/businessportal-gr/data-model/businessportal-gr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/businessportal-gr-data-model.yml
- group: design
  href: https://artifacts.apis.io/businessportal-gr/conventions/businessportal-gr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/businessportal-gr-conventions.yml
- group: start
  href: https://artifacts.apis.io/businessportal-gr/sandbox/businessportal-gr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/businessportal-gr-sandbox.yml
- group: design
  href: https://artifacts.apis.io/businessportal-gr/errors/businessportal-gr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/businessportal-gr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/businessportal-gr/conformance/businessportal-gr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/businessportal-gr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/businessportal-gr/llms/businessportal-gr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/businessportal-gr-llms.txt
- group: other
  href: https://artifacts.apis.io/businessportal-gr/hosts/businessportal-gr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/businessportal-gr-hosts.yml
- group: other
  href: https://artifacts.apis.io/businessportal-gr/vendors/businessportal-gr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/businessportal-gr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/businessportal-gr/authentication/businessportal-gr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/businessportal-gr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/businessportal-gr/security/businessportal-gr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/businessportal-gr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.businessportal.gr
- group: start
  title: ''
  type: DeveloperPortal
  url: https://opendata.businessportal.gr/
- group: docs
  title: ''
  type: Documentation
  url: https://opendata.businessportal.gr/techdocs/
- group: start
  title: ''
  type: SignUp
  url: https://opendata.businessportal.gr/register/
- group: commercial
  title: ''
  type: License
  url: https://opendata.businessportal.gr/license/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.businessportal.gr/en/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: mailto:support@uhc.gr
created: '2026-11-11'
description: GEMI (Γενικό Εμπορικό Μητρώο, the Greek General Commercial Registry) is Greece's official business register, run by the Central GEMI Service of the Hellenic Chambers (ΚΕΕΕ / uhc.gr) through businessportal.gr. Its OpenData GEMI service publishes a read-only, API-key REST API (Swagger 2.0, JSON) to search registered companies, fetch a company's public publicity record and documents by GEMI number, and download reference lists (activities/KAD, prefectures, municipalities, legal forms, statuses), licensed ODC-BY-1.0.
image: https://www.businessportal.gr/wp-content/uploads/2020/07/gemi_app_logo_512x512.png
layout: provider
modified: '2026-11-11'
name: GEMI General Commercial Registry (Greece)
nav: Providers
network: true
overview: 'GEMI General Commercial Registry (Greece) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Companies API, Company Documents API, Download File API, and 2 more. Tagged areas include Company, Business Registry, Government, Open Data, and Greece.


  The GEMI General Commercial Registry (Greece) catalog on APIs.io includes 1 Spectral governance ruleset.


  GEMI General Commercial Registry (Greece)''s developer surface includes sandbox, authentication, documentation, signup flow, support, and 17 more developer resources.'
plans:
- name: GEMI General Commercial Registry (Greece) Plans Pricing
  plan_count: 0
  slug: businessportal-gr-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: GEMI General Commercial Registry (Greece) Rate Limits
  slug: businessportal-gr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: GEMI General Commercial Registry (Greece) API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: businessportal-gr-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.25
      facet: regulatory
      mean: 13.3
      score: 15.0
      weight: 0.15
    base: 36.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.83
  coverage:
    artifact_dirs: 22
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - greece
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: GEMI General Commercial Registry (Greece) Authentication
  slug: businessportal-gr-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: GEMI General Commercial Registry (Greece) Domain Security
  slug: businessportal-gr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: lookup-greek-company
  slug: businessportal-gr-lookup-greek-company
  url: https://artifacts.apis.io/businessportal-gr/skills/businessportal-gr-lookup-greek-company.md
slug: businessportal-gr
tags:
- Company
- Business Registry
- Government
- Open Data
- Greece
- Company Data
- Public Sector
website: https://www.businessportal.gr
---

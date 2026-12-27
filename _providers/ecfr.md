---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - rate-limits
  - security
  - '{''url'': ''https://www.ecfr.gov'', ''status'': 302, ''note'': ''declared website redirects to https://unblock.federalregister.gov/ — a different registrable domain (ecfr.gov -> federalregister.gov), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Electronic Code of Federal Regulations Agentic Access
  operation_count: 15
  slug: ecfr-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- baseURL: https://www.ecfr.gov/api/versioner/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Access eCFR metadata through JSON
  name: eCFR Admin Service API
  slug: ecfr-admin-service-api
- baseURL: https://www.ecfr.gov/api/versioner/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Historical search of the eCFR
  name: eCFR Search Service API
  slug: ecfr-search-service-api
- baseURL: https://www.ecfr.gov/api/versioner/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Access CFR content and structure files through JSON and XML
  name: eCFR Versioner Service API
  slug: ecfr-versioner-service-api
artifact_total: 26
collections:
- collection_type: open
  name: eCFR API Documentation Admin Service API
  slug: open-ecfr-admin-service-api
- collection_type: open
  name: eCFR API Documentation Admin Service Search Service API
  slug: open-ecfr-search-service-api
- collection_type: open
  name: eCFR API Documentation Admin Service Versioner Service API
  slug: open-ecfr-versioner-service-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.ecfr.gov/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ecfr.gov/reader-aids/government-policy-and-ofr-procedures/privacy
- group: commercial
  href: https://artifacts.apis.io/ecfr/finops/ecfr-finops.yml
  title: ''
  type: FinOps
  url: finops/ecfr-finops.yml
- group: operate
  href: https://artifacts.apis.io/ecfr/rate-limits/ecfr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ecfr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ecfr/plans/ecfr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ecfr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ecfr/rules/ecfr-rules.yml
  title: ''
  type: Spectral
  url: rules/ecfr-rules.yml
- group: design
  href: https://artifacts.apis.io/ecfr/rules/ecfr-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ecfr-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ecfr/vocabulary/ecfr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ecfr-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/ecfr/security/ecfr-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ecfr-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ecfr/errors/ecfr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ecfr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ecfr/conformance/ecfr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ecfr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ecfr/llms/ecfr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecfr-llms.txt
- group: auth
  href: https://artifacts.apis.io/ecfr/well-known/ecfr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ecfr-security.txt
- group: agent
  href: https://artifacts.apis.io/ecfr/well-known/ecfr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecfr-well-known.yml
- group: other
  href: https://artifacts.apis.io/ecfr/hosts/ecfr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecfr-hosts.yml
- group: build
  href: https://artifacts.apis.io/ecfr/packages/ecfr-packages.yml
  title: ''
  type: SDKs
  url: packages/ecfr-packages.yml
- group: build
  href: https://artifacts.apis.io/ecfr/packages/ecfr-packages.yml
  title: ''
  type: Packages
  url: packages/ecfr-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ecfr.gov/reader-aids/using-ecfr/getting-started
- group: other
  href: https://artifacts.apis.io/ecfr/capabilities/ecfr-capability-edges.yml
  title: eCFR Business Capability Map
  type: CapabilityMap
  url: capabilities/ecfr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ecfr/agentic-access/ecfr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ecfr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ecfr/security/ecfr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ecfr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ecfr/security/ecfr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecfr-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.ecfr.gov/developers/documentation/api/v1
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/usgpo
- group: company
  title: ''
  type: Blog
  url: https://www.federalregister.gov/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ecfr.gov/developers
coverage:
  checked: '2026-12-08'
  detail: The eCFR developer documentation pages are rendered via JavaScript and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.ecfr.gov/developers/documentation/api/v1
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: The Electronic Code of Federal Regulations (eCFR) provides a continuously updated, online version of the Code of Federal Regulations, offering searchable access to the general and permanent rules published in the Federal Register by U.S. federal agencies. This REST API enables programmatic retrieval of CFR content, version history, titles, and related metadata, supporting developers in building applications that need up‑to‑date regulatory information.
examples:
- key_count: 1
  name: Agencies Response
  slug: agencies-response
- key_count: 1
  name: Ancestry Response
  slug: ancestry-response
- key_count: 2
  name: Search Results Response
  slug: search-results-response
- key_count: 2
  name: Titles Response
  slug: titles-response
- key_count: 2
  name: Versions Response
  slug: versions-response
finops:
- has_sources: false
  method: generated
  name: Electronic Code of Federal Regulations Finops
  primary_unit: ''
  service_category: ''
  slug: ecfr-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ecfr.png
json_schemas:
- name: AgenciesResponse
  property_count: 1
  slug: agencies-response
- name: Agency
  property_count: 7
  slug: agency
- name: CfrAncestor
  property_count: 6
  slug: cfr-ancestor
- name: CfrTitle
  property_count: 6
  slug: cfr-title
- name: ContentVersion
  property_count: 10
  slug: content-version
- name: EcfrCorrection
  property_count: 13
  slug: correction
- name: SearchResult
  property_count: 12
  slug: search-result
layout: provider
modified: '2026-06-13'
name: Electronic Code of Federal Regulations
nav: Providers
network: true
overview: 'Electronic Code of Federal Regulations publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: eCFR Admin Service API, eCFR Search Service API, and eCFR Versioner Service API. Tagged areas include Federal Regulations, Government, Legal, Compliance, and Open Data.


  The Electronic Code of Federal Regulations catalog on APIs.io includes 2 Spectral governance rulesets.


  Electronic Code of Federal Regulations'' developer surface includes getting-started guide, documentation, engineering blog, pricing, and 22 more developer resources.'
plans:
- name: Electronic Code of Federal Regulations Plans Pricing
  plan_count: 1
  slug: ecfr-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Electronic Code of Federal Regulations Rate Limits
  slug: ecfr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Electronic Code of Federal Regulations — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ecfr-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Electronic Code of Federal Regulations API Rules
  rule_count: 34
  severity_counts:
    error: 29
    hint: 0
    info: 3
    warn: 2
  slug: ecfr-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 13.3
      score: 23.9
      weight: 0.15
    base: 32.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.77
  coverage:
    artifact_dirs: 28
    catalog_earned: 51.5
    catalog_earned_first_party: 8.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 44.0
    developer_ergonomics: 18.6
    discoverability: 83.9
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ecfr/ecfr-2026-07-25T212731.png
security:
- kind: domain-security
  name: Electronic Code of Federal Regulations Domain Security
  slug: ecfr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Electronic Code of Federal Regulations Vulnerability Disclosure
  slug: ecfr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ecfr
tags:
- Federal Regulations
- Government
- Legal
- Compliance
- Open Data
- United States
website: https://www.ecfr.gov/
---

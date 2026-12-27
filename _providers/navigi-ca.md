---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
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
    error_semantics: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Navigi Agentic Access
  operation_count: 8
  slug: navigi-ca-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://api.navigi.ca
  baseurl_source: declared
  description: The Communities API from Navigi — 3 operation(s) for communities.
  name: Navigi Communities API
  slug: navigi-ca-communities-api
- baseURL: https://api.navigi.ca
  baseurl_source: declared
  description: The Export API from Navigi — 1 operation(s) for export.
  name: Navigi Export API
  slug: navigi-ca-export-api
- baseURL: https://api.navigi.ca
  baseurl_source: declared
  description: The Navigi.ca API API from Navigi — 1 operation(s) for navigi.ca api.
  name: Navigi Navigi.ca API
  slug: navigi-ca-navigi-ca-api-api
- baseURL: https://api.navigi.ca
  baseurl_source: declared
  description: The Needs API from Navigi — 1 operation(s) for needs.
  name: Navigi Needs API
  slug: navigi-ca-needs-api
- baseURL: https://api.navigi.ca
  baseurl_source: declared
  description: The Services API from Navigi — 2 operation(s) for services.
  name: Navigi Services API
  slug: navigi-ca-services-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/navigi-ca/agentic-access/navigi-ca-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/navigi-ca-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/navigi-ca/rules/navigi-ca-rules.yml
  title: ''
  type: Spectral
  url: rules/navigi-ca-rules.yml
- group: design
  href: https://artifacts.apis.io/navigi-ca/conformance/navigi-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/navigi-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/navigi-ca/llms/navigi-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/navigi-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/navigi-ca/well-known/navigi-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/navigi-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/navigi-ca/hosts/navigi-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/navigi-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/navigi-ca/vendors/navigi-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/navigi-ca-vendors.yml
- group: auth
  href: https://artifacts.apis.io/navigi-ca/security/navigi-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/navigi-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://navigi.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://navigi.ca/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://api.navigi.ca/v1/mcp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://navigi.ca/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://navigi.ca/terms/
- group: company
  title: ''
  type: About
  url: https://navigi.ca/about-navigi/
- group: other
  title: ''
  type: Standard
  url: https://navigi.ca/standard/
created: '2026-11-19'
description: Navigi is a free, publicly accessible directory of community services across Canada, published by HelpSeeker Technologies. It aggregates over 107,000 listings from 5,167 communities, providing up‑to‑date information on food, housing, health, legal aid, employment, childcare and more. Funded by Canadian government programs and sustained by HelpSeeker’s social‑enterprise products, Navigi aims to help anyone in need find help quickly, without ads or tracking.
image: https://navigi.ca/assets/brand/og.jpg
layout: provider
modified: '2026-11-19'
name: Navigi
nav: Providers
network: true
overview: 'Navigi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Communities API, Export API, Navigi.ca API, and 2 more. Tagged areas include Company, Directory, Canada, Social Good, and Open Data.


  The Navigi catalog on APIs.io includes 1 Spectral governance ruleset.


  Navigi''s developer surface includes documentation, API reference, and 13 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Navigi API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: navigi-ca-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 13.3
      score: 14.3
      weight: 0.15
    base: 31.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.94
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 44.0
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Navigi Domain Security
  slug: navigi-ca-domain-security
  summary_line: TLSv1.3 · DMARC
slug: navigi-ca
tags:
- Company
- Directory
- Canada
- Social Good
- Open Data
website: https://navigi.ca/
---

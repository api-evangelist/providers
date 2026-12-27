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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cogniledger-eu/llms/cogniledger-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cogniledger-eu-llms.txt
- group: other
  href: https://artifacts.apis.io/cogniledger-eu/hosts/cogniledger-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cogniledger-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/cogniledger-eu/vendors/cogniledger-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cogniledger-eu-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://cogniledger.eu/blog
- group: auth
  href: https://artifacts.apis.io/cogniledger-eu/security/cogniledger-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cogniledger-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cogniledger.eu/
coverage:
  checked: '2026-11-04'
  detail: The provider's website and preflight data show no public API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://cogniledger.eu/
  reason: not-a-software-company
  state: none
created: '2026-11-04'
description: CogniLedger Solutions S.R.L. is a Bucharest‑based AI consulting practice founded in late 2025. They help European SMBs adopt AI through vendor‑agnostic consulting, AI Visibility services, and EU AI Act security audits. Their products include the Makuri tutoring platform and the Family Hub modular AI assistant. The company emphasizes practical implementation, compliance, and multilingual support across Romania, Poland, Czech Republic, Germany, and the Netherlands.
image: https://cogniledger.eu/og-default.png
layout: provider
modified: '2026-11-04'
name: CogniLedger Solutions S.R.L.
nav: Providers
network: true
overview: 'CogniLedger Solutions S.R.L. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Consulting, European, Small Business, and Education.


  CogniLedger Solutions S.R.L.''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.61
      facet: regulatory
      mean: 18.4
      score: 1.0
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - romania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 3.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CogniLedger Solutions S.R.L. Domain Security
  slug: cogniledger-eu-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cogniledger-eu
tags:
- Artificial Intelligence
- Consulting
- European
- Small Business
- Education
website: https://cogniledger.eu/
---

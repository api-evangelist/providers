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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/halodoc/llms/halodoc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/halodoc-llms.txt
- group: auth
  href: https://artifacts.apis.io/halodoc/well-known/halodoc-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/halodoc-security.txt
- group: agent
  href: https://artifacts.apis.io/halodoc/well-known/halodoc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/halodoc-well-known.yml
- group: other
  href: https://artifacts.apis.io/halodoc/hosts/halodoc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/halodoc-hosts.yml
- group: other
  href: https://artifacts.apis.io/halodoc/vendors/halodoc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/halodoc-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.halodoc.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.halodoc.com/media
- group: start
  title: ''
  type: Login
  url: https://www.halodoc.com/login
- group: auth
  href: https://artifacts.apis.io/halodoc/security/halodoc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/halodoc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/halodoc/security/halodoc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halodoc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.halodoc.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.halodoc.com/mcp
  - status: 200
    url: https://www.halodoc.com
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Halodoc is an Indonesian digital health platform that connects patients with doctors, pharmacies, and labs. It offers services such as online consultations, medicine delivery, lab test bookings, and health information. The platform aims to improve access to healthcare across Indonesia by leveraging technology and a network of medical professionals.
layout: provider
modified: '2026-12-03'
name: Halodoc
nav: Providers
network: true
overview: Halodoc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Telehealth, Indonesia, Digital Health, and Platform.
random_paper: 10
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 9.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Halodoc Domain Security
  slug: halodoc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Halodoc Vulnerability Disclosure
  slug: halodoc-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: halodoc
tags:
- Health
- Telehealth
- Indonesia
- Digital Health
- Platform
website: https://www.halodoc.com
---

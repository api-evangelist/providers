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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/ferbu-no/llms/ferbu-no-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ferbu-no-llms.txt
- group: other
  href: https://artifacts.apis.io/ferbu-no/hosts/ferbu-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ferbu-no-hosts.yml
- group: other
  href: https://artifacts.apis.io/ferbu-no/vendors/ferbu-no-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ferbu-no-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ferbu-no/security/ferbu-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ferbu-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ferbu.no/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://ferbu.no/mcp
  - status: 200
    url: https://ferbu.no/
  reason: no-developer-program
  state: none
created: '2026-11-07'
description: Klinikk Ferbu is a Norwegian hair transplant and hair loss clinic based in Hamar. The website offers information about procedures, booking, pricing, and patient care. It integrates Stripe for payments and uses modern web technologies, including React and Vercel hosting. The site provides AI context files (llms.txt) and complies with privacy and security standards.
image: https://ferbu.no/logo.svg
layout: provider
modified: '2026-11-07'
name: Klinikk Ferbu
nav: Providers
network: true
overview: Klinikk Ferbu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Hair Transplant, Norway, and Clinics.
random_paper: 38
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.1
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Klinikk Ferbu Domain Security
  slug: ferbu-no-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ferbu-no
tags:
- Healthcare
- Hair Transplant
- Norway
- Clinics
website: https://ferbu.no/
---

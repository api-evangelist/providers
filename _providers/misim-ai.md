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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MISIM.AI provides a Hebrew tax research assistant API (no public contract found).
  name: MISIM.AI API
  slug: misimai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/misim-ai/well-known/misim-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/misim-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/misim-ai/hosts/misim-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/misim-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/misim-ai/vendors/misim-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/misim-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.misim.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.misim.ai/privacy
- group: auth
  href: https://artifacts.apis.io/misim-ai/security/misim-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/misim-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://misim.ai/
coverage:
  checked: '2026-11-18'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://www.misim.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: MISIM.AI provides an Israeli tax research tool for accountants, offering VAT calculations, filing dates, tax authority forms, and legislation searches. It connects to Claude and ChatGPT for AI assistance without requiring registration, and sources official tax authority and Knesset data. The service is aimed at freelancers, self‑employed professionals, and employees in Israel, delivering quick, sourced tax answers.
image: https://www.misim.ai/misim/opengraph-image?0e1268bc5830901c
layout: provider
modified: '2026-11-18'
name: MISIM.AI
nav: Providers
network: true
overview: MISIM.AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Tax, Artificial Intelligence, Israel, and Accounting.
random_paper: 30
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MISIM.AI Domain Security
  slug: misim-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: misim-ai
tags:
- Finance
- Tax
- Artificial Intelligence
- Israel
- Accounting
website: https://misim.ai/
---

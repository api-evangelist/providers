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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public web interface for Namandu mental health platform; no public machine‑readable API discovered.
  name: Namandu API
  slug: namandu-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/namandu-org/llms/namandu-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namandu-org-llms.txt
- group: other
  href: https://artifacts.apis.io/namandu-org/hosts/namandu-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/namandu-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/namandu-org/vendors/namandu-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/namandu-org-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://app.namandu.org/help-center
- group: start
  title: ''
  type: Login
  url: https://app.namandu.org/login
- group: auth
  href: https://artifacts.apis.io/namandu-org/security/namandu-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namandu-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://namandu.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.namandu.org/
- group: company
  title: ''
  type: Blog
  url: https://www.namandu.org/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.namandu.org/privacidade-usuario
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.namandu.org/termos-usuario
- group: commercial
  title: ''
  type: Pricing
  url: https://www.namandu.org/precos
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found despite probing known hosts and docs pages.
  evidence:
  - status: 404
    url: https://api.namandu.org/openapi.json
  - status: 200
    url: https://app.namandu.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Namandu provides a digital mental health platform offering free, anonymous, AI‑guided anxiety relief and access to verified psychologists. Users can start a guided breathing exercise, chat with an AI companion, and schedule video sessions without creating an account. The service is available via web, Android and iOS apps, and emphasizes privacy, scientific grounding, and support for a range of mental health concerns such as anxiety, depression, stress, and burnout.
image: https://www.namandu.org/og/inicio.png
layout: provider
modified: '2026-11-19'
name: Namandu
nav: Providers
network: true
overview: 'Namandu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mental Health, Artificial Intelligence, Anonymous, Free, and Brazil.


  Namandu''s developer surface includes support, documentation, engineering blog, pricing, and 8 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 12.1
      score: 6.5
      weight: 0.15
    base: 15.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Namandu Domain Security
  slug: namandu-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: namandu-org
tags:
- Mental Health
- Artificial Intelligence
- Anonymous
- Free
- Brazil
website: https://namandu.org/
---

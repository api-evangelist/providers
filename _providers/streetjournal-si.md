---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/streetjournal-si/plans/streetjournal-si-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/streetjournal-si-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/streetjournal-si/llms/streetjournal-si-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streetjournal-si-llms.txt
- group: agent
  href: https://artifacts.apis.io/streetjournal-si/well-known/streetjournal-si-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/streetjournal-si-well-known.yml
- group: other
  href: https://artifacts.apis.io/streetjournal-si/hosts/streetjournal-si-hosts.yml
  title: ''
  type: Hosts
  url: hosts/streetjournal-si-hosts.yml
- group: other
  href: https://artifacts.apis.io/streetjournal-si/vendors/streetjournal-si-vendors.yml
  title: ''
  type: Vendors
  url: vendors/streetjournal-si-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://streetjournal.si/news
- group: auth
  href: https://artifacts.apis.io/streetjournal-si/security/streetjournal-si-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streetjournal-si-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://streetjournal.si/
- group: docs
  title: ''
  type: Documentation
  url: https://streetjournal.si/about
- group: commercial
  title: ''
  type: Pricing
  url: https://streetjournal.si/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://streetjournal.si/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://streetjournal.si/privacy
- group: operate
  title: ''
  type: Support
  url: https://streetjournal.si/login
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found despite probing the API host and checking the website.
  evidence:
  - status: unreachable
    url: https://api.streetjournal.si/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Street Journal is an AI‑powered stock news summarisation service based in Ljubljana, Slovenia. It provides daily briefings of market news tailored to the individual investor’s portfolio, delivering concise reports each morning via the app or email. Built by Agentic d.o.o., the platform aggregates public news and market data, summarises it with language models, and offers free and paid subscription tiers. It is not affiliated with The Wall Street Journal.
image: https://streetjournal.si/og.png
layout: provider
modified: '2026-11-25'
name: Street Journal
nav: Providers
network: true
overview: 'Street Journal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Stock News, and Subscription Service.


  Street Journal''s developer surface includes documentation, pricing, support, and 10 more developer resources.'
plans:
- name: Street Journal Plans Pricing
  plan_count: 2
  slug: streetjournal-si-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 16.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - slovenia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 15.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Street Journal Domain Security
  slug: streetjournal-si-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: streetjournal-si
tags:
- Artificial Intelligence
- Stock News
- Subscription Service
website: https://streetjournal.si/
---

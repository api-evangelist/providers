---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: Finvygo provides a wealth tracking API (details not publicly documented).
  name: Finvygo API
  slug: finvygo-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/finvygo-com/plans/finvygo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finvygo-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/finvygo-com/llms/finvygo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finvygo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/finvygo-com/well-known/finvygo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finvygo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/finvygo-com/hosts/finvygo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finvygo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/finvygo-com/vendors/finvygo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finvygo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finvygo.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finvygo.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://finvygo.com/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://finvygo.com/en/news
- group: start
  title: ''
  type: Login
  url: https://finvygo.com/en/login
- group: company
  title: ''
  type: Blog
  url: https://finvygo.com/en/blog
- group: auth
  href: https://artifacts.apis.io/finvygo-com/security/finvygo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finvygo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finvygo.com/
coverage:
  checked: '2026-11-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract discovered despite public pricing page.
  evidence:
  - status: 404
    url: https://api.finvygo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Finvygo is an anonymous wealth tracker offering free tracking of stocks, crypto, real estate, savings and loans. It aggregates your whole net worth without requiring a name or email, providing automatic price updates and a single-screen view. The service is based in Paris, France, under the legal entity Exocore Group, and aims to give users privacy‑focused financial insight.
image: https://finvygo.com/en/opengraph-image
layout: provider
modified: '2026-11-08'
name: Finvygo
nav: Providers
network: true
overview: 'Finvygo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Wealth Management, Privacy, Anonymous, and Tracking.


  Finvygo''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Finvygo Plans Pricing
  plan_count: 3
  slug: finvygo-com-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 19.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.59
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 19.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Finvygo Domain Security
  slug: finvygo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: finvygo-com
tags:
- Fintech
- Wealth Management
- Privacy
- Anonymous
- Tracking
website: https://finvygo.com/
---

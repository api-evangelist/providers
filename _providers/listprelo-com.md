---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Pricing plans and API reference for ListPrelo
  name: ListPrelo API
  slug: listprelo-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/listprelo-com/plans/listprelo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/listprelo-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/listprelo-com/llms/listprelo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listprelo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/listprelo-com/well-known/listprelo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/listprelo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/listprelo-com/hosts/listprelo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/listprelo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/listprelo-com/vendors/listprelo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/listprelo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.listprelo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.listprelo.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.listprelo.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.listprelo.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.listprelo.com/blog
- group: auth
  href: https://artifacts.apis.io/listprelo-com/security/listprelo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listprelo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://listprelo.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://listprelo.com/mcp
  - status: 401
    url: https://www.listprelo.com/mcp
  - status: 200
    url: https://listprelo.com/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: ListPrelo provides an AI-powered tool that helps eBay sellers automate the creation of product listings. Users can upload a batch of photos, and the platform uses computer vision and pricing algorithms to identify items, generate titles, descriptions, and competitive prices, then publishes the listings directly to eBay via the official Trading API. The service also offers free tools such as Scout for valuation, niche scanning, and fee calculators across multiple marketplaces, aiming to streamline bulk listing workflows for small businesses and power sellers.
image: https://www.listprelo.com/og-image.png
layout: provider
modified: '2026-11-17'
name: ListPrelo
nav: Providers
network: true
overview: 'ListPrelo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, eBay, Listing Automation, Bulk Tools, and Pricing Calculators.


  ListPrelo''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: ListPrelo Plans Pricing
  plan_count: 5
  slug: listprelo-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.08
  coverage:
    artifact_dirs: 12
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
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/listprelo-com/listprelo-com-2026-12-08T224926.png
security:
- kind: domain-security
  name: ListPrelo Domain Security
  slug: listprelo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: listprelo-com
tags:
- Artificial Intelligence
- eBay
- Listing Automation
- Bulk Tools
- Pricing Calculators
website: https://listprelo.com/
---

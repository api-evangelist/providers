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
- group: commercial
  href: https://artifacts.apis.io/weare904digitalmedia-com/plans/weare904digitalmedia-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weare904digitalmedia-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/weare904digitalmedia-com/llms/weare904digitalmedia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weare904digitalmedia-com-llms.txt
- group: other
  href: https://artifacts.apis.io/weare904digitalmedia-com/hosts/weare904digitalmedia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weare904digitalmedia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/weare904digitalmedia-com/vendors/weare904digitalmedia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/weare904digitalmedia-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://weare904digitalmedia.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://weare904digitalmedia.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://weare904digitalmedia.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://weare904digitalmedia.com/blog
- group: auth
  href: https://artifacts.apis.io/weare904digitalmedia-com/security/weare904digitalmedia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weare904digitalmedia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://weare904digitalmedia.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://weare904digitalmedia.com/
  reason: no-developer-program
  state: none
created: '2026-11-28'
description: 904 Digital Media is a Jacksonville-based marketing agency that builds websites, local SEO, and a booking hub for service businesses. They provide digital solutions including website development, search optimization, and a booking platform that enables customers to schedule, pay, and leave reviews via mobile devices.
image: https://weare904digitalmedia.com/opengraph-image?809c9b3dcc5f3e1a
layout: provider
modified: '2026-11-28'
name: 904 Digital Media
nav: Providers
network: true
overview: '904 Digital Media is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Jacksonville, Digital Media, and Booking Hub.


  904 Digital Media''s developer surface includes pricing, getting-started guide, engineering blog, and 7 more developer resources.'
plans:
- name: 904 Digital Media Plans Pricing
  plan_count: 6
  slug: weare904digitalmedia-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 16.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 904 Digital Media Domain Security
  slug: weare904digitalmedia-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: weare904digitalmedia-com
tags:
- Company
- Marketing
- Jacksonville
- Digital Media
- Booking Hub
website: https://weare904digitalmedia.com/
---

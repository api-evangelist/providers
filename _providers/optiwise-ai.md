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
- group: other
  href: https://artifacts.apis.io/optiwise-ai/hosts/optiwise-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/optiwise-ai-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.optiwise.ai/portal/en/home
- group: auth
  href: https://artifacts.apis.io/optiwise-ai/security/optiwise-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optiwise-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.optiwise.ai
coverage:
  checked: '2026-12-17'
  detail: The provider’s website offers no public API docs or machine‑readable spec despite being reachable.
  evidence:
  - status: 200
    url: https://www.optiwise.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Optiwise.ai provides AI‑driven listing optimization and Walmart SEO solutions for e‑commerce sellers. Their platform helps merchants list products efficiently across marketplaces, manage advertising, and track performance, aiming to maximize visibility and sales through data‑backed recommendations and automation.
image: https://www.optiwise.ai/wp-content/themes/ezoptimizer/assets/images/logoimg.png
layout: provider
modified: '2026-12-17'
name: Optiwise.ai
nav: Providers
network: true
overview: 'Optiwise.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace Optimization, Listing Optimization, Sponsored Ads, Rich Media, and Walmart.


  Optiwise.ai''s developer surface includes support and 3 more developer resources.'
plans:
- name: Optiwise.ai Plans Pricing
  plan_count: 0
  slug: optiwise-ai-plans-pricing
random_paper: 11
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.83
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Optiwise.ai Domain Security
  slug: optiwise-ai-domain-security
  summary_line: TLSv1.2 · DMARC
slug: optiwise-ai
tags:
- Marketplace Optimization
- Listing Optimization
- Sponsored Ads
- Rich Media
- Walmart
- Amazon
website: https://www.optiwise.ai
---

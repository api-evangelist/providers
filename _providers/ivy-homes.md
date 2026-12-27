---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  href: https://artifacts.apis.io/ivy-homes/plans/ivy-homes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ivy-homes-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ivy-homes/hosts/ivy-homes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ivy-homes-hosts.yml
- group: other
  href: https://artifacts.apis.io/ivy-homes/vendors/ivy-homes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ivy-homes-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ivy.homes/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ivy.homes/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://ivy.homes/pricing-refund-cancellations
- group: company
  title: ''
  type: Blog
  url: https://ivy.homes/blog
- group: auth
  href: https://artifacts.apis.io/ivy-homes/security/ivy-homes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ivy-homes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ivy.homes
coverage:
  checked: '2026-12-17'
  detail: The Ivy Homes website provides only HTML pages without any machine‑readable API specification.
  evidence:
  - status: 200
    url: https://ivy.homes/sell
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: 'Ivy Homes is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by y-combinator) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-17'
name: Ivy Homes
nav: Providers
network: true
overview: 'Ivy Homes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Home Selling, PropTech, Bangalore, Instant Offer, and Zero-Commission.


  Ivy Homes'' developer surface includes pricing, engineering blog, and 7 more developer resources.'
plans:
- name: Ivy Homes Plans Pricing
  plan_count: 1
  slug: ivy-homes-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.03
  coverage:
    artifact_dirs: 8
    catalog_earned: 28.0
    catalog_earned_first_party: 8.0
    catalog_gap: 87.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ivy Homes Domain Security
  slug: ivy-homes-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ivy-homes
tags:
- Home Selling
- PropTech
- Bangalore
- Instant Offer
- Zero-Commission
website: https://ivy.homes
---

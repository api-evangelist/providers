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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/demand-curve/plans/demand-curve-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/demand-curve-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/demand-curve/hosts/demand-curve-hosts.yml
  title: ''
  type: Hosts
  url: hosts/demand-curve-hosts.yml
- group: other
  href: https://artifacts.apis.io/demand-curve/vendors/demand-curve-vendors.yml
  title: ''
  type: Vendors
  url: vendors/demand-curve-vendors.yml
- group: auth
  href: https://artifacts.apis.io/demand-curve/security/demand-curve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/demand-curve-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.demandcurve.com
- group: company
  title: ''
  type: About
  url: https://www.demandcurve.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.demandcurve.com/newsletter
- group: operate
  title: ''
  type: Support
  url: https://www.demandcurve.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.demandcurve.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.demandcurve.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.demandcurve.com/legal/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/demandcurve/
created: '2026-12-15'
description: Demand Curve is a Y Combinator-backed growth agency for startups, combining senior marketing operators with proprietary AI to run paid marketing, ad creative, landing pages, AI search and ChatGPT ads programs, alongside its Growth Newsletter (The Frontier). It is a services business and publishes no public developer API, documentation or SDKs on demandcurve.com.
image: https://www.demandcurve.com/assets/brand/og-default.jpg
layout: provider
modified: '2026-12-15'
name: Demand Curve
nav: Providers
network: true
overview: 'Demand Curve is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Growth Marketing, Marketing Agency, Paid Advertising, and Startups.


  Demand Curve''s developer surface includes engineering blog, support, and 10 more developer resources.'
plans:
- name: Demand Curve Plans Pricing
  plan_count: 4
  slug: demand-curve-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Demand Curve Rate Limits
  slug: demand-curve-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.9
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Demand Curve Domain Security
  slug: demand-curve-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: demand-curve
tags:
- Company
- Growth Marketing
- Marketing Agency
- Paid Advertising
- Startups
- Y Combinator
website: https://www.demandcurve.com
---

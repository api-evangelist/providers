---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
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
    auth_clarity: bearer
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Investment-as-a-service REST API that allows developers to embed regulated investment products (savings, mutual funds, treasury bills, Eurobonds, equities) into their applications. Supports user accou
  name: Cowrywise Embed API
  slug: embed-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/cowrywise/security/cowrywise-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cowrywise-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cowrywise/security/cowrywise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cowrywise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cowrywise.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cowrywise.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/cowrywise
- group: company
  title: ''
  type: LinkedIn
  url: https://ng.linkedin.com/company/cowrywise
- group: company
  title: ''
  type: Blog
  url: https://cowrywise.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://cowrywise.com/embed
- group: other
  title: ''
  type: X
  url: https://twitter.com/cowrywise
- group: commercial
  href: https://artifacts.apis.io/cowrywise/plans/cowrywise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cowrywise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cowrywise/rate-limits/cowrywise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cowrywise-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cowrywise/finops/cowrywise-finops.yml
  title: ''
  type: FinOps
  url: finops/cowrywise-finops.yml
created: '2026-06-13'
description: Cowrywise is a Nigerian wealth management platform and SEC-licensed fund manager offering savings plans, investment portfolios, dollar accounts, and financial goal tracking for individuals. The Embed API provides investment-as-a-service capabilities, enabling developers to integrate regulated African investment products — including savings, mutual funds, treasury bills, Eurobonds, and equities — into their own applications via a single REST API with OAuth 2.0 authentication.
finops:
- has_sources: false
  method: generated
  name: Cowrywise Finops
  primary_unit: ''
  service_category: ''
  slug: cowrywise-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cowrywise.png
layout: provider
modified: '2026-06-13'
name: Cowrywise
nav: Providers
network: true
overview: 'Cowrywise is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Wealth Management, Investment, Savings, and Mutual Funds.


  Cowrywise''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Cowrywise Plans Pricing
  plan_count: 2
  slug: cowrywise-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: Cowrywise Rate Limits
  slug: cowrywise-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 22.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 23.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cowrywise/cowrywise-2026-06-20T175153.png
security:
- kind: domain-security
  name: Cowrywise Domain Security
  slug: cowrywise-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Cowrywise Vulnerability Disclosure
  slug: cowrywise-vulnerability-disclosure
  summary_line: no policy recorded
slug: cowrywise
tags:
- Fintech
- Wealth Management
- Investment
- Savings
- Mutual Funds
- Nigeria
- Africa
- Financial Services
- REST API
website: https://cowrywise.com/
---

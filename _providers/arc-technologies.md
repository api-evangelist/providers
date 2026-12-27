---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Arc provides a unified financial operating platform for technology companies, combining cash management, treasury, debt capital, and AI-powered financial services. The platform is primarily accessed t
  name: Arc Platform
  slug: arc-platform
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/arc-technologies/plans/arc-technologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arc-technologies-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/arc-technologies/rate-limits/arc-technologies-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/arc-technologies-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/arc-technologies/finops/arc-technologies-finops.yml
  title: ''
  type: FinOps
  url: finops/arc-technologies-finops.yml
- group: auth
  href: https://artifacts.apis.io/arc-technologies/security/arc-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arc-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinarc.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.joinarc.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.joinarc.com/
- group: company
  title: ''
  type: Blog
  url: https://www.joinarc.com/blog
created: '2026-05-23'
description: Arc is an intelligent cash management platform for technology companies that consolidates business banking, treasury, debt capital, and AI-powered financial services into a single dashboard. Customers can sweep idle cash into yield-bearing accounts, manage liquidity across multiple accounts, raise debt capital, and access AI tooling for financial operations. Arc also offers a Global Treasury product that lets qualifying startups invest in US Treasury Bills as non-US entities while safeguarding funds in US brokerage accounts. The platform is primarily delivered through a hosted web application rather than a public REST API, and integrations are coordinated through Arc's solutions and customer success teams. Arc is positioned as a unified financial operating system for venture-backed and growth-stage technology businesses.
finops:
- has_sources: false
  method: generated
  name: Arc Finops
  primary_unit: ''
  service_category: API
  slug: arc-technologies-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arc-technologies.png
layout: provider
modified: '2026-05-23'
name: Arc
nav: Providers
network: true
overview: 'Arc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Arc, Treasury, Cash Management, Business Banking, and Yield.


  Arc''s developer surface includes pricing, signup flow, engineering blog, and 5 more developer resources.'
plans:
- name: Arc Plans Pricing
  plan_count: 1
  slug: arc-technologies-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Arc Rate Limits
  slug: arc-technologies-rate-limits
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.52
      facet: regulatory
      mean: 20.4
      score: 3.6
      weight: 0.15
    base: 11.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arc-technologies/arc-technologies-2026-06-20T172353.png
security:
- kind: domain-security
  name: Arc Domain Security
  slug: arc-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: arc-technologies
tags:
- Arc
- Treasury
- Cash Management
- Business Banking
- Yield
- Debt Capital
- Startups
- Global Treasury
- Finance
- Liquidity
website: https://www.joinarc.com/
---

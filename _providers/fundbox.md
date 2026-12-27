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
api_count: 1
apis:
- description: The Fundbox Partner API provides an API stack for platforms to embed white-labeled net payment terms, credit underwriting, and working capital financing directly within their B2B applications. The API
  name: Fundbox Partner API
  slug: fundbox-partner-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/fundbox/security/fundbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundbox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fundbox.com
- group: docs
  title: ''
  type: Documentation
  url: https://fundbox.com/partners/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/fundbox
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fundbox/
- group: company
  title: ''
  type: Blog
  url: https://fundbox.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://fundbox.com/partners/
- group: other
  title: ''
  type: X
  url: https://x.com/fundbox
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/fundbox/refs/heads/main/plans/fundbox-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/fundbox/refs/heads/main/rate-limits/fundbox-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/fundbox/refs/heads/main/finops/fundbox-finops.yml
created: 2026-06-13
description: Fundbox is an API-first embedded working capital platform that enables B2B sellers and platforms to offer net payment terms, credit underwriting, and working capital financing. Founded in 2013 and headquartered in Plano, TX, Fundbox has unlocked over $6 billion in capital for more than 170,000 small businesses. The platform provides a fully white-labeled, embedded lending API stack that allows B2B platforms to integrate credit decisioning, compliance, and servicing in two weeks or less.
finops:
- has_sources: false
  method: generated
  name: Fundbox Finops
  primary_unit: ''
  service_category: ''
  slug: fundbox-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fundbox.png
layout: provider
modified: '2026-06-13'
name: Fundbox
nav: Providers
network: true
overview: 'Fundbox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, B2B Credit, Embedded Finance, Net Terms, and Working Capital.


  Fundbox''s developer surface includes documentation, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: Fundbox Plans Pricing
  plan_count: 2
  slug: fundbox-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 2
  name: Fundbox Rate Limits
  slug: fundbox-rate-limits
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.51
  coverage:
    artifact_dirs: 10
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 10.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fundbox/fundbox-2026-06-20T181616.png
security:
- kind: domain-security
  name: Fundbox Domain Security
  slug: fundbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fundbox
tags:
- Fintech
- B2B Credit
- Embedded Finance
- Net Terms
- Working Capital
- Small Business
- Lending
- Credit Underwriting
website: https://fundbox.com
---

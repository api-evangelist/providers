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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/healthifyme/hosts/healthifyme-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthifyme-hosts.yml
- group: other
  href: https://artifacts.apis.io/healthifyme/vendors/healthifyme-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healthifyme-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.healthifyme.com/terms-of-use/
- group: other
  title: ''
  type: Leadership
  url: https://www.healthifyme.com/team/
- group: company
  title: ''
  type: Blog
  url: https://www.healthifyme.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HealthifyMe
- group: auth
  href: https://artifacts.apis.io/healthifyme/security/healthifyme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthifyme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.healthifyme.com/us/
created: '2026-12-03'
description: HealthifyMe is a nutrition and lifestyle tracking platform that leverages AI to provide personalized diet, workout, and wellness recommendations. Users can log meals via photo snap, receive AI‑generated meal plans, and access professional guidance from certified dietitians and fitness coaches. The service offers a premium HealthifyPro subscription with advanced coaching, integrates with CGM devices, and supports a community of millions seeking healthier habits worldwide.
image: https://static.healthifyme.com/tpng-images/random/original/fd4330f4-f4c0-42a0-8ab6-a2126d7d02f8.png
layout: provider
modified: '2026-12-03'
name: HealthifyMe
nav: Providers
network: true
overview: 'HealthifyMe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Nutrition, Health, Artificial Intelligence, and Fitness.


  HealthifyMe''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 7.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 6.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthifyme/healthifyme-2026-12-08T214052.png
security:
- kind: domain-security
  name: HealthifyMe Domain Security
  slug: healthifyme-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: healthifyme
tags:
- Company
- Nutrition
- Health
- Artificial Intelligence
- Fitness
- Lifestyle
website: https://www.healthifyme.com/us/
---

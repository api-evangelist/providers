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
api_count: 1
apis:
- description: Boxhub provides an API for managing container inventory and orders.
  name: Boxhub API
  slug: boxhub-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/boxhub/llms/boxhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boxhub-llms.txt
- group: other
  href: https://artifacts.apis.io/boxhub/hosts/boxhub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boxhub-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boxhub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boxhub.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://boxhub.com/blog
- group: auth
  href: https://artifacts.apis.io/boxhub/security/boxhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boxhub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boxhub.com
- group: commercial
  href: https://artifacts.apis.io/boxhub/terms/boxhub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boxhub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boxhub/privacy/boxhub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boxhub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boxhub/eligibility/boxhub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boxhub-eligibility.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://equityzen.com/company/boxhub
  reason: no-developer-program
  state: none
created: '2026-10-03'
description: Boxhub provides new and used shipping containers for individuals and businesses, offering a wide range of container types including standard, refrigerated, and specialty containers. With a focus on fast delivery, transparent pricing, and a 30‑day money‑back guarantee, Boxhub serves industries such as agriculture, construction, logistics, and hospitality, helping customers store, move, and ship goods efficiently.
image: https://d3fl8yhsmky5y6.cloudfront.net/boxhub.com/homepage/og-image.jpg
layout: provider
modified: '2026-10-03'
name: Boxhub
nav: Providers
network: true
overview: 'Boxhub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shipping, Containers, Logistics, and E-Commerce.


  Boxhub''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boxhub/boxhub-2026-11-03T122409.png
security:
- kind: domain-security
  name: Boxhub Domain Security
  slug: boxhub-domain-security
  summary_line: TLSv1.3 · DMARC
slug: boxhub
tags:
- Company
- Shipping
- Containers
- Logistics
- E-Commerce
website: https://boxhub.com
---

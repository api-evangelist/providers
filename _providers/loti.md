---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
- description: API documentation is provided via HTML pages but no machine-readable OpenAPI/GraphQL spec was found.
  name: Loti API
  slug: loti-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/loti/plans/loti-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loti-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/loti/llms/loti-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loti-llms.txt
- group: other
  href: https://artifacts.apis.io/loti/hosts/loti-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loti-hosts.yml
- group: other
  href: https://artifacts.apis.io/loti/vendors/loti-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loti-vendors.yml
- group: auth
  href: https://artifacts.apis.io/loti/security/loti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loti-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loti.com/
- group: docs
  title: ''
  type: Documentation
  url: https://loti.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://loti.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://loti.com/learn
- group: commercial
  title: ''
  type: Pricing
  url: https://loti.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loti.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loti.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://support.loti.com
coverage:
  checked: '2026-12-06'
  detail: Documentation pages are HTML with JavaScript rendering and no machine‑readable OpenAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://loti.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: Loti provides a comprehensive DIY claim management suite for homeowners affected by disasters, especially wildfires. Combining a large free recovery library, powerful claim technology, and licensed professional services, Loti helps users rebuild, replace, and move forward after loss. Founded by survivors and experts, the company offers tools, resources, and personalized support to navigate insurance claims and recovery processes.
image: https://static.showit.co/1200/gPdM7UUKwn2M8p8os2quIg/280499/loti_-_rebuilding_lives.png
layout: provider
modified: '2026-12-06'
name: Loti
nav: Providers
network: true
overview: 'Loti is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Disaster Recovery, Homeowners, Claims Management, and Technology.


  Loti''s developer surface includes documentation, API reference, getting-started guide, pricing, support, and 8 more developer resources.'
plans:
- name: Loti Plans Pricing
  plan_count: 4
  slug: loti-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 23.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loti/loti-2026-12-08T225336.png
security:
- kind: domain-security
  name: Loti Domain Security
  slug: loti-domain-security
  summary_line: TLSv1.3 · DMARC
slug: loti
tags:
- Insurance
- Disaster Recovery
- Homeowners
- Claims Management
- Technology
website: https://loti.com/
---

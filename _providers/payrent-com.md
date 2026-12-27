---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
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
- description: PayRent API documentation
  name: PayRent API
  slug: payrent-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/payrent-com/plans/payrent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payrent-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/payrent-com/llms/payrent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payrent-com-llms.txt
- group: other
  href: https://artifacts.apis.io/payrent-com/hosts/payrent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/payrent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/payrent-com/vendors/payrent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/payrent-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.payrent.com/terms-conditions-2022
- group: operate
  title: ''
  type: Support
  url: https://support.payrent.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.payrent.com/privacy-policy-2022
- group: commercial
  title: ''
  type: Pricing
  url: https://www.payrent.com/plans-and-pricing
- group: company
  title: ''
  type: Blog
  url: https://www.payrent.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.payrent.com/
- group: auth
  href: https://artifacts.apis.io/payrent-com/security/payrent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payrent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://payrent.com/
coverage:
  checked: '2026-11-20'
  detail: Developer portal provides HTML docs but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://developer.payrent.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PayRent provides an online platform that simplifies rent collection and payment for landlords and tenants. Their solution offers secure, fast digital payments, automatic reminders, and flexible scheduling, aiming to reduce late payments and streamline revenue management for property owners. The service includes features such as bank transfer and credit card processing, no hidden fees, and a quick setup process, positioning itself as an easy-to-use property management software.
layout: provider
modified: '2026-11-20'
name: PayRent
nav: Providers
network: true
overview: 'PayRent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Property Management, Payments, Software-as-a-Service, and Real Estate.


  PayRent''s developer surface includes support, pricing, engineering blog, documentation, and 8 more developer resources.'
plans:
- name: PayRent Plans Pricing
  plan_count: 3
  slug: payrent-com-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 19.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PayRent Domain Security
  slug: payrent-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: payrent-com
tags:
- Company
- Property Management
- Payments
- Software-as-a-Service
- Real Estate
- Fintech
website: https://payrent.com/
---

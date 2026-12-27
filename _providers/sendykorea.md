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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SendyX (dx.sendy.ai), Sendy's all-in-one transport management system, states in its FAQ that it connects to existing ERP, WMS and OMS systems through API integration covering transport requests, freig
  name: SendyX TMS Integration API
  slug: sendyx-tms-integration-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sendykorea/plans/sendykorea-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendykorea-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sendykorea/llms/sendykorea-sendyx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendykorea-sendyx-llms.txt
- group: agent
  href: https://artifacts.apis.io/sendykorea/llms/sendykorea-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendykorea-llms.txt
- group: agent
  href: https://artifacts.apis.io/sendykorea/llms/sendykorea-driver-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendykorea-driver-llms.txt
- group: other
  href: https://artifacts.apis.io/sendykorea/hosts/sendykorea-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sendykorea-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://sendy.ai
- group: auth
  href: https://artifacts.apis.io/sendykorea/security/sendykorea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendykorea-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://sendy.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://sendy.ai/newsroom
- group: operate
  title: ''
  type: Support
  url: https://sendy.ai/고객센터
- group: commercial
  title: ''
  type: Pricing
  url: https://sendy.ai/비용안내
- group: start
  title: ''
  type: SignUp
  url: https://sendy.ai/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sendy.ai/policy/terms/sender/service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sendy.ai/policy/terms/sender/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sendyai/
coverage:
  checked: '2026-12-24'
  detail: SendyX's FAQ (dx.sendy.ai/faq) says ERP/WMS/OMS integration is available by API for transport requests, freight cost, dispatch and status, but no reference or contract is public on sendy.ai, dx.sendy.ai or driver.sendy.ai, and access is routed through the enterprise inquiry form.
  evidence:
  - status: 200
    url: https://dx.sendy.ai/faq
  - status: 200
    url: https://dx.sendy.ai/enterprise-form-guest
  - status: 200
    url: https://sendy.ai/sitemap.xml
  reason: sales-gate
  state: gated
created: '2026-12-21'
description: Sendy (센디, legal entity 주식회사 센디, Busan, South Korea) operates an AI-driven freight and truck-transport platform. Through its app and website shippers book 1-ton trucks (용달), mini-truck deliveries, small and packing moves, scheduled transport and second-hand item delivery, with AI-calculated upfront pricing, flexible payment and live shipment tracking. It also runs Sendy Driver, an app for freight drivers, and SendyX, an all-in-one transport management system (TMS) with AI dispatch and fleet monitoring for businesses.
image: https://sendy.ai/image/sendy-logo-schema.png
layout: provider
modified: '2026-12-24'
name: Sendy
nav: Providers
network: true
overview: 'Sendy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Freight, Trucking, and Transportation.


  Sendy''s developer surface includes engineering blog, support, pricing, signup flow, and 11 more developer resources.'
plans:
- name: Sendy Plans Pricing
  plan_count: 5
  slug: sendykorea-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Sendy Rate Limits
  slug: sendykorea-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 24.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.84
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sendy Domain Security
  slug: sendykorea-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sendykorea
tags:
- Company
- Logistics
- Freight
- Trucking
- Transportation
- Moving
- South Korea
- Artificial Intelligence
website: https://sendy.ai
---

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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Outbound webhook that Ko-fi HTTP POSTs to a URL you configure whenever a payment happens on your Ko-fi page. The single POST body is form-encoded with a "data" field containing a JSON payload; a "type
  name: Ko-fi Webhook
  slug: ko-fi-webhook
artifact_total: 7
asyncapis:
- description: 'AsyncAPI 2.6 description of Ko-fi''s **only** documented developer surface: an **outbound payment webhook**. Ko-fi does **not** publish a public REST API. There is no request/response endpoint to read,'
  name: Ko-fi Payment Webhook (Outbound HTTP POST)
  slug: ko-fi-asyncapi
common:
- group: design
  href: https://artifacts.apis.io/ko-fi/rules/ko-fi-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ko-fi-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/ko-fi/well-known/ko-fi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ko-fi-well-known.yml
- group: other
  href: https://artifacts.apis.io/ko-fi/hosts/ko-fi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ko-fi-hosts.yml
- group: build
  href: https://artifacts.apis.io/ko-fi/integrations/ko-fi-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ko-fi-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ko-fi/vendors/ko-fi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ko-fi-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.ko-fi.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://ko-fi.com/pricing
- group: start
  title: ''
  type: Login
  url: https://ko-fi.com/account/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ko-fi
- group: auth
  href: https://artifacts.apis.io/ko-fi/security/ko-fi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ko-fi-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ko-fi
- group: company
  title: ''
  type: Website
  url: https://ko-fi.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.ko-fi.com/hc/en-us/articles/360004162298-Does-Ko-fi-have-an-API-or-webhook
- group: commercial
  href: https://artifacts.apis.io/ko-fi/plans/ko-fi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ko-fi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ko-fi/rate-limits/ko-fi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ko-fi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ko-fi/finops/ko-fi-finops.yml
  title: ''
  type: FinOps
  url: finops/ko-fi-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.ko-fi.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ko-fi.com/home/tandcs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ko-fi.com/home/privacy
coverage:
  checked: '2026-12-10'
  detail: Documentation is publicly accessible but provides no machine‑readable contract such as OpenAPI or AsyncAPI.
  evidence:
  - status: 200
    url: https://help.ko-fi.com/hc/en-us/articles/360004162298-Does-Ko-fi-have-an-API-or-webhook
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-05'
description: 'Ko-fi is a creator monetization platform where fans support creators through one-off tips ("buy me a coffee"), recurring memberships, digital and physical shop products, and paid commissions. Ko-fi charges 0% platform fee on tips and donations. Its developer surface is intentionally narrow and integration-only: Ko-fi does not publish a public REST API. Instead it offers an outbound WEBHOOK that HTTP POSTs payment notifications (donations, subscription / membership payments, shop orders, and commissions) to a URL you configure on your Ko-fi webhooks page. Each POST is application/x-www-form-urlencoded with a single "data" field carrying a JSON payload, and includes a verification_token so you can confirm the request originated from Ko-fi. The webhook is one-way (Ko-fi to your endpoint) and fires only when a payment happens - there is no request/response API to read, create, or manage donations, members, or orders.'
finops:
- has_sources: true
  method: generated
  name: Ko-fi Finops
  primary_unit: ''
  service_category: Creator Monetization and Payments
  slug: ko-fi-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ko-fi.png
layout: provider
modified: '2026-07-05'
name: Ko-fi
nav: Providers
network: true
overview: 'Ko-fi is listed with 1 API on the [APIs.io](https://apis.io/) network: Webhook. Tagged areas include Creator Economy, Donations, Tips, Membership, and Shop.


  The Ko-fi catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ko-fi''s developer surface includes support, pricing, documentation, engineering blog, and 15 more developer resources.'
plans:
- name: Ko-fi Plans Pricing
  plan_count: 2
  slug: ko-fi-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Ko-fi Rate Limits
  slug: ko-fi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Ko-fi — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: ko-fi-asyncapi-spectral-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 19.5
      score: 14.9
      weight: 0.15
    base: 31.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.51
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.8
    catalog_earned_first_party: 0.0
    catalog_gap: 75.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 11.4
    contract_quality: 40.6
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 30.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ko-fi/ko-fi-2026-07-25T224019.png
security:
- kind: domain-security
  name: Ko-fi Domain Security
  slug: ko-fi-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: ko-fi
tags:
- Creator Economy
- Donations
- Tips
- Membership
- Shop
- Payments
- Webhook
- Creator Monetization
website: https://ko-fi.com
---

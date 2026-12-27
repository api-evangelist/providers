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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/trepo/plans/trepo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trepo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/trepo/hosts/trepo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trepo-hosts.yml
- group: other
  href: https://artifacts.apis.io/trepo/vendors/trepo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trepo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trepo/security/trepo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trepo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hellotrepo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hellotrepo.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hellotrepo.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://hellotrepo.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://hellotrepo.com/food-club/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trepoai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/trepoai
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://hellotrepo.com/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hellotrepo.com/privacy/
coverage:
  checked: '2026-12-24'
  detail: Trepo sells a consumer kitchen device and iOS app; hellotrepo.com links no developer docs, API reference or SDK, its pages and legal terms describe only the consumer service, and no OpenAPI, GraphQL or MCP surface answered on hellotrepo.com or api.hellotrepo.com.
  evidence:
  - status: 200
    url: https://hellotrepo.com/
  - status: 200
    url: https://hellotrepo.com/how-it-works/
  - status: 200
    url: https://hellotrepo.com/contact/
  - status: 200
    url: https://hellotrepo.com/terms/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Trepo (Trepodotai, Inc.) is a Y Combinator-backed consumer company building the Trepo Kitchen Assistant, a $99 countertop device with a downward-facing camera, push-to-talk microphone and dial, paired with an iPhone/iPad app that tracks kitchen inventory from scanned receipts and photos, saves recipes from social media and websites, and keeps shared household grocery lists. Its Food Club membership adds cross-store grocery price comparison, one-cart checkout and free delivery. Trepo publishes no public developer API.
image: https://hellotrepo.com/assets/meta/kitchen-assistant-share.png
layout: provider
modified: '2026-12-24'
name: Trepo
nav: Providers
network: true
overview: 'Trepo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Hardware, Kitchen, Food, and Groceries.


  Trepo''s developer surface includes support, pricing, and 11 more developer resources.'
plans:
- name: Trepo Plans Pricing
  plan_count: 2
  slug: trepo-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trepo Domain Security
  slug: trepo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: trepo
tags:
- Company
- Consumer Hardware
- Kitchen
- Food
- Groceries
- Recipes
- Smart Home
- Y Combinator
website: https://hellotrepo.com/
---

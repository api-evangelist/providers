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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/trynearby/plans/trynearby-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trynearby-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/trynearby/llms/trynearby-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trynearby-llms.txt
- group: other
  href: https://artifacts.apis.io/trynearby/hosts/trynearby-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trynearby-hosts.yml
- group: build
  href: https://artifacts.apis.io/trynearby/integrations/trynearby-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trynearby-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trynearby/vendors/trynearby-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trynearby-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trynearby/security/trynearby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trynearby-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trynearby.com
- group: commercial
  title: ''
  type: Pricing
  url: https://trynearby.com/showcase
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trynearby.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trynearby.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://trynearby.com/signup
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://trynearby.com/privacy
coverage:
  checked: '2026-12-24'
  detail: TryNearby's JavaScript-rendered site and its own llms.txt describe a managed restaurant creator-marketing service with no developer docs, API reference or published contract; its Terms say it only consumes the TikTok and Instagram/Meta APIs.
  evidence:
  - status: 200
    url: https://trynearby.com/llms.txt
  - status: 200
    url: https://trynearby.com/terms
  - status: 200
    url: https://trynearby.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: TryNearby is a Y Combinator-backed creator marketing platform for local restaurants. It matches restaurants with local food creators who visit, film and post short videos on TikTok and Instagram, handles matching, booking and follow-up, and gives owners a dashboard tracking every video and its stats. Creators apply through a separate portal to book visits and submit content. TryNearby publishes no public developer API; it consumes the TikTok developer platform and Instagram/Meta Graph API to connect creator accounts.
image: https://trynearby.com/og-image.png
layout: provider
modified: '2026-12-24'
name: TryNearby
nav: Providers
network: true
overview: 'TryNearby is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creator Marketing, Influencer Marketing, Restaurant, and Local Business.


  TryNearby''s developer surface includes pricing, signup flow, and 10 more developer resources.'
plans:
- name: TryNearby Plans Pricing
  plan_count: 1
  slug: trynearby-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 16.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TryNearby Domain Security
  slug: trynearby-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: trynearby
tags:
- Company
- Creator Marketing
- Influencer Marketing
- Restaurant
- Local Business
- Social Media
- Marketing
website: https://trynearby.com
---

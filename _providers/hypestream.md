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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/hypestream/plans/hypestream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hypestream-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hypestream/llms/hypestream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hypestream-llms.txt
- group: other
  href: https://artifacts.apis.io/hypestream/hosts/hypestream-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hypestream-hosts.yml
- group: build
  href: https://artifacts.apis.io/hypestream/integrations/hypestream-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hypestream-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hypestream/vendors/hypestream-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hypestream-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hypestream/security/hypestream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypestream-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hypestream.io/
- group: company
  title: ''
  type: Blog
  url: https://www.hypestream.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.hypestream.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hypestream.io/docs/get-started
- group: start
  title: ''
  type: Login
  url: https://app.hypestream.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hypestream.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hypestream.io/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hypestream.io/legal/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.hypestream.io/contact
coverage:
  checked: '2026-12-09'
  detail: HypeStream ships a desktop app for Whatnot sellers documented only as end-user product docs; its backend at api.hypestream.io is private (root returns a JSON 404) and no API reference, OpenAPI, MCP or SDK is published.
  evidence:
  - status: 200
    url: https://www.hypestream.io/docs
  - status: 200
    url: https://www.hypestream.io/llms.txt
  - status: 404
    url: https://api.hypestream.io/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: 'HypeStream is an all-in-one desktop app (macOS and Windows) for live sellers on the Whatnot marketplace: an AI inbox that answers buyers in the seller''s voice, refunds, returns and replacements without opening Whatnot, review recovery and review requests, customer breakdowns with win-back messages, automatic HD recording of shows with AI-picked clips, and posting clips to YouTube, Instagram and TikTok. Enterprise adds campaigns, label printing and SKU-level reporting. HypeStream is a brand of Metafi Pte. Ltd. (Singapore) and is backed by Y Combinator. It publishes no public developer API.'
image: https://www.hypestream.io/hype-stream.png
layout: provider
modified: '2026-12-09'
name: HypeStream
nav: Providers
network: true
overview: 'HypeStream is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Live Commerce, Whatnot, Customer Service, Video Clipping, and Social Media Posting.


  HypeStream''s developer surface includes engineering blog, documentation, getting-started guide, pricing, support, and 10 more developer resources.'
plans:
- name: HypeStream Plans Pricing
  plan_count: 7
  slug: hypestream-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: HypeStream Rate Limits
  slug: hypestream-rate-limits
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 23.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 22.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HypeStream Domain Security
  slug: hypestream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hypestream
tags:
- Live Commerce
- Whatnot
- Customer Service
- Video Clipping
- Social Media Posting
- Seller Tools
- Desktop Application
website: https://www.hypestream.io/
---

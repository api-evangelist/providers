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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/shoelace/security/shoelace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shoelace-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/shoelace/llms/shoelace-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shoelace-llms.txt
- group: company
  title: ''
  type: Website
  url: https://shoelace.com
- group: company
  title: ''
  type: About
  url: https://shoelace.com/about
- group: company
  title: ''
  type: Blog
  url: https://shoelace.com/journal
- group: other
  title: ''
  type: CaseStudies
  url: https://shoelace.com/work
- group: operate
  title: ''
  type: Contact
  url: https://shoelace.com/contact
- group: other
  title: ''
  type: Resources
  url: https://shoelace.com/library
- group: other
  title: ''
  type: Glossary
  url: https://shoelace.com/library/glossary
coverage:
  checked: '2026-08-12'
  detail: Shoelace sells managed paid-media and retention campaign work, not software — its own llms.txt enumerates fifteen marketing pages and no developer surface, api./docs./developer.shoelace.com do not resolve, and the only OpenAPI reachable on the domain (https://shoelace.com/api/openapi.json) is the Base44 App Management API belonging to the platform the marketing site is built on.
  evidence:
  - status: 200
    url: https://shoelace.com/llms.txt
  - status: 200
    url: https://shoelace.com/api/openapi.json
  - status: 404
    url: https://shoelace.com/.well-known/agent-card.json
  - status: 0
    url: https://developer.shoelace.com
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Shoelace is an omni-channel growth marketing agency for direct-to-consumer (DTC) and e-commerce brands, founded in 2015 and trusted by 300+ brands. The team plans, creates, and optimizes paid acquisition across Meta, Google, TikTok and YouTube alongside email and SMS retention, performance creative, UGC, and in-house photo and video production. Shoelace operates as a managed growth partner delivering marketing services — it sells campaign management, not software, and publishes no developer API, SDK, webhook surface, or developer portal. This API Evangelist profile tracks the company as a 500 Global portfolio lead and captures its public web presence, its published llms.txt, and its domain-security posture.
image: https://media.base44.com/images/public/6a554b6210f2878725464b3e/f71197d73_logo.png
layout: provider
modified: '2026-08-12'
name: Shoelace
nav: Providers
network: true
overview: 'Shoelace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Growth Marketing, Direct to Consumer, and E-Commerce.


  Shoelace''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.45
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shoelace/shoelace-2026-09-02T155311.png
security:
- kind: domain-security
  name: Shoelace Domain Security
  slug: shoelace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shoelace
tags:
- Company
- Marketing
- Growth Marketing
- Direct to Consumer
- E-Commerce
- Advertising
- Paid Media
- Email Marketing
- Agency
website: https://shoelace.com
---

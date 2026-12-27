---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/vendra/llms/vendra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vendra-llms.txt
- group: other
  href: https://artifacts.apis.io/vendra/hosts/vendra-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vendra-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vendra/security/vendra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vendra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vendra.io/
- group: company
  title: ''
  type: Blog
  url: https://vendra.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vendra.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vendra.io/terms
- group: start
  title: ''
  type: Login
  url: https://app.vendra.io/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@VendraUSA/videos
- group: company
  title: ''
  type: Twitter
  url: https://x.com/vendraUSA
coverage:
  checked: '2026-12-24'
  detail: Vendra is a managed manufacturing-sourcing service whose site (vendra.io, llms.txt and sitemap) lists only service, customer, blog and legal pages, with no developer docs, API reference or published contract; customers work through the app.vendra.io web console.
  evidence:
  - status: 200
    url: https://vendra.io/
  - status: 200
    url: https://vendra.io/llms.txt
  - status: 200
    url: https://vendra.io/sitemap.xml
  - status: 404
    url: https://vendra.io/docs
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Vendra, Inc. is a San Francisco-based, Y Combinator-backed supply-chain platform for U.S. hardware companies. It connects engineers and supply-chain teams with vetted American manufacturers for CNC machining, 3D printing, sheet metal fabrication and injection molding, returning quotes in under 24 hours and managing production through delivery with traceability on every part. Vendra is ITAR registered, runs on AWS GovCloud for controlled data, and serves aerospace, defense, space, robotics and energy programs. It publishes no public API or developer program; customers work through its web app.
image: https://vendra.io/opengraph-usa.png
layout: provider
modified: '2026-12-24'
name: Vendra
nav: Providers
network: true
overview: 'Vendra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Supply Chain, Procurement, and Hardware.


  Vendra''s developer surface includes engineering blog, YouTube channel, and 8 more developer resources.'
plans:
- name: Vendra Plans Pricing
  plan_count: 0
  slug: vendra-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Vendra Rate Limits
  slug: vendra-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.88
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vendra Domain Security
  slug: vendra-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: vendra
tags:
- Company
- Manufacturing
- Supply Chain
- Procurement
- Hardware
- Aerospace
- Defense
- CNC Machining
- 3D Printing
website: https://vendra.io/
---

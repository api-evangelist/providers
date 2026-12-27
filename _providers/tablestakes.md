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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/tablestakes/hosts/tablestakes-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tablestakes-hosts.yml
- group: other
  href: https://artifacts.apis.io/tablestakes/vendors/tablestakes-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tablestakes-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tablestakes/security/tablestakes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tablestakes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tablestakes.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tablestakes.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tablestakes.com/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tablestakes.com/privacy
- group: other
  title: ''
  type: AgeAssurance
  url: https://tablestakes.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://tablestakes.com/privacy
coverage:
  checked: '2026-12-24'
  detail: TableStakes ships only an iOS app; tablestakes.com lists just home, a launch-night page, privacy and terms, and dashboard.tablestakes.com is an internal team console behind Google sign-in whose /api/mcp answers 401 and is documented nowhere.
  evidence:
  - status: 200
    url: https://tablestakes.com/sitemap.xml
  - status: 404
    url: https://tablestakes.com/llms.txt
  - status: 200
    url: https://dashboard.tablestakes.com/
  - status: 401
    url: https://dashboard.tablestakes.com/api/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: TableStakes, operated by Table Labs, Inc. (Brooklyn, NY), is a consumer iOS app for playing backgammon and chess with friends, for fun or for real money where permitted, with group ladders, tournaments, an AI coach and short courses, and Apple Pay cash-outs. It is backed by Union Square Ventures. The company publishes no public API, SDK, webhooks or developer documentation; its only other host is an internal team dashboard behind Google sign-in.
image: https://tablestakes.com/opengraph-image?02486f359ed0f219
layout: provider
modified: '2026-12-24'
name: TableStakes
nav: Providers
network: true
overview: TableStakes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Backgammon, Chess, and Consumer.
random_paper: 11
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.06
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TableStakes Domain Security
  slug: tablestakes-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tablestakes
tags:
- Company
- Games
- Backgammon
- Chess
- Consumer
- Mobile App
- Real Money Gaming
website: https://tablestakes.com/
---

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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: deployed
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free ammo search engine and price tracker API (no public machine-readable contract).
  name: IronScout API
  slug: api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ironscout-ai/llms/ironscout-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ironscout-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/ironscout-ai/well-known/ironscout-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ironscout-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ironscout-ai/hosts/ironscout-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ironscout-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ironscout-ai/vendors/ironscout-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ironscout-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.ironscout.ai/help
- group: start
  title: ''
  type: Login
  url: https://app.ironscout.ai/auth/signin
- group: company
  title: ''
  type: Blog
  url: https://www.ironscout.ai/learn/blog
- group: auth
  href: https://artifacts.apis.io/ironscout-ai/security/ironscout-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironscout-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ironscout.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ironscout.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ironscout.ai/privacy
- group: operate
  title: ''
  type: Help
  url: https://www.ironscout.ai/contact?source=www-home-footer
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ironscout.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.ironscout.ai/.well-known/agent-skills/index.json
coverage:
  detail: Provider docs are JavaScript‑rendered signup pages with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://app.ironscout.ai/auth/signup
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: Free ammo search engine and price tracker. It compares the same product across tracked online retailers, keeps each product's price history, and emails you when a price meets a rule you set. It does not sell ammunition or rate deals.
image: https://www.ironscout.ai/og/default.png
layout: provider
modified: '2026-11-12'
name: IronScout
nav: Providers
network: true
overview: 'IronScout is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ammo, Price-Tracker, Search Engines, and Firearms.


  IronScout''s developer surface includes support, engineering blog, and 12 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.04
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 15.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ironscout-ai/ironscout-ai-2026-12-08T221317.png
security:
- kind: domain-security
  name: IronScout Domain Security
  slug: ironscout-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ironscout-ai
tags:
- Company
- Ammo
- Price-Tracker
- Search Engines
- Firearms
website: https://www.ironscout.ai/
---

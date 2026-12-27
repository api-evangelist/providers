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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Orbilo provides API endpoints for checking AI agent access, UCP and WebMCP compliance.
  name: Orbilo API
  slug: orbilo-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/orbilo-co/plans/orbilo-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orbilo-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/orbilo-co/llms/orbilo-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbilo-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/orbilo-co/well-known/orbilo-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orbilo-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/orbilo-co/hosts/orbilo-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbilo-co-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://orbilo.co/webmcp/playground
- group: start
  title: ''
  type: Login
  url: https://orbilo.co/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://orbilo.co/changelog
- group: auth
  href: https://artifacts.apis.io/orbilo-co/security/orbilo-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbilo-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbilo.co/
- group: docs
  title: ''
  type: Documentation
  url: https://orbilo.co/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://orbilo.co/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orbilo.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orbilo.co/terms
- group: company
  title: ''
  type: Blog
  url: https://orbilo.co/blog
coverage:
  checked: '2026-11-20'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://orbilo.co/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: Orbilo provides a free and paid service that checks whether AI assistants like ChatGPT, Claude, Google, and others can access, read, and act on a website. It offers Universal Commerce Protocol (UCP) and WebMCP compliance checks, daily monitoring, alerts, and tools to help site owners fix gaps. The platform supports multiple industries including e‑commerce, SaaS, travel, publishing, and marketplaces, offering both a free tier for a single site and paid plans for teams.
image: https://orbilo.co/og/title.png?eyebrow=Orbilo&subtitle=One%20check%20grades%20your%20site%20across%20UCP%2C%20WebMCP%20and%20the%20bot%20rules%20that%20decide%20whether%20an%20assistant%20gets%20in%20at%20all%2C%20with%20a%20fix%20for%20every%20gap.%20Free%2C%20and%20one%20site%20monitored%20free%20forever.&title=Can%20AI%20assistants%20actually%20use%20your%20site%3F&signature=49d7f768b7df6560d0162cd32279c6aeff4a3b7590987e87b7fb21fef1adfb75
layout: provider
modified: '2026-11-20'
name: Orbilo
nav: Providers
network: true
overview: 'Orbilo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Monitoring, Commerce, WebMCP, and Universal Commerce Protocol.


  Orbilo''s developer surface includes sandbox, changelog, documentation, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Orbilo Plans Pricing
  plan_count: 3
  slug: orbilo-co-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 24.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.9
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 23.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orbilo Domain Security
  slug: orbilo-co-domain-security
  summary_line: TLSv1.3 · DMARC
slug: orbilo-co
tags:
- Artificial Intelligence
- Monitoring
- Commerce
- WebMCP
- Universal Commerce Protocol
website: https://orbilo.co/
---

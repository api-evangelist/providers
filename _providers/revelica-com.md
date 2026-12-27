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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Work with your team's product context in Revelica, in the agent you already use, and with the tools your team already has.
  name: Revelica API
  slug: revelica-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/revelica-com/llms/revelica-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revelica-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/revelica-com/well-known/revelica-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revelica-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/revelica-com/hosts/revelica-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/revelica-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/revelica-com/vendors/revelica-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/revelica-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revelica.com/terms
- group: operate
  title: ''
  type: Support
  url: https://revelica.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revelica.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://revelica.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/revelica
- group: operate
  title: ''
  type: ChangeLog
  url: https://revelica.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://revelica.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://revelica.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://dev.revelica.com/
- group: auth
  href: https://artifacts.apis.io/revelica-com/security/revelica-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revelica-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revelica.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.revelica.com/openapi.json
  - status: 401
    url: https://api.revelica.com/mcp
  - status: 401
    url: https://dev.revelica.com/mcp
  - status: 200
    url: https://revelica.com/
  reason: partner-login
  state: gated
created: '2026-11-23'
description: Revelica is a product‑agent platform that helps teams discover, research, and validate market opportunities using AI‑driven playbooks. It offers tools for competitive analysis, interview snapshots, story mapping, and canvas collaboration, integrating with Slack, Notion, Linear, GitHub, and major AI assistants like Claude and ChatGPT. Users can run end‑to‑end product discovery workflows, capture evidence, and generate actionable insights to drive OKRs. The service provides a free 14‑day trial without a credit card and targets product teams seeking data‑backed decision making.
image: https://revelica.com/og/launch.png
layout: provider
modified: '2026-11-23'
name: Revelica
nav: Providers
network: true
overview: 'Revelica is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Product Discovery, Collaboration, Market Research, and Playbooks.


  Revelica''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Revelica Domain Security
  slug: revelica-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revelica-com
tags:
- Artificial Intelligence
- Product Discovery
- Collaboration
- Market Research
- Playbooks
website: https://revelica.com/
---

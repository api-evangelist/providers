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
  href: https://artifacts.apis.io/redbean/hosts/redbean-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/redbean-hosts.yml
- group: other
  href: https://artifacts.apis.io/redbean/vendors/redbean-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/redbean-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.redbean.ai/
- group: auth
  href: https://artifacts.apis.io/redbean/security/redbean-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redbean-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.redbean.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redbean.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redbean.ai/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:help@redbean.ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.redbean.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: Redbean is a consumer iOS/Android character-simulation game from Tinai Pte. Ltd.; www.redbean.ai links only app-store downloads, a blog, a character gallery and legal pages, robots.txt disallows /api/ as an internal app path, and /docs, /developers, /openapi.json and /llms.txt all 404.
  evidence:
  - status: 200
    url: https://www.redbean.ai/
  - status: 404
    url: https://www.redbean.ai/docs
  - status: 404
    url: https://www.redbean.ai/developers
  - status: 404
    url: https://www.redbean.ai/openapi.json
  - status: 404
    url: https://www.redbean.ai/llms.txt
  - status: 200
    url: https://www.redbean.ai/robots.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Redbean is a mobile life-simulation and AI game-making app from Tinai Pte. Ltd., backed by Y Combinator. Players create original characters (OCs) with a name, backstory, personality traits and memory, then watch them live, react and make friends in an AI-driven town populated by context-aware NPCs, and share and remix characters with a community. Redbean ships as an iOS and Android app with a public character gallery on the web; it publishes no public developer API, SDK or MCP server.
image: https://www.redbean.ai/landing/og.jpg
layout: provider
modified: '2026-12-23'
name: Redbean
nav: Providers
network: true
overview: 'Redbean is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Games, Artificial Intelligence, Mobile App, and Characters.


  Redbean''s developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Redbean Domain Security
  slug: redbean-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: redbean
tags:
- Company
- Games
- Artificial Intelligence
- Mobile App
- Characters
- Consumer
- Social
website: https://www.redbean.ai/
---

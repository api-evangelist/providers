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
    mcp_registry_listing: hosted
    mcp_server: documented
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
- description: Native PowerPoint reports and locked-template fill. API key required to generate.
  name: Slide Deck API
  slug: slide-deck-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/slide-deck-io/plans/slide-deck-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slide-deck-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/slide-deck-io/llms/slide-deck-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slide-deck-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/slide-deck-io/mcp/slide-deck-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/slide-deck-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/slide-deck-io/well-known/slide-deck-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slide-deck-io-security.txt
- group: agent
  href: https://artifacts.apis.io/slide-deck-io/well-known/slide-deck-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slide-deck-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/slide-deck-io/hosts/slide-deck-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slide-deck-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/slide-deck-io/vendors/slide-deck-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slide-deck-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://slide-deck.io/login
- group: auth
  href: https://artifacts.apis.io/slide-deck-io/security/slide-deck-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/slide-deck-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/slide-deck-io/security/slide-deck-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slide-deck-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slide-deck.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slide-deck.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slide-deck.io/terms
- group: company
  title: ''
  type: Blog
  url: https://slide-deck.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://slide-deck.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://slide-deck.io/support
- group: operate
  title: ''
  type: Status
  url: https://slide-deck.io/status
- group: auth
  title: ''
  type: Security
  url: https://slide-deck.io/security
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract discovered despite public documentation pages.
  evidence:
  - status: 0
    url: https://api.slide-deck.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Slide Deck.io is an AI‑powered PowerPoint generation service operated by Morton Technology Consulting, LLC. It lets users upload source files such as PowerPoint decks, spreadsheets, PDFs or notes, and generates editable native .pptx presentations. The platform offers a free tier with limited slides and watermark, as well as Solo and Business paid plans with higher limits, no watermark, and team collaboration features. It integrates with tools like Jira, GitHub, Notion, Asana, Linear and ClickUp for automated report generation.
image: https://slide-deck.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at slide-deck.io requiring an API key.
  name: Slide Deck.io MCP Server
  slug: slide-deck-io-mcp-yml
modified: '2026-11-24'
name: Slide Deck.io
nav: Providers
network: true
overview: 'Slide Deck.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Presentation, Automation, Software-as-a-Service, and PowerPoint.


  Slide Deck.io''s developer surface includes engineering blog, pricing, support, status page, and 14 more developer resources.'
plans:
- name: Slide Deck.io Plans Pricing
  plan_count: 4
  slug: slide-deck-io-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 22.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.43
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
    developer_ergonomics: 7.0
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Slide Deck.io Domain Security
  slug: slide-deck-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Slide Deck.io Vulnerability Disclosure
  slug: slide-deck-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: slide-deck-io
tags:
- Artificial Intelligence
- Presentation
- Automation
- Software-as-a-Service
- PowerPoint
- Company
website: https://slide-deck.io/
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for LinkMCP enabling AI assistants to access LinkedIn data. Documentation at https://app.linkmcp.io/api/v1/
  name: LinkMCP API
  slug: linkmcp-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/linkmcp-io/rate-limits/linkmcp-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/linkmcp-io-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/linkmcp-io/llms/linkmcp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linkmcp-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/linkmcp-io/well-known/linkmcp-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linkmcp-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/linkmcp-io/hosts/linkmcp-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linkmcp-io-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://app.linkmcp.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://linkmcp.io/changelog
- group: auth
  href: https://artifacts.apis.io/linkmcp-io/security/linkmcp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkmcp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkmcp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://linkmcp.io/guides
- group: docs
  title: ''
  type: APIReference
  url: https://app.linkmcp.io/api/v1/
- group: start
  title: ''
  type: GettingStarted
  url: https://linkmcp.io/guides/how-to-connect-claude-to-linkedin
- group: operate
  title: ''
  type: Support
  url: https://linkmcp.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linkmcp.io/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linkmcp.io/legal/TOS-STD.pdf
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://linkmcp.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://linkmcp.io/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://app.linkmcp.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://app.linkmcp.io/.well-known/skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.linkmcp.io/api/mcp
  - status: 200
    url: https://linkmcp.io/
  reason: partner-login
  state: gated
created: '2026-11-17'
description: LinkMCP provides a hosted LinkedIn MCP server that enables AI assistants like Claude, ChatGPT, and Cursor to access LinkedIn data. Users can connect their LinkedIn accounts and use AI to search people, read profiles, retrieve messages, and find work emails directly within AI workflows. The service offers use‑case guides, safety features, pricing plans, and a free 7‑day trial, targeting sales, recruiting, and market research professionals.
image: https://linkmcp.io/og-image.png
layout: provider
modified: '2026-11-17'
name: LinkMCP
nav: Providers
network: true
overview: 'LinkMCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, LinkedIn, MCP, Software-as-a-Service, and Automation.


  LinkMCP''s developer surface includes changelog, documentation, API reference, getting-started guide, support, and 13 more developer resources.'
random_paper: 11
rate_limits:
- limit_count: 21
  name: LinkMCP Rate Limits
  slug: linkmcp-io-rate-limits
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 25.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 35.3
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.5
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
screenshot: https://apis.io/screenshots/linkmcp-io/linkmcp-io-2026-12-08T224838.png
security:
- kind: domain-security
  name: LinkMCP Domain Security
  slug: linkmcp-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linkmcp-io
tags:
- Artificial Intelligence
- LinkedIn
- MCP
- Software-as-a-Service
- Automation
website: https://linkmcp.io/
---

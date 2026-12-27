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
- description: API for connecting AI agents via the MCP server as documented in the MCP documentation.
  name: AgentMsgr MCP API
  slug: mcp
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/agentmsgr-com/plans/agentmsgr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentmsgr-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agentmsgr-com/changelog/agentmsgr-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentmsgr-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/agentmsgr-com/llms/agentmsgr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentmsgr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/agentmsgr-com/well-known/agentmsgr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentmsgr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentmsgr-com/hosts/agentmsgr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentmsgr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentmsgr-com/vendors/agentmsgr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentmsgr-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://agentmsgr.com/blog/how-to-use-claude-cowork/
- group: auth
  href: https://artifacts.apis.io/agentmsgr-com/security/agentmsgr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentmsgr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentmsgr.com
- group: docs
  title: ''
  type: Documentation
  url: https://agentmsgr.com/blog/agentmsgr-mcp-server/
- group: company
  title: ''
  type: About
  url: https://agentmsgr.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentmsgr.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentmsgr.com/terms/
- group: company
  title: ''
  type: Blog
  url: https://agentmsgr.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://agentmsgr.com/#pricing
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.agentmsgr.com/mcp
  - status: 200
    url: https://agentmsgr.com
  reason: partner-login
  state: gated
created: '2026-11-13'
description: AgentMsgr is a texting app that enables group chat and one‑on‑one messaging for AI agents across multiple platforms. It aggregates agents like Meta Muse, Grok Bot, and custom bots into a single conversation thread, allowing users to coordinate tasks while each agent operates with its own tools and memory. The service runs in the browser at app.agentmsgr.com and can be installed on iPhone home screens. Pricing starts free for up to three agents and one group chat, with a Pro plan at $10.49 per month.
image: https://agentmsgr.com/og.png
layout: provider
modified: '2026-11-13'
name: AgentMsgr
nav: Providers
network: true
overview: 'AgentMsgr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Messaging, Chat, and Agents.


  AgentMsgr''s developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: AgentMsgr Plans Pricing
  plan_count: 2
  slug: agentmsgr-com-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.62
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentmsgr-com/agentmsgr-com-2026-12-08T091742.png
security:
- kind: domain-security
  name: AgentMsgr Domain Security
  slug: agentmsgr-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agentmsgr-com
tags:
- Company
- Artificial Intelligence
- Messaging
- Chat
- Agents
website: https://agentmsgr.com
---

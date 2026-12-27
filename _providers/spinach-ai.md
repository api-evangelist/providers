---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Developer API (called the Transcript & AI Summary API on the Spinach pricing page) reads meetings and submits recordings over REST, with webhooks when a meeting is done. It is part of the Enterpri
  name: Spinach AI Developer API
  slug: developer-api
- description: Hosted remote MCP server that lets AI tools (Claude, ChatGPT, Grok, Cursor, VS Code, n8n and internal systems) search meetings, list meetings and collections, pull full meetings (summary, action items
  name: Spinach AI MCP Server
  slug: mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/spinach-ai/rate-limits/spinach-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spinach-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spinach-ai/plans/spinach-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spinach-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spinach-ai/conventions/spinach-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spinach-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.spinach.ai/security
- group: auth
  href: https://artifacts.apis.io/spinach-ai/authentication/spinach-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spinach-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/spinach-ai/conformance/spinach-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spinach-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spinach-ai/llms/spinach-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spinach-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/spinach-ai/mcp/spinach-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spinach-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/spinach-ai/well-known/spinach-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spinach-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/spinach-ai/well-known/spinach-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spinach-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/spinach-ai/hosts/spinach-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spinach-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/spinach-ai/integrations/spinach-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/spinach-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spinach-ai/vendors/spinach-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spinach-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spinach-ai/security/spinach-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spinach-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spinach-ai/security/spinach-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spinach-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spinach.ai
- group: docs
  title: ''
  type: Documentation
  url: https://help.spinach.ai/en/articles/18707425-get-your-spinach-meetings-into-your-own-tools-api-mcp-and-automations
- group: start
  title: ''
  type: GettingStarted
  url: https://help.spinach.ai/en/articles/7842261-getting-started-with-spinach-ai
- group: operate
  title: ''
  type: Support
  url: https://help.spinach.ai/?v=2
- group: company
  title: ''
  type: Blog
  url: https://www.spinach.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spinach.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.spinach.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spinach.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spinach.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.spinach.ai/security
- group: build
  title: ''
  type: Integrations
  url: https://www.spinach.ai/integrations
- group: operate
  title: ''
  type: FAQ
  url: https://www.spinach.ai/faq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spinach-ai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/spinach_AI
created: '2026-12-23'
description: Spinach AI (operated by StayIn, Inc.) is a Y Combinator-backed AI meeting assistant that joins Zoom, Google Meet, Microsoft Teams and Webex calls, helps run the meeting, summarizes the conversation and automates post-meeting tasks such as action items and ticket updates in tools like Jira, Linear, Asana, Notion, Confluence and CRMs. It supports 100 languages and exposes meeting summaries, decisions, action items and transcripts to AI tools through a hosted MCP server, a Transcript & AI Summary API and Zapier automations.
image: https://www.spinach.ai/og-image.png
layout: provider
mcp_servers:
- description: Official hosted remote MCP server from Spinach AI. It lets AI tools (Claude Desktop/Cowork/claude.ai/Claude Code, ChatGPT, Grok, Grok Bot, Cursor, VS Code) query the meetings a signed-in user is autho
  name: Spinach AI MCP Server
  slug: spinach-ai-mcp-server
modified: '2026-12-23'
name: Spinach AI
nav: Providers
network: true
overview: 'Spinach AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Meeting Assistant, Meeting Notes, and Transcription.


  Spinach AI''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, pricing, FAQ, and 22 more developer resources.'
plans:
- name: Spinach AI Plans Pricing
  plan_count: 4
  slug: spinach-ai-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Spinach AI Rate Limits
  slug: spinach-ai-rate-limits
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 34.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.42
  coverage:
    artifact_dirs: 16
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 76.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Spinach AI Authentication
  slug: spinach-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Spinach AI Domain Security
  slug: spinach-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Spinach AI Trust Center
  slug: spinach-ai-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: spinach-ai
tags:
- Company
- Artificial Intelligence
- Meeting Assistant
- Meeting Notes
- Transcription
- Productivity
- MCP
- Collaboration
website: https://www.spinach.ai
---

---
access_model:
  confidence: high
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    idempotency: documented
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
  score: 27.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server over HTTPS that lets Claude, ChatGPT, Gemini and other AI clients query Discera competitive intelligence (tracked competitors, change feed, battlecards, feature ma
  name: Discera MCP Server
  slug: discera-mcp-server
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/discera-ai/plans/discera-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/discera-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/discera-ai/conventions/discera-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/discera-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/discera-ai/conventions/discera-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/discera-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://discera.ai/security
- group: auth
  href: https://artifacts.apis.io/discera-ai/authentication/discera-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/discera-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/discera-ai/scopes/discera-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/discera-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/discera-ai/conformance/discera-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/discera-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/discera-ai/llms/discera-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/discera-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/discera-ai/well-known/discera-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/discera-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/discera-ai/well-known/discera-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/discera-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/discera-ai/hosts/discera-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/discera-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/discera-ai/integrations/discera-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/discera-ai-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://discera.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://discera.ai/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://discera.ai/get-started
- group: start
  title: ''
  type: SignUp
  url: https://discera.ai/get-started
- group: operate
  title: ''
  type: Support
  url: https://discera.ai/help
- group: company
  title: ''
  type: Blog
  url: https://discera.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://discera.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://discera.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://discera.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://discera.ai/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/discera-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/discera-ai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@discera-ai
- group: build
  title: ''
  type: Integrations
  url: https://discera.ai/product/integrations
- group: agent
  title: ''
  type: MCPServer
  url: https://discera.ai/product/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://discera.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/discera-ai/security/discera-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/discera-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/discera-ai/security/discera-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/discera-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/discera-ai/security/discera-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/discera-ai-domain-security.yml
created: '2026-12-24'
description: Discera (Discera, Inc., Ontario, Canada) is an AI-native competitive and buyer intelligence platform for product marketing, competitive intelligence and sales teams at B2B software companies. AI agents capture competitors' key web pages daily, detect and classify changes to features, pricing, packaging and messaging for human review, analyze Gong sales calls, and keep sourced battlecards current. Answers are available in the Discera app, in Slack, and in Claude, ChatGPT or Gemini through the Discera MCP server, with integrations for Gong, HubSpot and Salesforce.
image: https://discera.ai/opengraph-image
layout: provider
mcp_servers:
- description: ''
  name: Discera MCP Server
  slug: mcp
modified: '2026-12-24'
name: Discera
nav: Providers
network: true
overview: 'Discera is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Competitive Intelligence, Artificial Intelligence, AI Agents, and Sales Enablement.


  Discera''s developer surface includes authentication, documentation, getting-started guide, signup flow, support, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: Discera Plans Pricing
  plan_count: 4
  slug: discera-ai-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Discera Rate Limits
  slug: discera-ai-rate-limits
scopes:
- name: Discera Scopes
  scope_count: 7
  slug: discera-ai-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.3
      facet: regulatory
      mean: 15.1
      score: 43.8
      weight: 0.15
    base: 35.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.65
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 14.3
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
    score: 43.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Discera Authentication
  slug: discera-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Discera Domain Security
  slug: discera-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Discera Vulnerability Disclosure
  slug: discera-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Discera Trust Center
  slug: discera-ai-trust-center
  summary_line: SOC 2, ISO 27001
slug: discera-ai
tags:
- Company
- Competitive Intelligence
- Artificial Intelligence
- AI Agents
- Sales Enablement
- Battlecards
- MCP
- B2B SaaS
website: https://discera.ai/
---

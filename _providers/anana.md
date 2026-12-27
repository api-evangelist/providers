---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server that connects Anana to Claude, ChatGPT or a coding agent (claude mcp add --transport http anana https://api.getanana.com/mcp) to ask about guest calls, chats, emails, bookings and pe
  name: Anana MCP Server
  slug: anana-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/anana/rate-limits/anana-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anana-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/anana/conventions/anana-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anana-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getanana.com/security
- group: auth
  href: https://artifacts.apis.io/anana/authentication/anana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anana-authentication.yml
- group: design
  href: https://artifacts.apis.io/anana/conformance/anana-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anana-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anana/llms/anana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anana-llms.txt
- group: agent
  href: https://artifacts.apis.io/anana/mcp/anana-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anana-mcp.yml
- group: agent
  href: https://artifacts.apis.io/anana/well-known/anana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anana-well-known.yml
- group: other
  href: https://artifacts.apis.io/anana/hosts/anana-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anana-hosts.yml
- group: build
  href: https://artifacts.apis.io/anana/integrations/anana-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anana-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/anana/vendors/anana-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anana-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getanana.com/
- group: company
  title: ''
  type: Website
  url: https://getanana.com
- group: company
  title: ''
  type: Blog
  url: https://getanana.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://knowledge.getanana.com/
- group: start
  title: ''
  type: Login
  url: https://app.getanana.com/login
- group: auth
  title: ''
  type: Security
  url: https://getanana.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getanana.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getanana.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/anana-ai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/useanana
- group: auth
  href: https://artifacts.apis.io/anana/security/anana-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/anana-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/anana/security/anana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anana-domain-security.yml
created: '2026-12-09'
description: Anana is an AI workspace for hospitality commercial teams, built to turn hotel demand data into commercial intelligence for sales and reservations, marketing, operations and portfolio or cluster teams. Its workspace includes AI agents, reporting, a knowledge center, a visibility lab and guest "magic moments" tooling, delivered as a hosted web application. Anana is operated by OMOC INC. (Brooklyn, New York) and is backed by Y Combinator.
image: https://getanana.com/anana-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.getanana.com over HTTP requiring OAuth; 55 tools listed.
  name: Anana MCP Server
  slug: anana
modified: '2026-12-09'
name: Anana
nav: Providers
network: true
overview: 'Anana is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Hotels, Artificial Intelligence, and AI Agents.


  Anana''s developer surface includes authentication, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: Anana Plans Pricing
  plan_count: 0
  slug: anana-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Anana Rate Limits
  slug: anana-rate-limits
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    base: 28.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.65
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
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
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Anana Authentication
  slug: anana-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Anana Domain Security
  slug: anana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Anana Trust Center
  slug: anana-trust-center
  summary_line: GDPR
skill_count: 1
skills:
- name: anana
  slug: anana-anana
  url: https://artifacts.apis.io/anana/skills/anana-anana.md
slug: anana
tags:
- Company
- Hospitality
- Hotels
- Artificial Intelligence
- AI Agents
- Revenue Management
- Sales
- Y Combinator
website: https://getanana.com
---

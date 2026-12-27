---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server that lets AI assistants such as Claude, ChatGPT and Codex use a Quotain workspace. It is protected by OAuth (scope org:mcp, authorization server https://app.quotai
  name: Quotain MCP Server
  slug: quotain-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/quotain/plans/quotain-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quotain-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quotain/changelog/quotain-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quotain-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.quotain.com/trust
- group: design
  href: https://artifacts.apis.io/quotain/lifecycle/quotain-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quotain-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/quotain/llms/quotain-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quotain-llms.txt
- group: agent
  href: https://artifacts.apis.io/quotain/mcp/quotain-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quotain-mcp.yml
- group: auth
  href: https://artifacts.apis.io/quotain/well-known/quotain-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quotain-security.txt
- group: auth
  href: https://artifacts.apis.io/quotain/well-known/quotain-quotain-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quotain-quotain-security.txt
- group: auth
  href: https://artifacts.apis.io/quotain/well-known/quotain-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quotain-app-security.txt
- group: agent
  href: https://artifacts.apis.io/quotain/well-known/quotain-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quotain-well-known.yml
- group: other
  href: https://artifacts.apis.io/quotain/hosts/quotain-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quotain-hosts.yml
- group: build
  href: https://artifacts.apis.io/quotain/integrations/quotain-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/quotain-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/quotain/vendors/quotain-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quotain-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.quotain.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.quotain.com/solutions/onboarding-certification
- group: auth
  href: https://artifacts.apis.io/quotain/security/quotain-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quotain-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quotain/security/quotain-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quotain-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quotain/security/quotain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quotain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quotain.com/
- group: company
  title: ''
  type: Blog
  url: https://www.quotain.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.quotain.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quotain.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quotain.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quotain.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quotain/
- group: operate
  title: ''
  type: Contact
  url: https://www.quotain.com/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.quotain.com/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.quotain.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.quotain.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.quotain.com/api/mcp
  - status: 200
    url: https://quotain.com
  reason: partner-login
  state: gated
created: '2026-12-23'
description: Quotain is AI sales roleplay software operated by Eden AI, Inc. (a Delaware corporation doing business as Quotain, Y Combinator-backed). It builds realistic AI buyers from a team's playbook, past calls and deals so reps can rehearse discovery, demos, negotiation and objection handling and get scored feedback, with real-call grading, readiness analytics, learning modules and competitions. It connects to call recorders, CRMs and document stores, and its Pro plan adds Slack and Microsoft Teams apps, a remote OAuth-protected MCP server for Claude, ChatGPT and Codex, and an Analytics API for BI tools (no public API reference is published).
image: https://www.quotain.com/quotain/lockup-dark.svg
layout: provider
mcp_servers:
- description: Remote MCP server at app.quotain.com requiring OAuth.
  name: Quotain MCP server
  slug: quotain-mcp-server
modified: '2026-12-23'
name: Quotain
nav: Providers
network: true
overview: 'Quotain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales Enablement, Artificial Intelligence, Sales Training, and Roleplay.


  Quotain''s developer surface includes changelog, getting-started guide, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: Quotain Plans Pricing
  plan_count: 3
  slug: quotain-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Quotain Rate Limits
  slug: quotain-rate-limits
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    base: 27.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quotain Domain Security
  slug: quotain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Quotain Vulnerability Disclosure
  slug: quotain-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Quotain Trust Center
  slug: quotain-trust-center
  summary_line: trust center published
slug: quotain
tags:
- Company
- Sales Enablement
- Artificial Intelligence
- Sales Training
- Roleplay
- Conversation Intelligence
- MCP
- Analytics
website: https://www.quotain.com/
---

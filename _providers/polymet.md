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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server that lets a coding agent work in Polymet: list and create projects, threads and branches, upload attachments, send prompts to the Polymet Agent and poll their stat'
  name: Polymet MCP Server
  slug: polymet-mcp-server
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/polymet/rate-limits/polymet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/polymet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/polymet/plans/polymet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polymet-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/polymet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/polymet/changelog/polymet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/polymet-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.polymet.ai/academy/security
- group: auth
  href: https://artifacts.apis.io/polymet/security/polymet-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/polymet-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/polymet/security/polymet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/polymet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/polymet/authentication/polymet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polymet-authentication.yml
- group: design
  href: https://artifacts.apis.io/polymet/conformance/polymet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polymet-conformance.yml
- group: agent
  href: https://artifacts.apis.io/polymet/llms/polymet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polymet-llms.txt
- group: other
  href: https://artifacts.apis.io/polymet/a2a/polymet-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/polymet-a2a.yml
- group: agent
  href: https://artifacts.apis.io/polymet/mcp/polymet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/polymet-mcp.yml
- group: agent
  href: https://artifacts.apis.io/polymet/well-known/polymet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polymet-well-known.yml
- group: other
  href: https://artifacts.apis.io/polymet/hosts/polymet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/polymet-hosts.yml
- group: build
  href: https://artifacts.apis.io/polymet/integrations/polymet-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/polymet-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/polymet/vendors/polymet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/polymet-vendors.yml
- group: auth
  href: https://artifacts.apis.io/polymet/security/polymet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polymet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://polymet.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.polymet.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.polymet.ai/get-started/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.polymet.ai/changelog/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.polymet.ai/plans/plans
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.polymet.ai/academy/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.polymet.ai/academy/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://docs.polymet.ai/academy/security
- group: other
  title: ''
  type: Subprocessors
  url: https://docs.polymet.ai/academy/dpa#subprocessors-and-subcontrollers
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docs.polymet.ai/academy/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://docs.polymet.ai/academy/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://docs.polymet.ai/academy/security
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.polymet.ai/help/faq
created: '2026-12-23'
description: 'Polymet (Polymet AI, Inc.) is a Y Combinator-backed AI design and app-building tool: users describe screens in a prompt and the Polymet Agent builds pages and components on a canvas, which can be edited visually or in code, synced with GitHub, exported to Figma or code, and published to live links and custom domains. Its programmatic surface is a remote Polymet MCP server at polymet.ai/api/mcp, signed into with OAuth, that lets coding agents such as Claude Code, Cursor, Codex and ChatGPT create projects, send prompts, read code and publish prototypes.'
image: https://polymet.ai/opengraph-image-v525r8.png?opengraph-image.2ztslwnhrrz5f.png
layout: provider
mcp_servers:
- description: Remote MCP server at polymet.ai over streamable HTTP requiring OAuth; 17 tools listed.
  name: Polymet MCP Server
  slug: polymet
modified: '2026-12-23'
name: Polymet
nav: Providers
network: true
overview: 'Polymet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Design, Prototyping, App Builder, and MCP.


  Polymet''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, and 25 more developer resources.'
plans:
- name: Polymet Plans Pricing
  plan_count: 5
  slug: polymet-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 6
  name: Polymet Rate Limits
  slug: polymet-rate-limits
score:
  band: developing
  composite: 43.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.46
      facet: regulatory
      mean: 15.1
      score: 51.5
      weight: 0.15
    base: 38.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.56
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 52.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 51.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Polymet Authentication
  slug: polymet-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Polymet Domain Security
  slug: polymet-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Polymet Vulnerability Disclosure
  slug: polymet-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Polymet Trust Center
  slug: polymet-trust-center
  summary_line: SOC 2 Type II
skill_count: 1
skills:
- name: polymet
  slug: polymet-polymet
  url: https://artifacts.apis.io/polymet/skills/polymet-polymet.md
slug: polymet
tags:
- Company
- AI Design
- Prototyping
- App Builder
- MCP
- Design Systems
- No-Code
website: https://polymet.ai
---

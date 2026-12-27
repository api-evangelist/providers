---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: bearer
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server that lets an AI assistant search, read, create and update pages from Markdown, comment, and save or publish in the Ante workspaces and spaces the signed-in person chose, never with m
  name: Ante MCP Server
  slug: ante-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/ante-io/plans/ante-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ante-io-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://ante.io/trust
- group: auth
  href: https://artifacts.apis.io/ante-io/authentication/ante-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ante-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ante-io/scopes/ante-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ante-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/ante-io/llms/ante-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ante-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/ante-io/well-known/ante-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ante-io-security.txt
- group: agent
  href: https://artifacts.apis.io/ante-io/well-known/ante-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ante-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ante-io/hosts/ante-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ante-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ante-io/integrations/ante-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ante-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ante-io/vendors/ante-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ante-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://ante.io/security
- group: auth
  href: https://artifacts.apis.io/ante-io/security/ante-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ante-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ante-io/security/ante-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ante-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ante-io/security/ante-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ante-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ante.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ante.io/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://ante.io/guides/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://ante.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ante.io/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ante.io/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://app.ante.io/login?signup=1
- group: start
  title: ''
  type: Login
  url: https://app.ante.io/login
- group: other
  title: ''
  type: Subprocessors
  url: https://ante.io/trust
- group: other
  title: ''
  type: DataResidency
  url: https://ante.io/trust
- group: operate
  title: ''
  type: IncidentNotification
  url: https://ante.io/legal/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ante.io/legal/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://ante.io/trust
created: '2026-12-24'
description: 'Ante is a knowledge and collaboration workspace from Adaca One Pty Ltd (Sydney, Australia), positioned as a Confluence alternative: spaces, pages edited live or version controlled, blogs, whiteboards, databases, slides and calendars, with built-in Ante AI. Ante runs a remote Model Context Protocol server at https://mcp.ante.io/mcp (Streamable HTTP, OAuth 2.1 with PKCE, no API key) so AI assistants such as Claude, Claude Code, ChatGPT and Codex can search, read, create, update, publish and comment in a workspace as the signed-in person. Its integrations page also names a REST API with personal access tokens, OAuth apps, signed webhooks and calendar feeds; no public reference was found for those.'
image: https://ante.io/apple-touch-icon.png?v=ante-icon-2
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ante.io over streamable HTTP requiring OAuth; 7 tools listed.
  name: Ante MCP Server
  slug: ante-mcp-server
modified: '2026-12-24'
name: Ante
nav: Providers
network: true
overview: 'Ante is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Knowledge Base, Wiki, Collaboration, and Documentation.


  Ante''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, and 22 more developer resources.'
plans:
- name: Ante Plans Pricing
  plan_count: 3
  slug: ante-io-plans-pricing
random_paper: 5
scopes:
- name: Ante Scopes
  scope_count: 1
  slug: ante-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.78
      facet: regulatory
      mean: 15.1
      score: 53.6
      weight: 0.15
    base: 31.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.93
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 85.0
    operational_transparency: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 53.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ante Authentication
  slug: ante-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ante Domain Security
  slug: ante-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Ante Vulnerability Disclosure
  slug: ante-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Ante Trust Center
  slug: ante-io-trust-center
  summary_line: GDPR
slug: ante-io
tags:
- Company
- Knowledge Base
- Wiki
- Collaboration
- Documentation
- MCP
- Artificial Intelligence
- Confluence Alternative
website: https://ante.io/
---

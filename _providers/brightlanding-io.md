---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote, stateless Streamable HTTP MCP server for Claude, ChatGPT, Claude Code, Cursor, VS Code and other MCP clients. Tools read brand visibility figures, full AI answers, actions, target pages, AI tr
  name: BrightLanding MCP Server
  slug: brightlanding-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/brightlanding-io/rate-limits/brightlanding-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brightlanding-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brightlanding-io/plans/brightlanding-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brightlanding-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/brightlanding-io/conventions/brightlanding-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brightlanding-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://brightlanding.io/fr/securite/
- group: auth
  href: https://artifacts.apis.io/brightlanding-io/authentication/brightlanding-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brightlanding-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brightlanding-io/scopes/brightlanding-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brightlanding-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/brightlanding-io/conformance/brightlanding-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brightlanding-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/brightlanding-io/llms/brightlanding-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brightlanding-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/brightlanding-io/mcp/brightlanding-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brightlanding-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/brightlanding-io/well-known/brightlanding-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brightlanding-io-security.txt
- group: agent
  href: https://artifacts.apis.io/brightlanding-io/well-known/brightlanding-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brightlanding-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/brightlanding-io/hosts/brightlanding-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/brightlanding-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/brightlanding-io/integrations/brightlanding-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/brightlanding-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/brightlanding-io/vendors/brightlanding-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/brightlanding-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://brightlanding.io/fr/
- group: auth
  href: https://artifacts.apis.io/brightlanding-io/security/brightlanding-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brightlanding-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brightlanding-io/security/brightlanding-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightlanding-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://brightlanding.io/fr/produit/mcp-api/
- group: commercial
  title: ''
  type: Pricing
  url: https://brightlanding.io/fr/tarifs/
- group: commercial
  title: Agency pricing
  type: Pricing
  url: https://brightlanding.io/fr/tarifs/agences/
- group: start
  title: ''
  type: SignUp
  url: https://app.brightlanding.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brightlanding.io/fr/confidentialite/
- group: company
  title: ''
  type: About
  url: https://brightlanding.io/fr/a-propos/
- group: other
  title: ''
  type: Subprocessors
  url: https://brightlanding.io/fr/securite/
- group: other
  title: ''
  type: DataResidency
  url: https://brightlanding.io/fr/securite/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://brightlanding.io/fr/confidentialite/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.brightlanding.io/mcp
  - status: 401
    url: https://app.brightlanding.io/v1/graphql
  - status: 200
    url: https://brightlanding.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: BrightLanding is a French generative engine optimization (GEO) tool for brands and agencies. It measures daily where a brand is cited in the answers of ChatGPT, Gemini, Google AI Mode and Google AI Overviews to French buyer questions, which competitors are cited instead, which sites the AIs read, and which pages to publish to be cited. It exposes a remote MCP server (OAuth or bl_ API keys) and a read-oriented REST JSON API under /v1, plus private CSV export links for Google Sheets and Looker Studio.
image: https://brightlanding.io/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.brightlanding.io over streamable HTTP requiring OAuth; 23 tools listed.
  name: BrightLanding MCP Server
  slug: io-brightlanding-brightlanding
modified: '2026-12-24'
name: BrightLanding
nav: Providers
network: true
overview: 'BrightLanding is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Generative Engine Optimization, AI Visibility, SEO, and Marketing Analytics.


  BrightLanding''s developer surface includes authentication, documentation, pricing, signup flow, and 22 more developer resources.'
plans:
- name: BrightLanding Plans Pricing
  plan_count: 8
  slug: brightlanding-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: BrightLanding Rate Limits
  slug: brightlanding-io-rate-limits
scopes:
- name: BrightLanding Scopes
  scope_count: 3
  slug: brightlanding-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.71
      facet: regulatory
      mean: 15.1
      score: 46.5
      weight: 0.15
    base: 29.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.93
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 46.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BrightLanding Authentication
  slug: brightlanding-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BrightLanding Domain Security
  slug: brightlanding-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: BrightLanding Vulnerability Disclosure
  slug: brightlanding-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: brightlanding-io
tags:
- Company
- Generative Engine Optimization
- AI Visibility
- SEO
- Marketing Analytics
- MCP
- Brand Monitoring
- France
website: https://brightlanding.io/fr/
---

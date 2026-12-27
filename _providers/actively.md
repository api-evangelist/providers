---
access_model:
  confidence: high
  label: Contact Sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.actively.ai/sitemap.xml
  - https://www.actively.ai/pricing
  - https://app.actively.ai/
  - https://www.actively.ai/products/api-platform
  trial: false
  try_now: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Actively's hosted (remote) Model Context Protocol server, which connects its Per-Account Agents — per-account research, strategy and persistent memory — into external AI clients such as ChatGPT, Claud
  name: Actively Intelligence MCP
  slug: actively-intelligence-mcp
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/actively/conformance/actively-conformance.yml
  title: ''
  type: Conformance
  url: conformance/actively-conformance.yml
- group: auth
  href: https://artifacts.apis.io/actively/conformance/actively-conformance.yml
  title: ''
  type: Compliance
  url: conformance/actively-conformance.yml
- group: agent
  href: https://artifacts.apis.io/actively/mcp/actively-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/actively-mcp.yml
- group: agent
  href: https://artifacts.apis.io/actively/llms/actively-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/actively-llms.txt
- group: auth
  href: https://artifacts.apis.io/actively/security/actively-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/actively-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/actively/security/actively-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/actively-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/actively/security/actively-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/actively-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/actively/security/actively-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/actively-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/actively/authentication/actively-authentication.yml
  title: ''
  type: Authentication
  url: authentication/actively-authentication.yml
- group: auth
  href: https://artifacts.apis.io/actively/scopes/actively-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/actively-scopes.yml
- group: agent
  href: https://artifacts.apis.io/actively/well-known/actively-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/actively-well-known.yml
- group: design
  href: https://artifacts.apis.io/actively/conventions/actively-conventions.yml
  title: ''
  type: Conventions
  url: conventions/actively-conventions.yml
- group: design
  href: https://artifacts.apis.io/actively/lifecycle/actively-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/actively-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/actively/plans/actively-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/actively-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/actively/rate-limits/actively-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/actively-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.actively.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/actively-ai
- group: start
  title: ''
  type: SignUp
  url: https://app.actively.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.actively.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.actively.ai/privacy
- group: company
  title: ''
  type: Website
  url: https://www.actively.ai/
- group: commercial
  href: https://artifacts.apis.io/actively/terms/actively-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/actively-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/actively/privacy/actively-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/actively-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/actively/compliance/actively-compliance.yml
  title: ''
  type: Attestations
  url: compliance/actively-compliance.yml
- group: other
  href: https://artifacts.apis.io/actively/eligibility/actively-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/actively-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/actively/data-license/actively-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/actively-data-license.yml
created: '2026-07-17'
description: Actively AI delivers "Intelligence-Led Revenue" — an AI revenue-intelligence platform whose Per-Account Agents work every prospect and customer account 24/7, surfacing next-best-actions and helping go-to-market teams execute them across the full lifecycle. The product spans an Agent Inbox, an Assistant, Watchtower, an API for embedding GTM intelligence into internal tools and workflows, and a hosted MCP server that connects its per-account agents into ChatGPT, Claude, and Cowork. Actively is backed by Bain Capital Ventures.
image: https://framerusercontent.com/images/rYdlvukOk7Ivrd88T13uZVYfc.png
layout: provider
mcp_servers:
- description: Actively MCP is a productized Model Context Protocol server that connects Actively's Per-Account Agents (per-account research, strategy, and memory) directly into external AI tools. It is a HOSTED REM
  name: Actively Intelligence MCP
  slug: actively-intelligence-mcp
modified: '2026-08-13'
name: Actively
nav: Providers
network: true
overview: 'Actively is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, AI Agents, Revenue Intelligence, and Sales.


  Actively''s developer surface includes authentication, engineering blog, signup flow, and 23 more developer resources.'
plans:
- name: Actively Plans Pricing
  plan_count: 0
  slug: actively-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Actively Rate Limits
  slug: actively-rate-limits
scopes:
- name: Actively Scopes
  scope_count: 4
  slug: actively-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.29
      facet: regulatory
      mean: 15.1
      score: 43.7
      weight: 0.15
    base: 25.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.78
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 71.7
    operational_transparency: 14.3
  previous_composite: 29.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/actively/actively-2026-07-25T181529.png
security:
- kind: authentication
  name: Actively Authentication
  slug: actively-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Actively Domain Security
  slug: actively-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Actively Vulnerability Disclosure
  slug: actively-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Actively Trust Center
  slug: actively-trust-center
  summary_line: SOC 2 Type II, ISO 27001, HITRUST, GDPR, CCPA
slug: actively
tags:
- Company
- Ai Apps
- AI Agents
- Revenue Intelligence
- Sales
- Go-To-Market
- MCP
- OAuth
- Sales Intelligence
- Enterprise Software
- Authentication
website: https://www.actively.ai/
---

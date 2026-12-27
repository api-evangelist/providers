---
access_model:
  confidence: high
  label: Paid (free trial) · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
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
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server that lets Claude, ChatGPT, Codex or Claude Code set up and change sales comp plans, record deals and payments, and read comp cards, statements and team views for a CompSlate workspac
  name: CompSlate MCP Server
  slug: compslate-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/compslate-com/rate-limits/compslate-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/compslate-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/compslate-com/plans/compslate-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/compslate-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/compslate-com/conventions/compslate-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/compslate-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/compslate-com/sandbox/compslate-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/compslate-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/compslate-com/authentication/compslate-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/compslate-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/compslate-com/scopes/compslate-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/compslate-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/compslate-com/lifecycle/compslate-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/compslate-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/compslate-com/lifecycle/compslate-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/compslate-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/compslate-com/conformance/compslate-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/compslate-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/compslate-com/llms/compslate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/compslate-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/compslate-com/mcp/compslate-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/compslate-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/compslate-com/well-known/compslate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/compslate-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/compslate-com/hosts/compslate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compslate-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/compslate-com/integrations/compslate-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/compslate-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/compslate-com/vendors/compslate-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compslate-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://compslate.com/
- group: docs
  title: ''
  type: Documentation
  url: https://compslate.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://compslate.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://compslate.com/docs/tools
- group: commercial
  title: ''
  type: Pricing
  url: https://compslate.com/docs/pricing
- group: company
  title: ''
  type: Blog
  url: https://compslate.com/blog
- group: operate
  title: ''
  type: Support
  url: https://compslate.com/support
- group: start
  title: ''
  type: SignUp
  url: https://compslate.com/signup
- group: start
  title: ''
  type: Login
  url: https://compslate.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://compslate.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://compslate.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://compslate.com/security
- group: other
  title: ''
  type: Subprocessors
  url: https://compslate.com/subprocessors
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://compslate.com/dpa
- group: auth
  href: https://artifacts.apis.io/compslate-com/security/compslate-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/compslate-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/compslate-com/security/compslate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compslate-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/compslate-com/terms/compslate-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compslate-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compslate-com/privacy/compslate-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compslate-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/compslate-com/eligibility/compslate-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/compslate-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/compslate-com/ai-preferences/compslate-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/compslate-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/compslate-com/data-license/compslate-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/compslate-com-data-license.yml
created: '2026-11-04'
description: 'CompSlate is sales commission software for founders and small sales teams without a RevOps function. Teams set up comp plans (base/variable splits, quotas, ramps, accelerators, draws and clawbacks), track quota attainment and give every rep a live comp card, all by chatting: in CompSlate''s built-in chat or from Claude, ChatGPT, Codex or Claude Code via its remote MCP server at https://compslate.com/mcp. It offers a 30-day free trial, then $49 a month for the whole team. CompSlate is operated by Mustafa Kutay Ebiclioglu, doing business as CompSlate.'
image: https://compslate.com/media/og.png
layout: provider
mcp_servers:
- description: Official remote MCP server for CompSlate sales commission software. Tool list transcribed from the provider's own Agent tools (MCP) docs page; the live tools/list was NOT read because the server requi
  name: CompSlate MCP Server
  slug: compslate-mcp-server
modified: '2026-11-04'
name: CompSlate
nav: Providers
network: true
overview: 'CompSlate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales Compensation, Sales Commissions, Revenue Operations, and MCP.


  CompSlate''s developer surface includes sandbox, authentication, documentation, getting-started guide, API reference, pricing, engineering blog, and 29 more developer resources.'
plans:
- name: CompSlate Plans Pricing
  plan_count: 2
  slug: compslate-com-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: CompSlate Rate Limits
  slug: compslate-com-rate-limits
scopes:
- name: CompSlate Scopes
  scope_count: 1
  slug: compslate-com-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 17.9
      score: 45.0
      weight: 0.15
    base: 39.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.94
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.9
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 45.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CompSlate Authentication
  slug: compslate-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CompSlate Domain Security
  slug: compslate-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CompSlate Vulnerability Disclosure
  slug: compslate-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: compslate-com
tags:
- Company
- Sales Compensation
- Sales Commissions
- Revenue Operations
- MCP
- AI Assistant
- Software-as-a-Service
website: https://compslate.com/
---

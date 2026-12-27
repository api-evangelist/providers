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
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for Warmly's agent-tools surface — discover available tools, execute read tools (warm visitors, warm accounts, third-party intent signals, credit balance) and async write tools (push contacts
  name: Warmly REST API
  slug: warmly-rest-api
- description: Hosted, remote Model Context Protocol server exposing Warmly's agent-tools registry to MCP-capable agents (Claude Desktop, Claude Code, Cursor, Zed). Documented read tools cover identified website vis
  name: Warmly MCP Server
  slug: warmly-mcp-server
artifact_total: 16
asyncapis:
- description: ''
  name: Warmly Webhooks
  slug: warmly-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://warmly.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.warmly.ai/en/collections/5275235549-mcp_api
- group: docs
  title: ''
  type: Documentation
  url: https://help.warmly.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://help.warmly.ai/articles/9641856032-warmly-technical-documentation-rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://help.warmly.ai/articles/4646691220-warmly-technical-documentation-mcp-server
- group: operate
  title: ''
  type: Support
  url: https://help.warmly.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.warmly.ai/p/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.warmly.ai/p/pricing
- group: start
  title: ''
  type: SignUp
  url: https://opps.getwarmly.com/login/?signup=free
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.warmly.ai/p/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.warmly.ai/p/privacy-policy
- group: auth
  href: https://artifacts.apis.io/warmly/authentication/warmly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/warmly-authentication.yml
- group: agent
  href: https://artifacts.apis.io/warmly/mcp/warmly-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/warmly-mcp.yml
- group: design
  href: https://artifacts.apis.io/warmly/asyncapi/warmly-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/warmly-webhooks.yml
- group: design
  href: https://artifacts.apis.io/warmly/conventions/warmly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/warmly-conventions.yml
- group: design
  href: https://artifacts.apis.io/warmly/components/warmly-components.yml
  title: ''
  type: Components
  url: components/warmly-components.yml
- group: design
  href: https://artifacts.apis.io/warmly/conformance/warmly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/warmly-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.warmly.ai/
- group: auth
  href: https://artifacts.apis.io/warmly/security/warmly-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/warmly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/warmly/security/warmly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warmly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/warmly/security/warmly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/warmly-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://security.warmly.ai/
- group: agent
  href: https://artifacts.apis.io/warmly/llms/warmly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/warmly-llms.txt
- group: agent
  href: https://artifacts.apis.io/warmly/well-known/warmly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/warmly-well-known.yml
- group: auth
  href: https://artifacts.apis.io/warmly/scopes/warmly-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/warmly-scopes.yml
- group: build
  href: https://artifacts.apis.io/warmly/mcp/warmly-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/warmly-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/warmly/errors/warmly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/warmly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/warmly/data-model/warmly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/warmly-data-model.yml
- group: build
  href: https://artifacts.apis.io/warmly/packages/warmly-packages.yml
  title: ''
  type: Packages
  url: packages/warmly-packages.yml
- group: operate
  href: https://artifacts.apis.io/warmly/rate-limits/warmly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/warmly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/warmly/plans/warmly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/warmly-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/warmly/lifecycle/warmly-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/warmly-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getwarmly.com/
- group: operate
  href: https://artifacts.apis.io/warmly/changelog/warmly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/warmly-changelog.yml
- group: operate
  title: ''
  type: Releases
  url: https://www.warmly.ai/p/resources/launches
- group: agent
  href: https://artifacts.apis.io/warmly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/warmly/terms/warmly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/warmly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/warmly/privacy/warmly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/warmly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/warmly/eligibility/warmly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/warmly-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/warmly/data-license/warmly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/warmly-data-license.yml
created: '2026-07-17'
description: Warmly is a signal-based revenue orchestration and AI go-to-market platform that de-anonymizes website visitors down to the individual person, unifies first-, second-, and third-party intent signals in a unified Context Graph, and runs two autonomous agents — an Inbound Agent that converts on-site visitors through AI chat and an outbound TAM Agent that orchestrates prospecting across email, LinkedIn, and ads. Warmly exposes a REST API and a hosted, OAuth-authenticated MCP server (both live at opps-api.getwarmly.com) that let agents list warm visitors and accounts, look up third-party intent signals, check credit balances, and push identified contacts into HubSpot, Salesforce, and sequences — with outbound webhooks reporting agent-tool execution status and delivering intent signals to downstream automations.
finops:
- has_sources: true
  method: derived
  name: Warmly Finops
  primary_unit: quarter
  service_category: ''
  slug: warmly-finops
  template: false
image: https://logo.clearbit.com/warmly.ai
layout: provider
mcp_servers:
- description: Remote MCP server at opps-api.getwarmly.com over HTTP; 4 tools listed.
  name: Warmly MCP Server
  slug: warmly
modified: '2026-08-13'
name: Warmly
nav: Providers
network: true
overview: 'Warmly is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Marketing, Intent Data, and Revenue Orchestration.


  The Warmly catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Warmly''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Warmly Plans Pricing
  plan_count: 9
  slug: warmly-plans-pricing
- name: Warmly Price Estimates
  plan_count: 0
  slug: warmly-price-estimates
random_paper: 28
rate_limits:
- limit_count: 2
  name: Warmly Rate Limits
  slug: warmly-rate-limits
scopes:
- name: Warmly Scopes
  scope_count: 4
  slug: warmly-scopes
  summary_line: 4 scopes · authorizationCode/deviceCode/refreshToken/clientCredentials
score:
  band: strong
  composite: 60.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 55.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.53
  coverage:
    artifact_dirs: 31
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 64.3
  previous_composite: 60.5
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/warmly/warmly-2026-08-17T082842.png
security:
- kind: authentication
  name: Warmly Authentication
  slug: warmly-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Warmly Domain Security
  slug: warmly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Warmly Vulnerability Disclosure
  slug: warmly-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Warmly Trust Center
  slug: warmly-trust-center
  summary_line: SOC 2, GDPR, CCPA, EU Data Act
skill_count: 3
skills:
- name: Connect to Warmly and discover its tools
  slug: warmly-connect-and-discover-tools
  url: https://artifacts.apis.io/warmly/skills/warmly-connect-and-discover-tools.md
- name: Pull identified website visitors and accounts
  slug: warmly-identify-website-visitors
  url: https://artifacts.apis.io/warmly/skills/warmly-identify-website-visitors.md
- name: Look up third-party intent signals without burning credits
  slug: warmly-third-party-intent-signals
  url: https://artifacts.apis.io/warmly/skills/warmly-third-party-intent-signals.md
slug: warmly
tags:
- Company
- Sales
- Marketing
- Intent Data
- Revenue Orchestration
- Website Visitor Identification
- AI Agents
- Go-To-Market
- MCP
- Lead Generation
- CRM
website: https://warmly.ai
---

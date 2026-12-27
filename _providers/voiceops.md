---
access_model:
  confidence: high
  label: Sales-led
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.voiceops.com/schedule-a-demo
  - https://www.voiceops.com/sitemap.xml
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
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Live first-party remote Model Context Protocol server operated by VoiceOps. JSON-RPC 2.0 over HTTP (streamable HTTP transport), authenticated with a VoiceOps API key sent in the Authorization header. '
  name: VoiceOps MCP Server
  slug: voiceops-mcp-server
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://www.voiceops.com/
- group: company
  title: ''
  type: Blog
  url: https://www.voiceops.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.voiceops.com/contact
- group: start
  title: ''
  type: Login
  url: https://app.voiceops.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voiceops.com/voiceops-site-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voiceops.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/voiceops/mcp/voiceops-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voiceops-mcp.yml
- group: auth
  href: https://artifacts.apis.io/voiceops/authentication/voiceops-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voiceops-authentication.yml
- group: auth
  href: https://artifacts.apis.io/voiceops/scopes/voiceops-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/voiceops-scopes.yml
- group: agent
  href: https://artifacts.apis.io/voiceops/well-known/voiceops-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voiceops-well-known.yml
- group: auth
  title: ''
  type: SecurityTxt
  url: https://app.voiceops.com/.well-known/security.txt
- group: auth
  title: ''
  type: Security
  url: https://app.voiceops.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/voiceops/security/voiceops-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voiceops-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.voiceops.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.voiceops.com/
- group: design
  href: https://artifacts.apis.io/voiceops/conformance/voiceops-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voiceops-conformance.yml
- group: auth
  href: https://artifacts.apis.io/voiceops/security/voiceops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voiceops-domain-security.yml
- group: design
  href: https://artifacts.apis.io/voiceops/errors/voiceops-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voiceops-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voiceops/conventions/voiceops-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voiceops-conventions.yml
- group: design
  href: https://artifacts.apis.io/voiceops/lifecycle/voiceops-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voiceops-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/voiceops/rate-limits/voiceops-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voiceops-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/voiceops/plans/voiceops-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voiceops-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/voiceops/llms/voiceops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voiceops-llms.txt
- group: commercial
  href: https://artifacts.apis.io/voiceops/terms/voiceops-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voiceops-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voiceops/privacy/voiceops-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voiceops-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voiceops/eligibility/voiceops-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voiceops-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/voiceops/ai-preferences/voiceops-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/voiceops-ai-preferences.yml
created: '2026-07-17'
description: VoiceOps is an AI agent platform that analyzes customer conversations across calls, email, SMS, and chat and turns them into structured business intelligence — transcription and analysis in 120+ languages, CRM enrichment, lead scoring, compliance monitoring, competitive intelligence, and churn detection for high-velocity sales, CX, and operations teams. It pipes structured conversation records into Salesforce, HubSpot, Genesys, Five9, Snowflake, Power BI, Slack, Teams, and webhooks. Backed by Bain Capital Ventures. VoiceOps operates a live first-party remote MCP server at mcp.voiceops.com authenticated with an API key, but publishes no developer portal, API reference, OpenAPI, or SDK of any kind — the MCP endpoint is reachable by an agent today yet discoverable by none, and there is no published way to obtain the key it requires. A previously documented Call Integration API and Reporting API knowledge base is offline, and the live api.voiceops.com host backs the app.voiceops.com
  application.
image: https://cdn.prod.website-files.com/677e212e69df600d0a08b485/678abf9aa13aa718ca1f779f_voiceops_favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.voiceops.com over HTTP requiring an API key.
  name: VoiceOps MCP Server
  slug: voiceops
modified: '2026-08-14'
name: VoiceOps
nav: Providers
network: true
overview: 'VoiceOps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, Conversation Intelligence, Call Center, and Sales Coaching.


  VoiceOps'' developer surface includes engineering blog, support, authentication, and 24 more developer resources.'
plans:
- name: VoiceOps Plans Pricing
  plan_count: 0
  slug: voiceops-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: VoiceOps Rate Limits
  slug: voiceops-rate-limits
scopes:
- name: VoiceOps Scopes
  scope_count: 6
  slug: voiceops-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    base: 25.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.99
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 78.3
    operational_transparency: 4.8
  previous_composite: 29.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voiceops/voiceops-2026-09-02T170208.png
security:
- kind: authentication
  name: VoiceOps Authentication
  slug: voiceops-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: VoiceOps Domain Security
  slug: voiceops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VoiceOps Vulnerability Disclosure
  slug: voiceops-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: VoiceOps Trust Center
  slug: voiceops-trust-center
  summary_line: SOC 2, HIPAA, PCI DSS
slug: voiceops
tags:
- Company
- Ai Apps
- Conversation Intelligence
- Call Center
- Sales Coaching
- Customer Experience
- Artificial Intelligence
- Speech Analytics
- MCP
- Agents
website: https://www.voiceops.com/
---

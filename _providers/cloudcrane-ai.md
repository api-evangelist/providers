---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
  score: 29.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP) that people add to Claude, ChatGPT, Gemini, Cursor and other MCP clients as a connector, signing in with OAuth (scopes apps:read, apps:write). Its README documents '
  name: CloudCrane MCP Server
  slug: cloudcrane-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/cloudcrane-ai/rate-limits/cloudcrane-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudcrane-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cloudcrane-ai/plans/cloudcrane-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudcrane-ai-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/cloudcrane-ai/cli/cloudcrane-ai-cli.yml
  title: ''
  type: CLI
  url: cli/cloudcrane-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/cloudcrane-ai/conventions/cloudcrane-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudcrane-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cloudcrane-ai/authentication/cloudcrane-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudcrane-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloudcrane-ai/scopes/cloudcrane-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloudcrane-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/cloudcrane-ai/lifecycle/cloudcrane-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudcrane-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudcrane-ai/errors/cloudcrane-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudcrane-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cloudcrane-ai/conformance/cloudcrane-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudcrane-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudcrane-ai/llms/cloudcrane-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudcrane-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloudcrane-ai/mcp/cloudcrane-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudcrane-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cloudcrane-ai/well-known/cloudcrane-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudcrane-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudcrane-ai/hosts/cloudcrane-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudcrane-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/cloudcrane-ai/integrations/cloudcrane-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cloudcrane-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudcrane-ai/vendors/cloudcrane-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudcrane-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cloudcrane-ai/security/cloudcrane-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudcrane-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudcrane.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://cloudcrane.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://cloudcrane.ai/docs
- group: start
  title: ''
  type: Login
  url: https://cloudcrane.ai/app/
- group: operate
  title: ''
  type: Support
  url: https://cloudcrane.ai/faq
- group: auth
  title: ''
  type: Security
  url: https://cloudcrane.ai/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloudcrane.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudcrane.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudcrane.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cloudcrane-dev
- group: company
  title: ''
  type: About
  url: https://cloudcrane.ai/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cloudcrane-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/CloudCrane_AI
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/CCywxD8UUb
- group: other
  title: ''
  type: Email
  url: mailto:support@cloudcrane.ai
- group: commercial
  href: https://artifacts.apis.io/cloudcrane-ai/terms/cloudcrane-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudcrane-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudcrane-ai/privacy/cloudcrane-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudcrane-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudcrane-ai/eligibility/cloudcrane-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudcrane-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloudcrane-ai/ai-preferences/cloudcrane-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudcrane-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloudcrane-ai/data-license/cloudcrane-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudcrane-ai-data-license.yml
created: '2026-11-04'
description: CloudCrane (cloudcrane.ai) lets people build their own personal phone apps by asking their AI assistant. Users connect CloudCrane to Claude, ChatGPT or another assistant as a remote MCP connector (https://cloudcrane.ai/api/apps/mcp), describe the app they want in chat, and get an installable app on their home screen within minutes, with no app store, offline support and data kept on the phone. Apps can be shared, remixed and explored in a public catalog. For developers it offers Blackbox, a free MIT-licensed tool that turns an existing app into a code-free CloudCrane app spec. Founded by siblings Saumya (CEO) and Chirag (CTO).
image: https://cloudcrane.ai/og-image.png
json_schemas:
- name: CloudCrane app spec v1
  property_count: 15
  slug: cloudcrane-ai-app-spec-v1
layout: provider
mcp_servers:
- description: Remote MCP server at cloudcrane.ai over streamable HTTP requiring OAuth; 16 tools listed.
  name: CloudCrane MCP
  slug: cloudcrane-mcp
modified: '2026-11-04'
name: CloudCrane
nav: Providers
network: true
overview: 'CloudCrane is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Assistant, MCP, Mobile App, and No-Code.


  CloudCrane''s developer surface includes CLI, authentication, documentation, getting-started guide, support, and 31 more developer resources.'
plans:
- name: CloudCrane Plans Pricing
  plan_count: 1
  slug: cloudcrane-ai-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: CloudCrane Rate Limits
  slug: cloudcrane-ai-rate-limits
scopes:
- name: CloudCrane Scopes
  scope_count: 2
  slug: cloudcrane-ai-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.51
      facet: regulatory
      mean: 17.9
      score: 34.6
      weight: 0.15
    base: 39.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.25
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.0
    catalog_earned_first_party: 16.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 14.3
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CloudCrane Authentication
  slug: cloudcrane-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CloudCrane Domain Security
  slug: cloudcrane-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloudcrane-ai
tags:
- Company
- AI Assistant
- MCP
- Mobile App
- No-Code
- App Builder
- Progressive Web Apps
website: https://cloudcrane.ai/
---

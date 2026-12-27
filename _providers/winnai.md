---
access_model:
  confidence: high
  label: Paid · Requires approval
  onboarding: approval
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
    error_semantics: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A live remote Model Context Protocol endpoint serving WINN.AI conversation data to agents. It is published nowhere on the company''s website — it was found by probing RFC 9728 OAuth protected-resource '
  name: WINN.AI MCP API
  slug: mcp
artifact_total: 8
common:
- group: company
  title: ''
  type: Blog
  url: https://winn.ai/press/
- group: company
  title: ''
  type: Website
  url: https://www.winn.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://winn.ai/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://winn.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://winn.ai/web-terms-and-conditions/
- group: start
  title: ''
  type: Login
  url: https://app.winn.ai/
- group: auth
  href: https://artifacts.apis.io/winnai/security/winnai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/winnai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.winn.ai/
- group: auth
  href: https://artifacts.apis.io/winnai/security/winnai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/winnai-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://winn.ai/support/
- group: agent
  href: https://artifacts.apis.io/winnai/mcp/winnai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/winnai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/winnai/well-known/winnai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/winnai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/winnai/authentication/winnai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/winnai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/winnai/scopes/winnai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/winnai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/winnai/rate-limits/winnai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/winnai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/winnai/errors/winnai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/winnai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/winnai/conventions/winnai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/winnai-conventions.yml
- group: design
  href: https://artifacts.apis.io/winnai/lifecycle/winnai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/winnai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/winnai/conformance/winnai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/winnai-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/winnai/plans/winnai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/winnai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/winnai/llms/winnai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/winnai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/winnai/terms/winnai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/winnai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/winnai/privacy/winnai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/winnai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/winnai/compliance/winnai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/winnai-compliance.yml
- group: other
  href: https://artifacts.apis.io/winnai/eligibility/winnai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/winnai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/winnai/ai-preferences/winnai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/winnai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/winnai/data-license/winnai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/winnai-data-license.yml
created: '2026-07-17'
description: Winn.ai is an AI-powered revenue execution platform for B2B sales teams that joins live sales calls to provide real-time playbook guidance, coach representatives on messaging and objection handling, and automate administrative work such as meeting note-taking, follow-up drafting, and CRM data entry. The product sits on top of a team's existing sales stack and reports outcomes including higher playbook adoption, dramatically higher CRM fill rates, and a large reduction in post-call admin work. Winn.ai is a privately held company backed by Insight Partners. WINN.AI sells API access as an Enterprise-plan feature ("Get conversation data and AI insights, in any tool") and runs a live, undocumented remote Model Context Protocol server at https://app.winn.ai/mcp, discovered through the RFC 9728 OAuth protected-resource metadata it publishes; the endpoint is gated by OAuth 2.0 authorization code with PKCE and advertises a single read-only scope, sessions:read. There is no developer
  portal, API reference, OpenAPI document, SDK, CLI, webhook catalog, status page or changelog, and both pricing tiers are sales-gated. The company operates a Vanta-hosted trust center covering SOC 2, ISO 27001 and GDPR.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/winnai.png
layout: provider
mcp_servers:
- description: WINN.AI publishes a remote Model Context Protocol endpoint at https://app.winn.ai/mcp. Its existence is not documented on the marketing site or in any developer portal — it was discovered by probing R
  name: WINN.AI MCP Server
  slug: winn-ai-mcp-server
modified: '2026-10-06'
name: Winn.ai
nav: Providers
network: true
overview: 'Winn.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Artificial Intelligence, Revenue, and CRM.


  Winn.ai''s developer surface includes engineering blog, pricing, support, authentication, and 23 more developer resources.'
plans:
- name: Winn.ai Plans Pricing
  plan_count: 2
  slug: winnai-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Winn.ai Rate Limits
  slug: winnai-rate-limits
scopes:
- name: Winn.ai Scopes
  scope_count: 2
  slug: winnai-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    base: 32.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.82
  coverage:
    artifact_dirs: 23
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 19.0
  previous_composite: 34.8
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
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/winnai/winnai-2026-09-02T170810.png
security:
- kind: authentication
  name: Winn.ai Authentication
  slug: winnai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Winn.ai Domain Security
  slug: winnai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Winn.ai Trust Center
  slug: winnai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: winnai
tags:
- Company
- Sales
- Artificial Intelligence
- Revenue
- CRM
- Sales Enablement
- Conversation Intelligence
- Productivity
website: https://www.winn.ai/
---

---
access_model:
  confidence: medium
  label: Sales-gated with self-service trial
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.deepip.ai/trial
  - https://www.deepip.ai/self-service-payment
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'A remote Model Context Protocol server operated by DeepIP at https://app.deepip.ai/mcp, letting an MCP-capable agent act inside a DeepIP tenant on behalf of a signed-in user. It is protected by OAuth '
  name: DeepIP MCP Server
  slug: deepip-mcp-server
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://www.deepip.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.deepip.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.deepip.ai/contact
- group: auth
  href: https://artifacts.apis.io/deepip/security/deepip-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/deepip-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.deepip.ai/
- group: design
  href: https://artifacts.apis.io/deepip/conformance/deepip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deepip-conformance.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deepip.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deepip.ai/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://www.deepip.ai/trial
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deepip-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.deepip.ai
- group: design
  href: https://artifacts.apis.io/deepip/lifecycle/deepip-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deepip-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/deepip/mcp/deepip-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deepip-mcp.yml
- group: auth
  href: https://artifacts.apis.io/deepip/authentication/deepip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deepip-authentication.yml
- group: auth
  href: https://artifacts.apis.io/deepip/scopes/deepip-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/deepip-scopes.yml
- group: design
  href: https://artifacts.apis.io/deepip/errors/deepip-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/deepip-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deepip/conventions/deepip-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deepip-conventions.yml
- group: operate
  href: https://artifacts.apis.io/deepip/rate-limits/deepip-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deepip-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/deepip/plans/deepip-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deepip-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/deepip/well-known/deepip-app-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/deepip-app-robots.txt
- group: agent
  href: https://artifacts.apis.io/deepip/well-known/deepip-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deepip-well-known.yml
- group: agent
  href: https://artifacts.apis.io/deepip/llms/deepip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deepip-llms.txt
- group: auth
  href: https://artifacts.apis.io/deepip/security/deepip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepip-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/deepip/terms/deepip-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deepip-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deepip/privacy/deepip-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deepip-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deepip/compliance/deepip-compliance.yml
  title: ''
  type: Attestations
  url: compliance/deepip-compliance.yml
- group: other
  href: https://artifacts.apis.io/deepip/eligibility/deepip-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deepip-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/deepip/ai-preferences/deepip-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/deepip-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/deepip/data-license/deepip-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/deepip-data-license.yml
created: '2026-07-17'
description: DeepIP is an AI-powered patent intelligence platform that streamlines the full patent lifecycle for intellectual-property professionals, automating repetitive work while keeping a human in the loop. It supports invention capture, patentability assessment, patent drafting and drawings generation, AI review, prosecution support, freedom-to-operate (FTO) and invalidity searches, portfolio and landscape intelligence, and agentic prior-art search. DeepIP embeds directly into Microsoft Word, IP management systems, and the web browser, and works across chemistry, biology, software, mechanical, and electronic domains and multiple patent jurisdictions (USPTO, EPO, PCT, UKIPO, CNIPA, KIPO, and others). The company operates a zero-data-retention policy on Microsoft Azure across separate EU and US stacks, and holds SOC 2 Type II, ISO 27001, ISO 42001, HIPAA, and GDPR compliance. DeepIP runs a remote, OAuth-protected Model Context Protocol server at app.deepip.ai/mcp; its REST API reference
  sits behind a ReadMe login. DeepIP is backed by Balderton Capital.
image: https://cdn.prod.website-files.com/655793df06a490569c80c9da/656dfeb7474277cde1d95475_Webclip.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.deepip.ai over HTTP requiring OAuth.
  name: DeepIP MCP Server
  slug: deepip
modified: '2026-08-17'
name: DeepIP
nav: Providers
network: true
overview: 'DeepIP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Intellectual Property, Patents, Legal Tech, and Artificial Intelligence.


  DeepIP''s developer surface includes engineering blog, support, signup flow, authentication, and 25 more developer resources.'
plans:
- name: DeepIP Plans Pricing
  plan_count: 0
  slug: deepip-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: DeepIP Rate Limits
  slug: deepip-rate-limits
scopes:
- name: DeepIP Scopes
  scope_count: 14
  slug: deepip-scopes
  summary_line: 14 scopes · authorizationCode
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    base: 27.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.72
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 19.0
  previous_composite: 29.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/deepip/deepip-2026-07-25T211555.png
security:
- kind: authentication
  name: DeepIP Authentication
  slug: deepip-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: DeepIP Domain Security
  slug: deepip-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: DeepIP Trust Center
  slug: deepip-trust-center
  summary_line: SOC 2 Type II, ISO 27001, ISO 42001, HIPAA, GDPR
slug: deepip
tags:
- Company
- Intellectual Property
- Patents
- Legal Tech
- Artificial Intelligence
- Patent Drafting
- IP Management
- Document Automation
- Security
- MCP
- Agents
- Prior Art Search
website: https://www.deepip.ai/
---

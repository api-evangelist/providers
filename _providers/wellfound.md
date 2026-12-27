---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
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
api_count: 2
apis:
- description: Remote MCP server exposing a recruiter's inbound job applications to an agent, and letting it accept or reject them. Named "Wellfound recruiter applications" in its own RFC 9728 protected-resource doc
  name: Wellfound Applications MCP
  slug: wellfound-applications-mcp
- description: Remote MCP server for Wellfound Reach, the AI sourcing product. Seven scopes across four resources - projects:read, agents:read, agents:write, candidates:read, candidates:write, company_lists:read, co
  name: Wellfound Reach MCP
  slug: wellfound-reach-mcp
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://wellfound.com/
- group: operate
  title: ''
  type: Support
  url: https://help.wellfound.com/
- group: company
  title: ''
  type: Blog
  url: https://wellfound.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://wellfound.com/blog.rss
- group: commercial
  title: ''
  type: Pricing
  url: https://wellfound.com/recruit/pricing
- group: start
  title: ''
  type: SignUp
  url: https://wellfound.com/jobs/signup
- group: start
  title: ''
  type: Login
  url: https://wellfound.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wellfound.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wellfound.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wellfound.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.wellfound.ai/
- group: agent
  href: https://artifacts.apis.io/wellfound/mcp/wellfound-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wellfound-mcp.yml
- group: auth
  href: https://artifacts.apis.io/wellfound/authentication/wellfound-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wellfound-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wellfound/scopes/wellfound-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wellfound-scopes.yml
- group: agent
  href: https://artifacts.apis.io/wellfound/well-known/wellfound-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wellfound-well-known.yml
- group: auth
  href: https://artifacts.apis.io/wellfound/well-known/wellfound-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wellfound-security.txt
- group: auth
  href: https://artifacts.apis.io/wellfound/security/wellfound-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wellfound-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wellfound/security/wellfound-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wellfound-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wellfound/security/wellfound-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellfound-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wellfound/security/wellfound-trust-center.yml
  title: ''
  type: Compliance
  url: security/wellfound-trust-center.yml
- group: design
  href: https://artifacts.apis.io/wellfound/conformance/wellfound-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wellfound-conformance.yml
- group: design
  href: https://artifacts.apis.io/wellfound/conventions/wellfound-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wellfound-conventions.yml
- group: design
  href: https://artifacts.apis.io/wellfound/errors/wellfound-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wellfound-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wellfound/lifecycle/wellfound-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wellfound-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/wellfound/plans/wellfound-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wellfound-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wellfound/rate-limits/wellfound-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wellfound-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/wellfound/packages/wellfound-packages.yml
  title: ''
  type: Packages
  url: packages/wellfound-packages.yml
- group: agent
  href: https://artifacts.apis.io/wellfound/llms/wellfound-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wellfound-llms.txt
- group: commercial
  href: https://artifacts.apis.io/wellfound/terms/wellfound-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wellfound-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wellfound/privacy/wellfound-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wellfound-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wellfound/compliance/wellfound-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wellfound-compliance.yml
- group: other
  href: https://artifacts.apis.io/wellfound/eligibility/wellfound-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wellfound-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wellfound/ai-preferences/wellfound-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wellfound-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wellfound/data-license/wellfound-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wellfound-data-license.yml
created: '2026-09-04'
description: Wellfound (formerly AngelList Talent) is a startup hiring marketplace and AI recruiting platform operating wellfound.com, the Wellfound Reach AI sourcing product and the Autopilot managed-recruiting service. Its entire public machine-readable API surface is two OAuth-protected Model Context Protocol servers - https://wellfound.com/api/mcp for recruiter applications and https://reach.wellfound.com/mcp for Reach projects, sourcing agents, candidates and company lists - discovered from a complete RFC 8414 / RFC 9728 / OpenID Connect discovery stack and verified by probe. Wellfound publishes no OpenAPI document, no public GraphQL endpoint, no REST reference and no developer portal, so the discovery documents are the only published description of how to integrate.
image: https://reach.wellfound.com/assets/marketing/og/homepage-2fb80e2936cb06211fa7702e4b089510c772d1b887166b884b4720f73445e875.png
layout: provider
mcp_servers:
- description: Wellfound runs TWO separate first-party hosted MCP servers, each with its own OAuth authorization server, its own scope vocabulary and its own protected-resource document. Neither is documented on any
  name: Wellfound MCP servers
  slug: wellfound-mcp-servers
modified: '2026-09-04'
name: Wellfound
nav: Providers
network: true
overview: 'Wellfound is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, Hiring, Talent, Human Resources, and Applicant Tracking.


  Wellfound''s developer surface includes support, engineering blog, pricing, signup flow, authentication, and 29 more developer resources.'
plans:
- name: Wellfound Plans Pricing
  plan_count: 0
  slug: wellfound-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Wellfound Rate Limits
  slug: wellfound-rate-limits
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.06
      facet: regulatory
      mean: 18.8
      score: 45.9
      weight: 0.15
    base: 29.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.51
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 23.8
  previous_composite: 33.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wellfound Authentication
  slug: wellfound-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wellfound Domain Security
  slug: wellfound-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wellfound Vulnerability Disclosure
  slug: wellfound-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Wellfound Trust Center
  slug: wellfound-trust-center
  summary_line: SOC 2
slug: wellfound
tags:
- Recruiting
- Hiring
- Talent
- Human Resources
- Applicant Tracking
- Job Board
- Startups
- MCP
- Agent-Native
- OAuth
- AI Sourcing
- Authentication
website: https://wellfound.com/
---

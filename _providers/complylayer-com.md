---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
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
- description: Remote MCP server (Streamable HTTP) that connects Claude, Claude Code, Cursor or any MCP client to a ComplyLayer workspace, with OAuth 2.1 sign-in (PKCE) or a personal token. Documented tools are get_
  name: ComplyLayer MCP Server
  slug: complylayer-mcp-server
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/complylayer-com/plans/complylayer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/complylayer-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/complylayer-com/conventions/complylayer-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/complylayer-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://complylayer.com/security
- group: auth
  href: https://artifacts.apis.io/complylayer-com/authentication/complylayer-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/complylayer-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/complylayer-com/scopes/complylayer-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/complylayer-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/complylayer-com/lifecycle/complylayer-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/complylayer-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/complylayer-com/conformance/complylayer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/complylayer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/complylayer-com/llms/complylayer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/complylayer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/complylayer-com/mcp/complylayer-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/complylayer-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/complylayer-com/well-known/complylayer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/complylayer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/complylayer-com/hosts/complylayer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/complylayer-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/complylayer-com/integrations/complylayer-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/complylayer-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/complylayer-com/vendors/complylayer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/complylayer-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://complylayer.com/cursor
- group: auth
  href: https://artifacts.apis.io/complylayer-com/security/complylayer-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/complylayer-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/complylayer-com/security/complylayer-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/complylayer-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/complylayer-com/security/complylayer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complylayer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://complylayer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://complylayer.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://complylayer.com/pricing
- group: auth
  title: ''
  type: Security
  url: https://complylayer.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://complylayer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://complylayer.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.complylayer.com/register
- group: start
  title: ''
  type: Login
  url: https://app.complylayer.com/login
- group: agent
  title: ''
  type: LLMsTxt
  url: https://complylayer.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/complylayer
- group: other
  title: ''
  type: X
  url: https://x.com/complylayer
- group: commercial
  href: https://artifacts.apis.io/complylayer-com/terms/complylayer-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/complylayer-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/complylayer-com/privacy/complylayer-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/complylayer-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/complylayer-com/compliance/complylayer-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/complylayer-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/complylayer-com/eligibility/complylayer-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/complylayer-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/complylayer-com/ai-preferences/complylayer-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/complylayer-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/complylayer-com/data-license/complylayer-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/complylayer-com-data-license.yml
created: '2026-11-04'
description: ComplyLayer (ComplyLayer, Inc.) is an AI compliance and governance platform for startups and SMBs (10-500 employees). It inventories every AI tool and AI use case in a company, classifies risk under the EU AI Act, generates compliance documents, collects staff acknowledgements, produces audit reports and a trust portal, and covers NIST AI RMF, ISO/IEC 42001, GDPR and US privacy rules. A free plan has no time limit; Premium ($149/month) adds daily controls, AI monitoring and risk alerts. It ships an MCP server connector for Claude, Claude Code and Cursor.
image: https://complylayer.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.complylayer.com over streamable HTTP requiring OAuth; 10 tools listed.
  name: ComplyLayer MCP Server
  slug: complylayer-mcp-server
modified: '2026-11-04'
name: ComplyLayer
nav: Providers
network: true
overview: 'ComplyLayer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Governance, Compliance, EU AI Act, and Risk Management.


  ComplyLayer''s developer surface includes authentication, getting-started guide, documentation, pricing, signup flow, and 29 more developer resources.'
plans:
- name: ComplyLayer Plans Pricing
  plan_count: 3
  slug: complylayer-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: ComplyLayer Rate Limits
  slug: complylayer-com-rate-limits
scopes:
- name: ComplyLayer Scopes
  scope_count: 1
  slug: complylayer-com-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 36.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ComplyLayer Authentication
  slug: complylayer-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ComplyLayer Domain Security
  slug: complylayer-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ComplyLayer Vulnerability Disclosure
  slug: complylayer-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ComplyLayer Trust Center
  slug: complylayer-com-trust-center
  summary_line: GDPR
slug: complylayer-com
tags:
- Company
- AI Governance
- Compliance
- EU AI Act
- Risk Management
- GDPR
- MCP
- Privacy
website: https://complylayer.com/
---

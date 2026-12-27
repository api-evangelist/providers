---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP, OAuth 2.1 via clerk.counselaudit.com) that lets Claude or ChatGPT find, read and audit outside counsel invoices, decide flags, approve, reject or mark invoices paid
  name: CounselAudit MCP Connector
  slug: counselaudit-mcp-connector
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/counselaudit-com/rate-limits/counselaudit-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/counselaudit-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/counselaudit-com/plans/counselaudit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/counselaudit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/counselaudit-com/conventions/counselaudit-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/counselaudit-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/counselaudit-com/authentication/counselaudit-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/counselaudit-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/counselaudit-com/scopes/counselaudit-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/counselaudit-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/counselaudit-com/lifecycle/counselaudit-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/counselaudit-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/counselaudit-com/conformance/counselaudit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/counselaudit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/counselaudit-com/llms/counselaudit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/counselaudit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/counselaudit-com/well-known/counselaudit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/counselaudit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/counselaudit-com/hosts/counselaudit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/counselaudit-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/counselaudit-com/integrations/counselaudit-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/counselaudit-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/counselaudit-com/vendors/counselaudit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/counselaudit-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/counselaudit-com/security/counselaudit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/counselaudit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.counselaudit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.counselaudit.com/guides/
- group: agent
  title: ''
  type: MCPServer
  url: https://www.counselaudit.com/mcp.html
- group: build
  title: ''
  type: Integrations
  url: https://www.counselaudit.com/integrations.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.counselaudit.com/pricing.html
- group: start
  title: ''
  type: SignUp
  url: https://app.counselaudit.com/sign-up
- group: auth
  title: ''
  type: Security
  url: https://www.counselaudit.com/security.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.counselaudit.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.counselaudit.com/privacy.html
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://www.counselaudit.com/dpa.html
- group: company
  title: ''
  type: About
  url: https://www.counselaudit.com/about.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/counselaudit-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/counselaudit
- group: commercial
  href: https://artifacts.apis.io/counselaudit-com/terms/counselaudit-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/counselaudit-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/counselaudit-com/privacy/counselaudit-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/counselaudit-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/counselaudit-com/eligibility/counselaudit-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/counselaudit-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/counselaudit-com/ai-preferences/counselaudit-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/counselaudit-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/counselaudit-com/data-license/counselaudit-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/counselaudit-com-data-license.yml
created: '2026-11-04'
description: CounselAudit (CounselAudit.ai, operated by CounselAudit Inc.) is AI-powered legal bill review and legal spend management software for in-house legal and finance teams. It runs 50+ automated checks on outside counsel invoices, enforces outside counsel guidelines, flags issues such as overstaffed meetings and partner rates on associate work, and drafts firm response letters. It also offers an MCP Connector that lets Claude or ChatGPT audit invoices, resolve flags and record WIP conversationally (a paid add-on for Starter and Professional plans).
image: https://www.counselaudit.com/assets/og/default.png
layout: provider
mcp_servers:
- description: MCP Connector product page (Claude / ChatGPT); no public endpoint URL is published on the page.
  name: CounselAudit MCP Server
  slug: mcp-html
- description: 'Official remote MCP server from CounselAudit Inc. for legal bill review and outside counsel guideline enforcement. Find, read and audit invoices against a guideline set, decide flags, approve, reject '
  name: CounselAudit MCP Connector
  slug: com-counselaudit-counselaudit
modified: '2026-11-04'
name: CounselAudit
nav: Providers
network: true
overview: 'CounselAudit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Legal Billing, Invoice Review, and E-Billing.


  CounselAudit''s developer surface includes authentication, documentation, pricing, signup flow, and 27 more developer resources.'
plans:
- name: CounselAudit Plans Pricing
  plan_count: 3
  slug: counselaudit-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: CounselAudit Rate Limits
  slug: counselaudit-com-rate-limits
scopes:
- name: CounselAudit Scopes
  scope_count: 6
  slug: counselaudit-com-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    base: 32.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.63
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 35.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CounselAudit Authentication
  slug: counselaudit-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CounselAudit Domain Security
  slug: counselaudit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: counselaudit-com
tags:
- Company
- Legal Tech
- Legal Billing
- Invoice Review
- E-Billing
- Outside Counsel Guidelines
- Artificial Intelligence
- MCP
website: https://www.counselaudit.com/
---

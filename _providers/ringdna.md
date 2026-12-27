---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Programmatic entry points into the Guided Selling managed package for completing participant actions, skipping (deferring) participant actions, and creating sequence-independent quick actions. These a
  name: RingDNA Guided Selling API
  slug: guided-selling-api
- description: A live, remotely hosted Model Context Protocol server operated by Revenue.io at https://app.ringdna.com/mcp. An MCP client can POST to it today with no local install. It is protected by OAuth 2.1 with
  name: RingDNA MCP Server
  slug: mcp-server
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/ringdna/security/ringdna-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ringdna-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ringdna/security/ringdna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ringdna-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.revenue.io
- group: docs
  title: ''
  type: Documentation
  url: https://support.revenue.io/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ringdna
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/revenueio
- group: company
  title: ''
  type: Blog
  url: https://www.revenue.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.revenue.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.revenue.io
- group: other
  title: ''
  type: X
  url: https://twitter.com/revenue_io
- group: commercial
  href: https://artifacts.apis.io/ringdna/plans/ringdna-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ringdna-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ringdna/rate-limits/ringdna-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ringdna-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ringdna/finops/ringdna-finops.yml
  title: ''
  type: FinOps
  url: finops/ringdna-finops.yml
- group: agent
  href: https://artifacts.apis.io/ringdna/mcp/ringdna-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ringdna-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ringdna/llms/ringdna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ringdna-llms.txt
- group: agent
  href: https://artifacts.apis.io/ringdna/well-known/ringdna-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ringdna-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ringdna/authentication/ringdna-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ringdna-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ringdna/scopes/ringdna-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ringdna-scopes.yml
- group: build
  href: https://artifacts.apis.io/ringdna/packages/ringdna-packages.yml
  title: ''
  type: Packages
  url: packages/ringdna-packages.yml
- group: design
  href: https://artifacts.apis.io/ringdna/conformance/ringdna-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ringdna-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.revenue.io/security
- group: design
  href: https://artifacts.apis.io/ringdna/errors/ringdna-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ringdna-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ringdna/lifecycle/ringdna-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ringdna-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ringdna/changelog/ringdna-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ringdna-changelog.yml
- group: design
  href: https://artifacts.apis.io/ringdna/data-model/ringdna-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ringdna-data-model.yml
- group: design
  href: https://artifacts.apis.io/ringdna/conventions/ringdna-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ringdna-conventions.yml
- group: start
  href: https://artifacts.apis.io/ringdna/sandbox/ringdna-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ringdna-sandbox.yml
- group: docs
  title: ''
  type: APIReference
  url: https://support.revenue.io/guided-selling/salesforce-administration/api-endpoints/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.revenue.io/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://support.revenue.io
- group: start
  title: ''
  type: SignUp
  url: https://app.revenue.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.revenue.io/msa
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.revenue.io/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/ringdna/terms/ringdna-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ringdna-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ringdna/compliance/ringdna-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ringdna-compliance.yml
- group: other
  href: https://artifacts.apis.io/ringdna/eligibility/ringdna-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ringdna-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ringdna/ai-preferences/ringdna-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ringdna-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ringdna/data-license/ringdna-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ringdna-data-license.yml
created: '2026-06-13'
description: RingDNA (now Revenue.io) is an intelligent revenue platform providing REST APIs for sales dialing, call recording, conversation analytics, real-time coaching, and CRM integration. The platform is 100% Salesforce-native and serves revenue teams with AI-driven sales engagement, guided selling cadences, conversation intelligence, and revenue orchestration capabilities including the RingDNA Dialer, Moments real-time guidance, and Guided Selling API endpoints.
finops:
- has_sources: true
  method: derived
  name: RingDNA Finops
  primary_unit: ''
  service_category: ''
  slug: ringdna-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ringdna.png
layout: provider
mcp_servers:
- description: 'Revenue.io (formerly RingDNA) operates a live, remotely-hosted Model Context Protocol server at https://app.ringdna.com/mcp. It is a real agent surface: an MCP client can POST to it today without any '
  name: RingDNA / Revenue.io MCP Server
  slug: ringdna
modified: '2026-08-14'
name: RingDNA
nav: Providers
network: true
overview: 'RingDNA is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Sales Engagement, Conversation Intelligence, Sales Dialing, Call Recording, and Revenue Orchestration.


  RingDNA''s developer surface includes documentation, engineering blog, pricing, authentication, changelog, sandbox, API reference, and 31 more developer resources.'
plans:
- name: RingDNA Plans Pricing
  plan_count: 3
  slug: ringdna-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: RingDNA Rate Limits
  slug: ringdna-rate-limits
scopes:
- name: RingDNA Scopes
  scope_count: 4
  slug: ringdna-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    base: 36.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.54
  coverage:
    artifact_dirs: 30
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 39.5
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
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ringdna/ringdna-2026-06-20T193122.png
security:
- kind: authentication
  name: RingDNA Authentication
  slug: ringdna-authentication
  summary_line: oauth2/apiKey · 3 schemes
- kind: domain-security
  name: RingDNA Domain Security
  slug: ringdna-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: RingDNA Trust Center
  slug: ringdna-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: ringdna
tags:
- Sales Engagement
- Conversation Intelligence
- Sales Dialing
- Call Recording
- Revenue Orchestration
- CRM Integration
- Salesforce
- AI Coaching
- Sales Automation
website: https://www.revenue.io
---

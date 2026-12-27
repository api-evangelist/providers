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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    oss_license_coverage: full
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Segment-compatible event tracking API for capturing B2B customer journey events. Server-side events are POSTed as a batch to the HTTP endpoint with HTTP Basic auth (source API key as username, empty p
  name: Dreamdata Event Tracking API
  slug: dreamdata-event-tracking-api
artifact_total: 15
asyncapis:
- description: ''
  name: Dreamdata Webhook Syncs
  slug: dreamdata-webhook-syncs
common:
- group: company
  title: ''
  type: Website
  url: https://dreamdata.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.dreamdata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dreamdata.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.dreamdata.io/client-side/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.dreamdata.io/
- group: company
  title: ''
  type: Blog
  url: https://dreamdata.io/blog
- group: operate
  title: ''
  type: Support
  url: https://dreamdata.io/support
- group: commercial
  title: ''
  type: Pricing
  url: https://dreamdata.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.dreamdata.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dreamdata.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dreamdata.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dreamdata-io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dreamdata.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.dreamdata.io/
- group: auth
  title: ''
  type: Compliance
  url: https://dreamdata.io/security
- group: auth
  title: ''
  type: Security
  url: https://dreamdata.io/security/bounty-program
- group: auth
  href: https://artifacts.apis.io/dreamdata/security/dreamdata-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dreamdata-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dreamdata/security/dreamdata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreamdata-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dreamdata/mcp/dreamdata-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dreamdata-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dreamdata/llms/dreamdata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dreamdata-llms.txt
- group: agent
  href: https://artifacts.apis.io/dreamdata/well-known/dreamdata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dreamdata-well-known.yml
- group: build
  href: https://artifacts.apis.io/dreamdata/packages/dreamdata-packages.yml
  title: ''
  type: Packages
  url: packages/dreamdata-packages.yml
- group: build
  href: https://artifacts.apis.io/dreamdata/packages/dreamdata-packages.yml
  title: ''
  type: SDKs
  url: packages/dreamdata-packages.yml
- group: auth
  href: https://artifacts.apis.io/dreamdata/authentication/dreamdata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dreamdata-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dreamdata/scopes/dreamdata-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dreamdata-scopes.yml
- group: design
  href: https://artifacts.apis.io/dreamdata/conventions/dreamdata-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dreamdata-conventions.yml
- group: design
  href: https://artifacts.apis.io/dreamdata/conformance/dreamdata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dreamdata-conformance.yml
- group: design
  href: https://artifacts.apis.io/dreamdata/asyncapi/dreamdata-webhook-syncs.yml
  title: ''
  type: Webhooks
  url: asyncapi/dreamdata-webhook-syncs.yml
- group: design
  href: https://artifacts.apis.io/dreamdata/data-model/dreamdata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dreamdata-data-model.yml
- group: design
  href: https://artifacts.apis.io/dreamdata/lifecycle/dreamdata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dreamdata-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dreamdata/errors/dreamdata-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dreamdata-error-codes.yml
- group: commercial
  href: https://artifacts.apis.io/dreamdata/plans/dreamdata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dreamdata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dreamdata/rate-limits/dreamdata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dreamdata-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/dreamdata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/dreamdata/terms/dreamdata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dreamdata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dreamdata/compliance/dreamdata-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dreamdata-compliance.yml
- group: other
  href: https://artifacts.apis.io/dreamdata/eligibility/dreamdata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dreamdata-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dreamdata/data-license/dreamdata-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dreamdata-data-license.yml
created: '2026-07-17'
description: Dreamdata is a B2B revenue attribution and go-to-market data platform founded in 2018 in Copenhagen. It connects every marketing and sales touchpoint — from anonymous web visits and ad clicks to CRM opportunities and closed-won revenue — into one clean, account-based customer journey data model. The platform delivers multi-touch attribution, pipeline and revenue analytics, AI-powered audience building, and activation that syncs audiences to ad networks and downstream tools. For developers Dreamdata exposes a Segment-compatible event tracking API (client-side JavaScript and a server-side HTTP batch endpoint), a data warehouse model, outbound webhook syncs, first-party Node.js and Go SDKs, and a hosted remote MCP server secured with OAuth 2.1 PKCE for agent access.
finops:
- has_sources: true
  method: derived
  name: Dreamdata Finops
  primary_unit: subscription
  service_category: ''
  slug: dreamdata-finops
  template: false
image: http://static1.squarespace.com/static/60880c8985e48a388d33bd16/t/6821cbca7c756751d5f1473a/1748866920123/Activation+and+Attribution+for+B2B+Marketing.png?format=1500w
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dreamdata.io over HTTP; 21 tools listed.
  name: Dreamdata MCP Server
  slug: dreamdata
modified: '2026-08-13'
name: Dreamdata
nav: Providers
network: true
overview: 'Dreamdata is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B Attribution, Revenue Attribution, Marketing Analytics, and Customer Journey.


  The Dreamdata catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Dreamdata''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Dreamdata Plans Pricing
  plan_count: 2
  slug: dreamdata-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Dreamdata Rate Limits
  slug: dreamdata-rate-limits
scopes:
- name: Dreamdata Scopes
  scope_count: 5
  slug: dreamdata-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 53.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.3
  coverage:
    artifact_dirs: 32
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 58.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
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
screenshot: https://apis.io/screenshots/dreamdata/dreamdata-2026-07-25T212356.png
security:
- kind: authentication
  name: Dreamdata Authentication
  slug: dreamdata-authentication
  summary_line: http/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Dreamdata Domain Security
  slug: dreamdata-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Dreamdata Vulnerability Disclosure
  slug: dreamdata-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Dreamdata Trust Center
  slug: dreamdata-trust-center
  summary_line: SOC 2 Type II, GDPR, US Privacy
skill_count: 4
skills:
- name: Build a Dreamdata report from scratch and save it
  slug: dreamdata-build-and-save-report
  url: https://artifacts.apis.io/dreamdata/skills/dreamdata-build-and-save-report.md
- name: Find in-market accounts and read their Dreamdata journey
  slug: dreamdata-find-accounts-and-journeys
  url: https://artifacts.apis.io/dreamdata/skills/dreamdata-find-accounts-and-journeys.md
- name: Run and drill into Dreamdata Analytics Hub reports
  slug: dreamdata-run-and-drill-reports
  url: https://artifacts.apis.io/dreamdata/skills/dreamdata-run-and-drill-reports.md
- name: Send server-side events to Dreamdata
  slug: dreamdata-track-server-side-events
  url: https://artifacts.apis.io/dreamdata/skills/dreamdata-track-server-side-events.md
slug: dreamdata
tags:
- Company
- B2B Attribution
- Revenue Attribution
- Marketing Analytics
- Customer Journey
- Event Tracking
- Audience Activation
- Analytics
- MCP
- Attribution
website: https://dreamdata.io
---

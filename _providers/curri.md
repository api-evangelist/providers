---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for requesting delivery quotes, booking on-demand and scheduled deliveries, managing and canceling deliveries, and tracking drivers in real time via webhooks or long polling.
  name: Curri GraphQL API
  slug: curri-graphql-api
artifact_total: 6
asyncapis:
- description: ''
  name: Curri Webhooks
  slug: curri-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.curri.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.curri.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.curri.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.curri.com/docs/queries-and-mutations/appendix
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.curri.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.curri.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.curri.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.curri.com/signup/create
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.curri.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.curri.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.curri.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.curri.com/
- group: agent
  href: https://artifacts.apis.io/curri/llms/curri-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curri-llms.txt
- group: auth
  href: https://artifacts.apis.io/curri/authentication/curri-authentication.yml
  title: ''
  type: Authentication
  url: authentication/curri-authentication.yml
- group: design
  href: https://artifacts.apis.io/curri/asyncapi/curri-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/curri-webhooks.yml
- group: start
  href: https://artifacts.apis.io/curri/sandbox/curri-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/curri-sandbox.yml
- group: design
  href: https://artifacts.apis.io/curri/conventions/curri-conventions.yml
  title: ''
  type: Conventions
  url: conventions/curri-conventions.yml
- group: design
  href: https://artifacts.apis.io/curri/errors/curri-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/curri-problem-types.yml
- group: design
  href: https://artifacts.apis.io/curri/lifecycle/curri-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/curri-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/curri/conformance/curri-conformance.yml
  title: ''
  type: Conformance
  url: conformance/curri-conformance.yml
- group: agent
  href: https://artifacts.apis.io/curri/mcp/curri-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/curri-mcp.yml
- group: agent
  href: https://artifacts.apis.io/curri/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/curri/security/curri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curri-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/curri/terms/curri-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curri-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curri/privacy/curri-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curri-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/curri/compliance/curri-compliance.yml
  title: ''
  type: Attestations
  url: compliance/curri-compliance.yml
- group: other
  href: https://artifacts.apis.io/curri/eligibility/curri-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curri-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/curri/ai-preferences/curri-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/curri-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/curri/data-license/curri-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/curri-data-license.yml
created: '2026-07-17'
description: Curri is a last-mile and same-day delivery platform built for construction and industrial supplies. It lets distributors and suppliers dispatch on-demand drivers (Hotshots), run dedicated recurring fleets, and orchestrate a vetted nationwide carrier network including LTL freight — with smart vehicle matching, live tracking and ETAs, digital proof-of-delivery, and route planning. Curri's GraphQL API (https://api.curri.com/graphql) connects a customer's own systems to the platform so they can request quotes, book and manage deliveries, and track drivers in real time without logging into the app. Authentication is HTTP Basic with an issued API key plus a separate Sandbox key for test bookings.
image: https://www.curri.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Curri
nav: Providers
network: true
overview: 'Curri is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vertical Software, Delivery, Logistics, and Last Mile Delivery.


  The Curri catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Curri''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 22 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 36.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.58
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 37.6
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/curri/curri-2026-07-25T210950.png
security:
- kind: authentication
  name: Curri Authentication
  slug: curri-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Curri Domain Security
  slug: curri-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Curri Trust Center
  slug: curri-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: Book a Curri delivery
  slug: curri-book-a-delivery
  url: https://artifacts.apis.io/curri/skills/curri-book-a-delivery.md
slug: curri
tags:
- Company
- Vertical Software
- Delivery
- Logistics
- Last Mile Delivery
- Freight
- Construction
- Supply Chain
- GraphQL
website: https://www.curri.com/
---

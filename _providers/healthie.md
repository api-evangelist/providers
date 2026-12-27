---
access_model:
  confidence: high
  label: Paid (free trial) · Sales-gated API access
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://www.gethealthie.com/pricing
  - https://www.gethealthie.com/plus/api-for-digital-health-startups
  - https://docs.gethealthie.com/guides/api-concepts/environments
  trial: true
  try_now: true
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Healthie GraphQL API is the single contract behind the entire Healthie platform — the same API that powers the Healthie web, iOS, and Android applications is available to partners building branded
  name: Healthie GraphQL API
  slug: healthie-graphql-api
artifact_total: 34
asyncapis:
- description: Best-effort AsyncAPI 2.6 description of the Healthie **GraphQL subscription** surface — the real-time push channel, distinct from the outbound HTTP webhook surface described in `healthie-webhooks-asyn
  name: Healthie GraphQL Subscriptions (WebSocket)
  slug: healthie-subscriptions-asyncapi
- description: Best-effort AsyncAPI 2.6 description of the Healthie webhook surface. Healthie delivers webhook notifications as HTTP POST requests with an `application/json` body whenever a subscribed event occurs o
  name: Healthie Webhooks
  slug: healthie-webhooks-asyncapi
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.gethealthie.com/guides/quick-start
- group: design
  href: https://artifacts.apis.io/healthie/rules/healthie-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/healthie-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/healthie/asyncapi/healthie-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/healthie-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/healthie/asyncapi/healthie-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/healthie-webhooks-asyncapi.yml
- group: other
  href: https://artifacts.apis.io/healthie/hosts/healthie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthie-hosts.yml
- group: build
  href: https://artifacts.apis.io/healthie/integrations/healthie-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/healthie-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/healthie/vendors/healthie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healthie-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.gethealthie.com/press/will-reed
- group: auth
  href: https://artifacts.apis.io/healthie/security/healthie-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/healthie-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/healthie/security/healthie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthie-domain-security.yml
- group: auth
  title: Security & Compliance — HIPAA, SOC 2 Type 2, HITRUST r2, ONC Certified, GDPR, PIPEDA
  type: Compliance
  url: https://www.gethealthie.com/security
- group: design
  href: https://artifacts.apis.io/healthie/conformance/healthie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/healthie-conformance.yml
- group: docs
  title: GraphQL Schema Reference
  type: APIReference
  url: https://docs.gethealthie.com/reference
- group: docs
  href: https://artifacts.apis.io/healthie/graphql/healthie-schema.graphql
  title: Healthie GraphQL Schema (SDL)
  type: GraphQL
  url: graphql/healthie-schema.graphql
- group: auth
  href: https://artifacts.apis.io/healthie/authentication/healthie-authentication.yml
  title: Healthie Authentication Profile
  type: Authentication
  url: authentication/healthie-authentication.yml
- group: design
  href: https://artifacts.apis.io/healthie/conventions/healthie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/healthie-conventions.yml
- group: design
  href: https://artifacts.apis.io/healthie/errors/healthie-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/healthie-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/healthie/rate-limits/healthie-rate-limits.yml
  title: Healthie Rate Limits
  type: RateLimits
  url: rate-limits/healthie-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/healthie/data-model/healthie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/healthie-data-model.yml
- group: design
  href: https://artifacts.apis.io/healthie/lifecycle/healthie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/healthie-lifecycle.yml
- group: operate
  title: API Deprecations — minimum six months notice
  type: Deprecation
  url: https://docs.gethealthie.com/guides/api-concepts/deprecations
- group: operate
  href: https://artifacts.apis.io/healthie/changelog/healthie-changelog.yml
  title: Healthie API Changelog
  type: ChangeLog
  url: changelog/healthie-changelog.yml
- group: start
  href: https://artifacts.apis.io/healthie/sandbox/healthie-sandbox.yml
  title: Healthie Sandbox Profile
  type: Sandbox
  url: sandbox/healthie-sandbox.yml
- group: build
  href: https://artifacts.apis.io/healthie/packages/healthie-packages.yml
  title: ''
  type: Packages
  url: packages/healthie-packages.yml
- group: design
  href: https://artifacts.apis.io/healthie/components/healthie-components.yml
  title: Healthie React Components
  type: Components
  url: components/healthie-components.yml
- group: agent
  href: https://artifacts.apis.io/healthie/mcp/healthie-mcp.yml
  title: Healthie Dev Assist (local stdio)
  type: MCPServer
  url: mcp/healthie-mcp.yml
- group: build
  href: https://artifacts.apis.io/healthie/mcp/healthie-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/healthie-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/healthie/skills/_index.yml
  title: Healthie Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/healthie/asyncapi/healthie-subscriptions-asyncapi.yml
  title: Healthie GraphQL Subscriptions AsyncAPI 2.6
  type: AsyncAPI
  url: asyncapi/healthie-subscriptions-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/healthie/plans/healthie-plans-pricing.yml
  title: Healthie Plans & Pricing
  type: Plans
  url: plans/healthie-plans-pricing.yml
- group: start
  title: Healthie API & Platform
  type: DeveloperPortal
  url: https://www.gethealthie.com/api
- group: operate
  title: Healthie Help Center
  type: Support
  url: https://help.gethealthie.com/
- group: operate
  title: Healthie Product Portal — In Development
  type: Roadmap
  url: https://portal.productboard.com/gethealthie/1-healthie-product-portal/tabs/4-in-development
- group: start
  title: ''
  type: SignUp
  url: https://secure.gethealthie.com/users/sign_up/provider
- group: start
  title: ''
  type: Login
  url: https://secure.gethealthie.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gethealthie.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gethealthie.com/privacy
- group: build
  title: Healthie Harbor
  type: Integrations
  url: https://harbor.gethealthie.com/
- group: company
  title: ''
  type: Website
  url: https://www.gethealthie.com/
- group: start
  title: Healthie API & Platform
  type: Portal
  url: https://www.gethealthie.com/api
- group: docs
  title: Healthie Developer Docs
  type: Documentation
  url: https://docs.gethealthie.com/
- group: docs
  title: GraphQL Schema Reference
  type: Documentation
  url: https://docs.gethealthie.com/reference
- group: auth
  title: ''
  type: Authentication
  url: https://docs.gethealthie.com/guides/api-concepts/authentication
- group: design
  title: ''
  type: Versioning
  url: https://docs.gethealthie.com/guides/api-concepts/versioning
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.gethealthie.com/guides/api-concepts/rate-limits
- group: design
  title: ''
  type: Webhooks
  url: https://docs.gethealthie.com/guides/webhooks
- group: other
  title: ''
  type: Environments
  url: https://docs.gethealthie.com/guides/api-concepts/environments
- group: build
  title: '@healthie/sdk (npm)'
  type: SDKs
  url: https://www.npmjs.com/org/healthie
- group: build
  title: Healthie Dev Assist (MCP)
  type: Tools
  url: https://github.com/healthie/healthie-dev-assist
- group: build
  title: Healthie Sample Booking Widget
  type: CodeExamples
  url: https://github.com/healthie/healthie_sample_booking_widget
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/healthie
- group: other
  title: ''
  type: X
  url: https://x.com/gethealthie
- group: company
  title: ''
  type: Blog
  url: https://www.gethealthie.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gethealthie.com/
- group: operate
  title: API Version History
  type: ChangeLog
  url: https://docs.gethealthie.com/guides/api-concepts/versioning
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gethealthie.com/pricing
- group: commercial
  title: ''
  type: Plans
  url: https://www.gethealthie.com/pricing
- group: commercial
  href: https://artifacts.apis.io/healthie/terms/healthie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/healthie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/healthie/privacy/healthie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/healthie-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/healthie/deprecation/healthie-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/healthie-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/healthie/compliance/healthie-compliance.yml
  title: ''
  type: Attestations
  url: compliance/healthie-compliance.yml
- group: other
  href: https://artifacts.apis.io/healthie/eligibility/healthie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/healthie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/healthie/ai-preferences/healthie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/healthie-ai-preferences.yml
created: '2026-05-25'
description: Healthie is a cloud, API-first EHR and practice management platform purpose-built for digital health startups, virtual care companies, and modern clinical practices. Healthie packages an EHR, scheduling, charting, telehealth, intake forms, care plans, online programs, messaging, billing, claims (CMS-1500 / ClaimMD), and patient portal behind a single GraphQL API and modular SDKs that power both the Healthie product UI and partner applications. Healthie targets the digital health ecosystem with a "buy the EHR, build the experience" model — the same API that backs the Healthie web and mobile apps is fully exposed to customers building branded patient and provider experiences on top of the platform.
features:
- GraphQL API powering Healthie's own EHR, mobile, and patient portal — same contract for first-party and partners
- Resources span clients, appointments, availability, charting, forms, programs, goals, allergies, immunizations, medications, lab orders, CMS-1500 claims, insurance authorizations, eligibility checks, payments, messaging, fax, conversations, and announcements
- Date-based opt-in API versioning via the `Healthie-GraphQL-API-Version` header — default `2024-06-01`
- 'API-key authentication via `Authorization: Basic` + `AuthorizationSource: API` (plus `AuthorizationShard` for sharded customers)'
- '`createApiKey` GraphQL mutation for programmatic key issuance scoped to individual user accounts'
- Two-environment model — `staging-api.gethealthie.com` sandbox and `api.gethealthie.com` production with no data transfer between them
- Query complexity scoring (max 2000) and 25-level depth limit instead of fixed RPS rate limits
- HMAC-SHA256 signed webhooks with exponential-backoff retry up to 3 days, auto-disable, and email alerts
- Webhook `resource_id_type` covers Appointment, FormAnswerGroup, Entry, and Note events with `changed_fields` deltas
- Parent-organization webhooks aggregate events across sub-organizations
- Modular TypeScript / JavaScript SDKs on npm under `@healthie/sdk`
- Healthie Dev Assist — official MCP server for AI-assisted Healthie development
- Sample Booking Widget reference implementation on GitHub
- Healthie Harbor app marketplace with Google Fit, Apple Health, Fitbit, Stripe, Zoom, ClaimMD, Fullscript Labs, and Change Healthcare integrations
- HIPAA and PCI compliant infrastructure operating ~2.5B API calls/month at 99.99% uptime
- SMART on FHIR / interoperability and US-based data residency options for enterprise
finops:
- has_sources: true
  method: derived
  name: Healthie Finops
  primary_unit: user
  service_category: ''
  slug: healthie-finops
  template: false
graphqls:
- description: The Healthie GraphQL API is the single contract behind the entire Healthie platform — the same API that powers the Healthie web, iOS, and Android applications is available to partners building branded
  name: Healthie GraphQL API
  slug: healthie-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/healthie.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 2 tools listed.
  name: Healthie Dev Assist (local stdio)
  slug: healthie-dev-assist
modified: '2026-08-14'
name: Healthie
nav: Providers
network: true
overview: 'Healthie is listed with 1 API on the [APIs.io](https://apis.io/) network: GraphQL API. Tagged areas include API-First, Appointments, Billing, Care Plans, and Charting.


  The Healthie catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Healthie''s developer surface includes getting-started guide, API reference, authentication, changelog, sandbox, support, signup flow, and 56 more developer resources.'
plans:
- name: Healthie Plans Pricing
  plan_count: 5
  slug: healthie-plans-pricing
- name: Healthie Price Estimates
  plan_count: 0
  slug: healthie-price-estimates
random_paper: 36
rate_limits:
- limit_count: 3
  name: Healthie Rate Limits
  slug: healthie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: Healthie — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: healthie-asyncapi-spectral-rules
score:
  band: exemplar
  composite: 67.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    base: 66.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.66
  coverage:
    artifact_dirs: 38
    catalog_earned: 67.8
    catalog_earned_first_party: 24.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 29.5
    contract_quality: 51.2
    developer_ergonomics: 71.5
    discoverability: 66.7
    operational_transparency: 90.5
  previous_composite: 67.7
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: CA
      standard: pipeda
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 3
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthie/healthie-2026-06-20T182600.png
security:
- kind: authentication
  name: Healthie Authentication
  slug: healthie-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Healthie Domain Security
  slug: healthie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Healthie Trust Center
  slug: healthie-trust-center
  summary_line: HIPAA, GDPR
skill_count: 5
skills:
- name: healthie-bill-and-claim
  slug: healthie-bill-and-claim
  url: https://artifacts.apis.io/healthie/skills/healthie-bill-and-claim.md
- name: healthie-book-an-appointment
  slug: healthie-book-an-appointment
  url: https://artifacts.apis.io/healthie/skills/healthie-book-an-appointment.md
- name: healthie-explore-the-schema
  slug: healthie-explore-the-schema
  url: https://artifacts.apis.io/healthie/skills/healthie-explore-the-schema.md
- name: healthie-onboard-a-client
  slug: healthie-onboard-a-client
  url: https://artifacts.apis.io/healthie/skills/healthie-onboard-a-client.md
- name: healthie-subscribe-to-events
  slug: healthie-subscribe-to-events
  url: https://artifacts.apis.io/healthie/skills/healthie-subscribe-to-events.md
slug: healthie
tags:
- API-First
- Appointments
- Billing
- Care Plans
- Charting
- Claims
- Clinical
- Digital Health
- Electronic Health Records
- Forms
- GraphQL
- Health Tech
- Healthcare
- Insurance
- Intake
- Online Programs
- Patient Engagement
- Patient Portal
- Practice Management
- Programs
- Scheduling
- Telehealth
- Wellness
- Webhook
- Real-Time
- FHIR
website: https://www.gethealthie.com/
---

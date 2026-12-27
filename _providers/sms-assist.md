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
api_count: 2
apis:
- description: GraphQL API for clients (property owners and managers) to create and track reactive and recurrent work orders, residents, locations, service requests, invoices, proposals, Turn/Reno projects, ratings,
  name: One Open API v2 - Client
  slug: one-open-api-v2-client
- description: GraphQL/HTTP API for vendors and affiliate technicians to manage assets (service and location assets), attachments, communications and messages, client lists, employees, locations, reactive and recurr
  name: One Open API v2 - Vendor
  slug: one-open-api-v2-vendor
artifact_total: 9
asyncapis:
- description: ''
  name: Sms Assist Webhooks
  slug: sms-assist-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/sms-assist/security/sms-assist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sms-assist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lessen.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.lessen.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.lessen.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.lessen.com/docs/#/client/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.lessen.com/docs/#/client/overview
- group: auth
  href: https://artifacts.apis.io/sms-assist/authentication/sms-assist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sms-assist-authentication.yml
- group: start
  title: ''
  type: SignUp
  url: https://developers.lessen.com/login
- group: start
  title: ''
  type: Login
  url: https://developers.lessen.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.lessen.com/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lessen.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lessen.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lessen.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.lessen.com/docs/#/client/releaseNotes/client
- group: operate
  href: https://artifacts.apis.io/sms-assist/changelog/sms-assist-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sms-assist-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.lessen.com/docs/#/vendor/overview
- group: design
  title: ''
  type: Webhooks
  url: https://developers.lessen.com/docs/#/client/guides/webhook/about-webhooks
- group: design
  href: https://artifacts.apis.io/sms-assist/lifecycle/sms-assist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sms-assist-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sms-assist/conventions/sms-assist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sms-assist-conventions.yml
- group: start
  href: https://artifacts.apis.io/sms-assist/sandbox/sms-assist-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sms-assist-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sms-assist/errors/sms-assist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sms-assist-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/sms-assist/mcp/sms-assist-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sms-assist-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sms-assist/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sms-assist/llms/sms-assist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sms-assist-llms.txt
- group: agent
  href: https://artifacts.apis.io/sms-assist/well-known/sms-assist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sms-assist-well-known.yml
- group: design
  href: https://artifacts.apis.io/sms-assist/conformance/sms-assist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sms-assist-conformance.yml
- group: design
  href: https://artifacts.apis.io/sms-assist/data-model/sms-assist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sms-assist-data-model.yml
created: '2026-07-17'
description: SMS Assist (rebranded as Lessen) is a facilities maintenance, repair, and work-order management company. Its "One" Platform coordinates reactive and recurrent maintenance, turn/renovation projects, invoices, proposals, assets, and a nationwide vendor network for residential and commercial properties. Lessen exposes the platform through the One Open API v2 — a GraphQL API split into a Client surface (property owners/managers create and track work orders, residents, locations, invoices, and Turn/Reno projects) and a Vendor surface (affiliate technicians manage assets, communications, and work orders) — plus a rich webhook event catalog, SSO/SCIM provisioning, and isolated sandbox and production environments. The legacy REST Open API v1 and Affiliate API v1 were sunset in favor of the v2 GraphQL platform.
image: https://assets-global.website-files.com/650de1047e0c5de5860e054c/656a1bd286bfe157a42e4b53_brand-logo-global.svg
layout: provider
modified: '2026-07-21'
name: SMS Assist
nav: Providers
network: true
overview: 'SMS Assist is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Facilities Management, Property Maintenance, Work Orders, and Field Service Management.


  The SMS Assist catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  SMS Assist''s developer surface includes documentation, API reference, getting-started guide, authentication, signup flow, engineering blog, changelog, and 20 more developer resources.'
random_paper: 7
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 41.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.96
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 42.0
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sms-assist/sms-assist-2026-08-17T081935.png
security:
- kind: authentication
  name: SMS Assist Authentication
  slug: sms-assist-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: SMS Assist Domain Security
  slug: sms-assist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Create and track a reactive work order
  slug: sms-assist-create-and-track-work-order
  url: https://artifacts.apis.io/sms-assist/skills/sms-assist-create-and-track-work-order.md
- name: Review proposals and reconcile invoices
  slug: sms-assist-invoices-and-proposals
  url: https://artifacts.apis.io/sms-assist/skills/sms-assist-invoices-and-proposals.md
- name: Create and query recurrent work orders
  slug: sms-assist-manage-recurrent-work-orders
  url: https://artifacts.apis.io/sms-assist/skills/sms-assist-manage-recurrent-work-orders.md
- name: Look up vendor location assets
  slug: sms-assist-vendor-assets
  url: https://artifacts.apis.io/sms-assist/skills/sms-assist-vendor-assets.md
slug: sms-assist
tags:
- Company
- Facilities Management
- Property Maintenance
- Work Orders
- Field Service Management
- Maintenance
- Real Estate
- GraphQL
- Webhook
- Vendor Network
website: https://www.lessen.com/
---

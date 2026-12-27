---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://mcp.frankki.app
  baseurl_source: declared
  description: 'FrankKi API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: FrankKi API
  slug: frankki-app-api
artifact_total: 6
asyncapis:
- description: ''
  name: Frankki App Webhooks
  slug: frankki-app-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/frankki-app/plans/frankki-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frankki-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/frankki-app/rules/frankki-app-rules.yml
  title: ''
  type: Spectral
  url: rules/frankki-app-rules.yml
- group: design
  href: https://artifacts.apis.io/frankki-app/vocabulary/frankki-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frankki-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/frankki-app/asyncapi/frankki-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/frankki-app-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/frankki-app/changelog/frankki-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/frankki-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/frankki-app/conventions/frankki-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/frankki-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/frankki-app/conventions/frankki-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/frankki-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/frankki-app/authentication/frankki-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frankki-app-authentication.yml
- group: operate
  href: https://artifacts.apis.io/frankki-app/lifecycle/frankki-app-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/frankki-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/frankki-app/lifecycle/frankki-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/frankki-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/frankki-app/conformance/frankki-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frankki-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frankki-app/llms/frankki-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frankki-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/frankki-app/well-known/frankki-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frankki-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/frankki-app/hosts/frankki-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frankki-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/frankki-app/vendors/frankki-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frankki-app-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://frankki.app/entwickler/webhooks
- group: auth
  title: ''
  type: TrustCenter
  url: https://frankki.app/en/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frankki.app/app/terms
- group: operate
  title: ''
  type: Support
  url: https://frankki.app/app/support
- group: operate
  title: ''
  type: StatusPage
  url: https://frankki.app/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frankki.app/app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://frankki.app/app/pricing
- group: start
  title: ''
  type: Login
  url: https://frankki.app/dashboard/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://frankki.app/en/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://frankki.app/app/changelog
- group: company
  title: ''
  type: Blog
  url: https://frankki.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://frankki.app/en/developers/quickstart/claude-desktop
- group: auth
  href: https://artifacts.apis.io/frankki-app/security/frankki-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frankki-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frankki.app/
coverage:
  checked: '2026-11-08'
  detail: Developer docs are a JavaScript-heavy SPA with no downloadable OpenAPI, AsyncAPI, GraphQL or WSDL files.
  evidence:
  - status: 200
    url: https://frankki.app/en/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: FrankKi offers an AI-powered platform to compose, print, and mail letters worldwide. Users can generate letters via the app or AI agent, covering use cases from terminations to invoices. The MCP server handles letter creation and dispatch, providing a modern solution for automated correspondence.
image: https://frankki.app/logo.png
layout: provider
modified: '2026-11-08'
name: FrankKi
nav: Providers
network: true
overview: 'FrankKi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automation, Messaging, and Software-as-a-Service.


  The FrankKi catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  FrankKi''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, and 23 more developer resources.'
plans:
- name: FrankKi Plans Pricing
  plan_count: 1
  slug: frankki-app-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: FrankKi API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: frankki-app-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 40.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.42
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 20.3
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 41.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frankki-app/frankki-app-2026-12-08T210712.png
security:
- kind: authentication
  name: FrankKi Authentication
  slug: frankki-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FrankKi Domain Security
  slug: frankki-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: frankki-app
tags:
- Company
- Artificial Intelligence
- Automation
- Messaging
- Software-as-a-Service
website: https://frankki.app/
---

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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for managing voyages and workflows on the Voyager Portal maritime operations platform. Resources include voyages (schedules, cargoes, documents, categories, models), claims and claim port-cal
  name: Voyager Portal Public API
  slug: voyager-portal-public-api
artifact_total: 4
asyncapis:
- description: ''
  name: Voyager Portal Webhooks
  slug: voyager-portal-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://voyagerportal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gitlab.com/voyager-portal/voyager-public-api/-/wikis/home
- group: docs
  title: ''
  type: APIReference
  url: https://gitlab.com/voyager-portal/voyager-public-api/-/wikis/home
- group: start
  title: ''
  type: GettingStarted
  url: https://gitlab.com/voyager-portal/voyager-public-api/-/wikis/Authentication
- group: start
  title: ''
  type: Login
  url: https://app.voyagerportal.com/
- group: company
  title: ''
  type: Blog
  url: https://www.voyagerportal.com/resources/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.voyagerportal.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voyagerportal.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voyagerportal.com/privacy/
- group: build
  title: ''
  type: SourceCode
  url: https://gitlab.com/voyager-portal
- group: auth
  href: https://artifacts.apis.io/voyager-portal/authentication/voyager-portal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voyager-portal-authentication.yml
- group: design
  href: https://artifacts.apis.io/voyager-portal/conventions/voyager-portal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voyager-portal-conventions.yml
- group: design
  href: https://artifacts.apis.io/voyager-portal/errors/voyager-portal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voyager-portal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voyager-portal/lifecycle/voyager-portal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voyager-portal-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voyager-portal/asyncapi/voyager-portal-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/voyager-portal-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/voyager-portal/well-known/voyager-portal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voyager-portal-well-known.yml
- group: start
  href: https://artifacts.apis.io/voyager-portal/sandbox/voyager-portal-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/voyager-portal-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/voyager-portal/llms/voyager-portal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voyager-portal-llms.txt
- group: agent
  href: https://artifacts.apis.io/voyager-portal/mcp/voyager-portal-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/voyager-portal-mcp.yml
- group: design
  href: https://artifacts.apis.io/voyager-portal/conformance/voyager-portal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voyager-portal-conformance.yml
- group: design
  href: https://artifacts.apis.io/voyager-portal/data-model/voyager-portal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voyager-portal-data-model.yml
- group: auth
  href: https://artifacts.apis.io/voyager-portal/security/voyager-portal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voyager-portal-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/voyager-portal/terms/voyager-portal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voyager-portal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voyager-portal/privacy/voyager-portal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voyager-portal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voyager-portal/eligibility/voyager-portal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voyager-portal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/voyager-portal/ai-preferences/voyager-portal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/voyager-portal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/voyager-portal/data-license/voyager-portal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/voyager-portal-data-license.yml
created: '2026-07-17'
description: Voyager Portal is an AI-powered voyage and demurrage management platform for bulk commodity charterers, traders, brokers, and manufacturers, streamlining maritime shipping workflows from pre-fixture planning through post-fixture claim resolution. The platform provides AI-driven demurrage claims management and laytime calculations, cargo allocation, AIS vessel tracking, ETA tracking, noon reporting, and analytics, and exposes a documented public REST API for managing voyages, cargoes, claims, SOFs, vessels, ports, and workflows, plus outbound webhooks.
image: https://www.voyagerportal.com/wp-content/uploads/2025/08/teste-1.png
layout: provider
modified: '2026-07-21'
name: Voyager Portal
nav: Providers
network: true
overview: 'Voyager Portal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Maritime, Shipping, Logistics, and Demurrage.


  The Voyager Portal catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Voyager Portal''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, sandbox, and 21 more developer resources.'
random_paper: 28
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 39.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.46
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 40.5
  provenance:
    conformance: derived
    mcp: derived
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
screenshot: https://apis.io/screenshots/voyager-portal/voyager-portal-2026-09-02T170305.png
security:
- kind: authentication
  name: Voyager Portal Authentication
  slug: voyager-portal-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Voyager Portal Domain Security
  slug: voyager-portal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: voyager-portal
tags:
- Company
- Maritime
- Shipping
- Logistics
- Demurrage
- Laytime
- Voyages
- Workflows
- Bulk Commodities
website: https://voyagerportal.com/
---

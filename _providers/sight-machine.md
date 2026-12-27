---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST endpoint that returns the fully-resolved values behind a Sight Machine dashboard, panel by panel, so dashboard data can be consumed by external enterprise applications. Authenticated with a tenan
  name: Sight Machine Dashboard API
  slug: sight-machine-dashboard-api
- description: 'The /v1 datatab and selector surface of the Sight Machine Manufacturing Data Platform — cycles, downtime, parts, lines, raw data, machine types, machine schemas and KPI selectors. This is the surface '
  name: Sight Machine Platform Data API
  slug: sight-machine-platform-data-api
artifact_total: 8
asyncapis:
- description: ''
  name: Sight Machine Event Surface
  slug: sight-machine-event-surface
common:
- group: agent
  href: https://artifacts.apis.io/sight-machine/llms/sight-machine-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sight-machine-company-llms.txt
- group: other
  href: https://artifacts.apis.io/sight-machine/hosts/sight-machine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sight-machine-hosts.yml
- group: build
  href: https://artifacts.apis.io/sight-machine/integrations/sight-machine-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sight-machine-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sight-machine/vendors/sight-machine-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sight-machine-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.sightmachine.com/news
- group: company
  title: ''
  type: Blog
  url: https://www.sightmachine.com/news
- group: auth
  href: https://artifacts.apis.io/sight-machine/security/sight-machine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sight-machine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sightmachine.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sightmachine.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sightmachine.com/docs/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sightmachine.com/docs/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sightmachine
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sightmachine.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sightmachine.com/software-and-services-agreement
- group: auth
  title: ''
  type: Security
  url: https://www.sightmachine.com/security
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/sight-machine
- group: operate
  href: https://artifacts.apis.io/sight-machine/changelog/sight-machine-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sight-machine-changelog.yml
- group: build
  href: https://artifacts.apis.io/sight-machine/packages/sight-machine-packages.yml
  title: ''
  type: Packages
  url: packages/sight-machine-packages.yml
- group: build
  href: https://artifacts.apis.io/sight-machine/packages/sight-machine-packages.yml
  title: ''
  type: SDKs
  url: packages/sight-machine-packages.yml
- group: agent
  href: https://artifacts.apis.io/sight-machine/well-known/sight-machine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sight-machine-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sight-machine/well-known/sight-machine-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sight-machine-security.txt
- group: agent
  href: https://artifacts.apis.io/sight-machine/llms/sight-machine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sight-machine-llms.txt
- group: auth
  href: https://artifacts.apis.io/sight-machine/authentication/sight-machine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sight-machine-authentication.yml
- group: design
  href: https://artifacts.apis.io/sight-machine/conventions/sight-machine-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sight-machine-conventions.yml
- group: design
  href: https://artifacts.apis.io/sight-machine/errors/sight-machine-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sight-machine-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sight-machine/lifecycle/sight-machine-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sight-machine-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sight-machine/conformance/sight-machine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sight-machine-conformance.yml
- group: design
  href: https://artifacts.apis.io/sight-machine/data-model/sight-machine-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sight-machine-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sight-machine/security/sight-machine-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sight-machine-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/sight-machine/privacy/sight-machine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sight-machine-privacy-policy.yml
coverage:
  checked: '2026-10-20'
  detail: Sight Machine documents its /v1 Dashboard and datatab endpoints only in prose at docs.sightmachine.com/docs/apis, with no published OpenAPI and the reference served inside the authenticated {tenant}.sightmachine.io environment.
  evidence:
  - status: 200
    url: https://docs.sightmachine.com/docs/apis
  - status: 404
    url: https://demo.sightmachine.io/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-08-27'
description: Sight Machine is an industrial AI company (founded 2011, San Francisco and Ann Arbor) whose Manufacturing Data Platform connects to plant OT and IT systems — historians, MES, ERP, PLCs, OPC UA servers and MQTT brokers — and builds a semantic model of the factory that AI agents reason over. The platform is delivered as a per-customer tenant at {tenant}.sightmachine.io, and exposes its production data through a versioned /v1 REST surface (Dashboard API plus datatab/selector data endpoints), a first-party Python SDK (smsdk), and a PostgreSQL-wire ODBC/JDBC connector. Edge ingestion runs through FactoryTX, which speaks OPC UA, MQTT, SQL and file/cloud-store protocols. Authentication is by API key and secret headers issued per tenant; there is no public sandbox, no published pricing, and the API reference itself is served from inside the authenticated tenant environment.
layout: provider
modified: '2026-10-06'
name: Sight Machine
nav: Providers
network: true
overview: 'Sight Machine is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Manufacturing, Industrial IoT, Analytics, Artificial Intelligence, and Agents.


  The Sight Machine catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Sight Machine''s developer surface includes engineering blog, documentation, API reference, getting-started guide, changelog, authentication, and 24 more developer resources.'
plans:
- name: Sight Machine Plans Pricing
  plan_count: 0
  slug: sight-machine-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Sight Machine Rate Limits
  slug: sight-machine-rate-limits
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 36.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.02
  coverage:
    artifact_dirs: 23
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 48.8
    discoverability: 71.4
    operational_transparency: 28.6
  previous_composite: 39.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sight-machine/sight-machine-2026-09-02T155420.png
security:
- kind: authentication
  name: Sight Machine Authentication
  slug: sight-machine-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Sight Machine Domain Security
  slug: sight-machine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sight Machine Vulnerability Disclosure
  slug: sight-machine-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sight-machine
tags:
- Manufacturing
- Industrial IoT
- Analytics
- Artificial Intelligence
- Agents
- Data
- OPC UA
- MQTT
- Digital Twin
website: https://www.sightmachine.com/
---

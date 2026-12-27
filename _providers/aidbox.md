---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: Aidbox's HL7 FHIR REST API for creating, reading, updating, deleting, and searching clinical and administrative resources. Supports FHIR R4 (4.0.1), R5, and R6, with standard FHIR interactions, transa
  name: Aidbox FHIR API
  slug: aidbox-fhir-api
- description: Aidbox-native REST and search API offering CRUD over resources plus SQL-based search implementations for performance optimization and complex custom queries beyond standard FHIR search parameters.
  name: Aidbox REST & Search API
  slug: aidbox-rest-search-api
- description: SQL-on-FHIR support that lets clients run SQL queries directly against FHIR data, treating FHIR resources as relational tables for analytics and reporting.
  name: Aidbox SQL-on-FHIR API
  slug: aidbox-sql-on-fhir-api
- description: A GraphQL API over FHIR data that lets clients request exactly the data they need across related resources in a single call.
  name: Aidbox GraphQL API
  slug: aidbox-graphql-api
- description: FHIR Bulk Data API for large-scale export and import of FHIR resources, including $export, FHIR import/load, and dump utilities for moving datasets in and out of Aidbox.
  name: Aidbox Bulk Data API
  slug: aidbox-bulk-data-api
- description: FHIR topic-based Subscriptions that deliver notifications on changes to FHIR resources through multiple channels for event-driven healthcare integrations.
  name: Aidbox Topic-Based Subscriptions API
  slug: aidbox-subscriptions-api
- description: Terminology services for working with FHIR CodeSystems, ValueSets, and ConceptMaps, including validation and lookup against clinical terminologies.
  name: Aidbox Terminology API
  slug: aidbox-terminology-api
artifact_total: 16
asyncapis:
- description: ''
  name: Aidbox Subscriptions Webhooks
  slug: aidbox-subscriptions-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.health-samurai.io:443/rss.xml
- group: auth
  href: https://artifacts.apis.io/aidbox/security/aidbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aidbox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.health-samurai.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.health-samurai.io/docs/aidbox
- group: docs
  title: ''
  type: Documentation
  url: https://www.health-samurai.io/docs/aidbox
- group: docs
  title: ''
  type: APIReference
  url: https://www.health-samurai.io/docs/aidbox/api-1/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.health-samurai.io/docs/aidbox/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://www.health-samurai.io/docs/aidbox/getting-started/editions-and-pricing
- group: company
  title: ''
  type: Blog
  url: https://www.health-samurai.io/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aidbox.app/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Aidbox
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/health-samurai/
- group: auth
  title: ''
  type: Security
  url: https://www.health-samurai.io/docs/aidbox/modules/security-and-access-control
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.health-samurai.io/legal/privacy-policy
- group: other
  href: https://artifacts.apis.io/aidbox/fhir/aidbox-smart-configuration.json
  title: ''
  type: SMARTConfiguration
  url: fhir/aidbox-smart-configuration.json
- group: other
  href: https://artifacts.apis.io/aidbox/fhir/aidbox-openid-configuration.json
  title: ''
  type: OpenIDConfiguration
  url: fhir/aidbox-openid-configuration.json
- group: other
  href: https://artifacts.apis.io/aidbox/fhir/aidbox-capabilitystatement.json
  title: ''
  type: CapabilityStatement
  url: fhir/aidbox-capabilitystatement.json
- group: operate
  title: ''
  type: Support
  url: https://www.health-samurai.io/contacts
- group: start
  title: ''
  type: SignUp
  url: https://aidbox.app/
- group: auth
  title: ''
  type: Compliance
  url: https://www.health-samurai.io/fhir-server
- group: auth
  href: https://artifacts.apis.io/aidbox/authentication/aidbox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aidbox-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aidbox/scopes/aidbox-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aidbox-scopes.yml
- group: design
  href: https://artifacts.apis.io/aidbox/conformance/aidbox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aidbox-conformance.yml
- group: design
  href: https://artifacts.apis.io/aidbox/conventions/aidbox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aidbox-conventions.yml
- group: design
  href: https://artifacts.apis.io/aidbox/conventions/aidbox-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aidbox-conventions.yml
- group: design
  href: https://artifacts.apis.io/aidbox/errors/aidbox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aidbox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aidbox/lifecycle/aidbox-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aidbox-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.health-samurai.io/docs/aidbox/overview/release-notes
- group: operate
  href: https://artifacts.apis.io/aidbox/changelog/aidbox-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aidbox-changelog.yml
- group: build
  href: https://artifacts.apis.io/aidbox/packages/aidbox-packages.yml
  title: ''
  type: Packages
  url: packages/aidbox-packages.yml
- group: build
  href: https://artifacts.apis.io/aidbox/packages/aidbox-packages.yml
  title: ''
  type: SDKs
  url: packages/aidbox-packages.yml
- group: agent
  href: https://artifacts.apis.io/aidbox/mcp/aidbox-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aidbox-mcp.yml
- group: build
  href: https://artifacts.apis.io/aidbox/mcp/aidbox-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aidbox-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aidbox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aidbox/asyncapi/aidbox-subscriptions-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/aidbox-subscriptions-webhooks.yml
- group: start
  href: https://artifacts.apis.io/aidbox/sandbox/aidbox-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aidbox-sandbox.yml
- group: design
  href: https://artifacts.apis.io/aidbox/data-model/aidbox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aidbox-data-model.yml
- group: agent
  href: https://artifacts.apis.io/aidbox/well-known/aidbox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aidbox-well-known.yml
- group: agent
  href: https://artifacts.apis.io/aidbox/llms/aidbox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aidbox-llms.txt
- group: operate
  href: https://artifacts.apis.io/aidbox/rate-limits/aidbox-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aidbox-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aidbox/plans/aidbox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aidbox-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/aidbox/privacy/aidbox-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aidbox-privacy-policy.yml
created: '2026-07-24'
description: Aidbox is a production-ready FHIR platform and clinical data backend from Health Samurai, used by digital health startups, providers, payers, and life-sciences teams to build interoperable healthcare products in the United States and globally. Built on PostgreSQL, Aidbox exposes a full HL7 FHIR REST API (R4, R5, and R6) plus Aidbox-native SQL search, SQL-on-FHIR, a GraphQL API, Bulk Data export/import, topic-based Subscriptions, and terminology services. It is self-hosted or Aidbox-hosted software rather than a single public multi-tenant endpoint, so each deployment serves its own FHIR base and its own CapabilityStatement; a public sandbox (sandbox.aidbox.app) exposes a live FHIR R4 CapabilityStatement and a SMART-on-FHIR / OpenID .well-known configuration. Authentication is OAuth 2.0 with SMART-on-FHIR support (patient/user/system scopes, EHR and standalone launch, client-confidential and client-public flows). Aidbox aligns with US interoperability needs (US Core, SMART App
  Launch, Bulk Data) and is HIPAA-oriented, HITRUST and SOC 2 focused. This profile catalogs the documented, real API surface only.
finops:
- has_sources: true
  method: derived
  name: Aidbox Finops
  primary_unit: ''
  service_category: ''
  slug: aidbox-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: MCP server; 9 tools listed.
  name: Aidbox MCP Server
  slug: aidbox-mcp
modified: '2026-10-06'
name: Aidbox
nav: Providers
network: true
overview: 'Aidbox is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, United States, FHIR, HL7, and Interoperability.


  The Aidbox catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Aidbox''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, support, signup flow, and 35 more developer resources.'
plans:
- name: Aidbox Plans Pricing
  plan_count: 5
  slug: aidbox-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Aidbox Rate Limits
  slug: aidbox-rate-limits
scopes:
- name: Aidbox Scopes
  scope_count: 12
  slug: aidbox-scopes
  summary_line: 12 scopes · authorizationCode/clientCredentials/implicit/password
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.19
      facet: regulatory
      mean: 12.1
      score: 40.0
      weight: 0.15
    base: 58.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.19
  coverage:
    artifact_dirs: 29
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 50.5
    developer_ergonomics: 76.7
    discoverability: 76.7
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 62.2
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: us-core
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 40.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aidbox/aidbox-2026-07-25T195346.png
security:
- kind: authentication
  name: Aidbox Authentication
  slug: aidbox-authentication
  summary_line: oauth2/openIdConnect/http · 3 schemes
- kind: domain-security
  name: Aidbox Domain Security
  slug: aidbox-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: aidbox
  slug: aidbox
slug: aidbox
tags:
- Healthcare
- United States
- FHIR
- HL7
- Interoperability
- SMART on FHIR
- Electronic Health Records
- Health Data
- FHIR Server
- Bulk Data
- Terminology
- Digital Health
website: https://www.health-samurai.io/
---

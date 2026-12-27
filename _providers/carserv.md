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
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    error_semantics: derived
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/CarServ/public_api_client/issues
- group: commercial
  title: Unlicense
  type: License
  url: https://github.com/CarServ/public_api_client/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://carserv.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CarServ
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/CarServ/public_api_client
- group: build
  href: https://artifacts.apis.io/carserv/packages/carserv-packages.yml
  title: ''
  type: Packages
  url: packages/carserv-packages.yml
- group: build
  href: https://artifacts.apis.io/carserv/packages/carserv-packages.yml
  title: ''
  type: SDKs
  url: packages/carserv-packages.yml
- group: auth
  href: https://artifacts.apis.io/carserv/authentication/carserv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carserv-authentication.yml
- group: design
  href: https://artifacts.apis.io/carserv/conventions/carserv-conventions.yml
  title: ''
  type: Conventions
  url: conventions/carserv-conventions.yml
- group: design
  href: https://artifacts.apis.io/carserv/errors/carserv-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carserv-problem-types.yml
- group: design
  href: https://artifacts.apis.io/carserv/data-model/carserv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carserv-data-model.yml
- group: design
  href: https://artifacts.apis.io/carserv/conformance/carserv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carserv-conformance.yml
- group: design
  href: https://artifacts.apis.io/carserv/lifecycle/carserv-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/carserv-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/carserv/security/carserv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carserv-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/carserv/llms/carserv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carserv-llms.txt
- group: commercial
  href: https://artifacts.apis.io/carserv/terms/carserv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carserv-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/carserv/data-license/carserv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carserv-data-license.yml
created: '2026-07-17'
description: 'CarServ was auto repair shop management software — marketed as "the operating system for auto repair" — used by single-site shops and multi-location repair groups to run repair orders, Digital Vehicle Inspections, technician and service advisor workflows, customer communication and payments. The company was backed by Techstars. It is no longer operating: carserv.com returned HTTP 410 Gone through late 2024 and now resolves to a registrar parking page delegated to Afternic name servers. CarServ shipped a read-only JSON:API v2 "Public API" covering repair orders, customers, vehicles, appointments, inspections, operations and their part, labor and sublet line items, authenticated by exchanging an API key and secret for a JWT bearer token. No OpenAPI definition, developer portal or documentation survives; this profile reconstructs the historical API contract from the company''s own open-source Ruby client library, which remains public on GitHub.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carserv.png
layout: provider
modified: '2026-07-20'
name: CarServ
nav: Providers
network: true
overview: 'CarServ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Auto Repair, Shop Management, and Vehicle Inspection.


  CarServ''s developer surface includes authentication and 16 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  open_source:
    applies: true
    score: 0.0
  previous_composite: 0.0
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carserv/carserv-2026-07-25T204649.png
security:
- kind: authentication
  name: CarServ Authentication
  slug: carserv-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CarServ Domain Security
  slug: carserv-domain-security
  summary_line: TLSv1.3
slug: carserv
tags:
- Company
- Automotive
- Auto Repair
- Shop Management
- Vehicle Inspection
- Field Service Management
- Software-as-a-Service
- JSON:API
- Defunct
website: https://carserv.com/
---

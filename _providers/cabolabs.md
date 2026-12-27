---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Open access
  onboarding: open
  pricing: enterprise
  public: true
  source:
  - plans
  - authentication
  - rate-limits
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Atomik is CaboLabs' standardized Clinical Data Repository and Demographic Data Repository. Its REST API implements the official openEHR ITS REST specification Release 1.0.2 for EHR, EHR_STATUS, CONTRI
  name: Atomik openEHR REST API
  slug: cabolabs-atomik-openehr-rest-api
- description: EHRServer is CaboLabs' Apache-2.0 open source, service-oriented openEHR clinical data repository. It exposes a REST API under /rest/v1 for authentication, organizations, users, EHRs, operational templ
  name: CaboLabs EHRServer REST API
  slug: cabolabs-ehrserver-rest-api
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://cabolabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://atomik.app/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://cabolabs.com/our_software/atomik/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://atomik.app/documentation/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://atomik.app/documentation/getting_started
- group: operate
  title: ''
  type: Support
  url: https://cabolabs.com/our_software/atomik/faq
- group: company
  title: ''
  type: Blog
  url: https://cabolabs.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CaboLabs
- group: commercial
  title: ''
  type: Pricing
  url: https://cabolabs.com/our_software/atomik/pricing
- group: agent
  href: https://artifacts.apis.io/cabolabs/llms/cabolabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cabolabs-llms.txt
- group: build
  href: https://artifacts.apis.io/cabolabs/packages/cabolabs-packages.yml
  title: ''
  type: Packages
  url: packages/cabolabs-packages.yml
- group: build
  href: https://artifacts.apis.io/cabolabs/packages/cabolabs-packages.yml
  title: ''
  type: SDKs
  url: packages/cabolabs-packages.yml
- group: build
  href: https://artifacts.apis.io/cabolabs/cli/cabolabs-cli.yml
  title: ''
  type: CLI
  url: cli/cabolabs-cli.yml
- group: agent
  href: https://artifacts.apis.io/cabolabs/mcp/cabolabs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cabolabs-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cabolabs/authentication/cabolabs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cabolabs-authentication.yml
- group: design
  href: https://artifacts.apis.io/cabolabs/conventions/cabolabs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cabolabs-conventions.yml
- group: design
  href: https://artifacts.apis.io/cabolabs/lifecycle/cabolabs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cabolabs-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cabolabs/changelog/cabolabs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cabolabs-changelog.yml
- group: design
  href: https://artifacts.apis.io/cabolabs/conformance/cabolabs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cabolabs-conformance.yml
- group: design
  href: https://artifacts.apis.io/cabolabs/errors/cabolabs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cabolabs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cabolabs/data-model/cabolabs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cabolabs-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/cabolabs/plans/cabolabs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cabolabs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cabolabs/rate-limits/cabolabs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cabolabs-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/cabolabs/security/cabolabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cabolabs-domain-security.yml
- group: start
  href: https://artifacts.apis.io/cabolabs/sandbox/cabolabs-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cabolabs-sandbox.yml
- group: build
  href: https://artifacts.apis.io/cabolabs/examples/cabolabs-ehrserver-2.0-insomnia.json
  title: ''
  type: Examples
  url: examples/cabolabs-ehrserver-2.0-insomnia.json
created: '2026-09-02'
description: CaboLabs Health Informatics is a Montevideo, Uruguay based health informatics company founded in 2012 by Pablo Pazos Gutierrez, specializing in clinical data standards and interoperability. It builds and licenses Atomik, a standardized openEHR Clinical Data Repository and Demographic Data Repository that implements the openEHR ITS REST API Release 1.0.2 over a JWT-authenticated JSON API, and maintains a family of Apache-2.0 open source openEHR tooling including the EHRServer clinical data repository, the openEHR-SDK for JVM languages, the openEHR-CLI, an openEHR conformance verification framework, and the openEHR Toolkit. Alongside the software it delivers consultancy, audit and training services covering openEHR, HL7 FHIR, HL7 v2.x, CDA, DICOM and SNOMED CT for hospitals, health-tech startups and software vendors worldwide.
examples:
- key_count: 5
  name: CaboLabs Ehrserver 2.0 Insomnia
  slug: cabolabs-ehrserver-2.0-insomnia
image: https://cabolabs.com/images/cabolabs_vertical_square_web_text.png
layout: provider
mcp_servers:
- description: MCP server; 7 tools listed.
  name: openehr-cli MCP server
  slug: openehr-cli-mcp-server
modified: '2026-09-02'
name: CaboLabs
nav: Providers
network: true
overview: 'CaboLabs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Interoperability, and openEHR.


  CaboLabs'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, CLI, and 19 more developer resources.'
plans:
- name: CaboLabs Plans Pricing
  plan_count: 3
  slug: cabolabs-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: CaboLabs Rate Limits
  slug: cabolabs-rate-limits
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 12.1
      score: 10.0
      weight: 0.15
    base: 36.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.08
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 79.1
    discoverability: 71.7
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - uruguay
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 36.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cabolabs/cabolabs-2026-10-11T102633.png
security:
- kind: authentication
  name: CaboLabs Authentication
  slug: cabolabs-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CaboLabs Domain Security
  slug: cabolabs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cabolabs
tags:
- Company
- Health
- Healthcare
- Interoperability
- openEHR
- FHIR
- HL7
- Clinical Data Repository
- Electronic Health Records
- Standards
- SNOMED CT
- DICOM
- Medical Records
- Uruguay
website: https://cabolabs.com/
---

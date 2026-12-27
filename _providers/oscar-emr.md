---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''https://oscar-emr.com/'', ''status'': 301, ''note'': ''declared website redirects to https://fammed.mcmaster.ca/oscar-emr/ — a different registrable domain (oscar-emr.com -> mcmaster.ca), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    error_semantics: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OSCAR's REST web-services layer, served under the /ws/services base path of a deployed OSCAR instance, covering most of the clinical record - scheduling/appointments, demographics, billing, prescripti
  name: OSCAR REST Web Services API
  slug: oscar-rest-web-services-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/oscar-emr/security/oscar-emr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oscar-emr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oscar-emr.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://oscaremr.atlassian.net/wiki/spaces/OS/overview
- group: docs
  title: ''
  type: Documentation
  url: https://oscaremr.atlassian.net/wiki/spaces/OS/overview
- group: docs
  title: ''
  type: APIReference
  url: https://oscaremr.atlassian.net/wiki/spaces/OS/pages/85396074/Documenting+the+REST+API
- group: start
  title: ''
  type: GettingStarted
  url: https://oscaremr.atlassian.net/wiki/spaces/OS/pages/79855638/Connecting+to+OSCAR's+REST+API
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scoophealth
- group: build
  title: ''
  type: SourceCode
  url: https://bitbucket.org/oscaremr/oscar/src/stable/
- group: other
  title: ''
  type: Marketplace
  url: https://apps.health/
- group: start
  title: ''
  type: SignUp
  url: https://share.hsforms.com/1p6l4kFOyRh6_7RfxVHpYTQcgcz4
- group: operate
  title: ''
  type: Support
  url: mailto:help@oscarprodesk.ca
- group: commercial
  title: ''
  type: Pricing
  url: https://get.oscarpro.ca/
- group: auth
  href: https://artifacts.apis.io/oscar-emr/authentication/oscar-emr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oscar-emr-authentication.yml
- group: design
  href: https://artifacts.apis.io/oscar-emr/conformance/oscar-emr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oscar-emr-conformance.yml
- group: design
  href: https://artifacts.apis.io/oscar-emr/conventions/oscar-emr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oscar-emr-conventions.yml
- group: design
  href: https://artifacts.apis.io/oscar-emr/lifecycle/oscar-emr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oscar-emr-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/oscar-emr/security/oscar-emr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oscar-emr-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/oscar-emr/llms/oscar-emr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oscar-emr-llms.txt
created: '2026-07-24'
description: OSCAR EMR is an open-source electronic medical record (EMR) system created by Dr. David Chan and McMaster University's Department of Family Medicine, and one of Canada's most widely deployed primary-care EMRs. The core software is distributed under the GPL v2+ license (mirrored on GitHub as scoophealth/oscar and on Bitbucket), while the commercially supported OSCAR Pro distribution is delivered by the WELL EMR Group (a WELL Health company) to more than 2,000 clinics and 10,000 providers across Canada. OSCAR exposes a documented REST web-services API under the /ws/services path (scheduling, demographics, billing, prescriptions, documents, labs, ticklers, eForms and providers), secured with 3-legged OAuth 1.0a via /ws/oauth. Clinical data flows historically use HL7 v2 messaging, and OSCAR ships an internal HL7 FHIR integration used for Ontario public-health and immunization reporting (BORN, DHIR). Third-party integrations for OSCAR Pro are partner-gated through the apps.health
  marketplace. As self-hosted software there is no single public API host or hosted FHIR CapabilityStatement; the API surface is documented on the OSCAR EMR developer wiki and realized per clinic deployment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: OSCAR EMR
nav: Providers
network: true
overview: 'OSCAR EMR is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Canada, Electronic Health Records, Primary Care, and Open Source.


  OSCAR EMR''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, pricing, authentication, and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 23.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.21
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oscar-emr/oscar-emr-2026-08-07T191006.png
security:
- kind: authentication
  name: OSCAR EMR Authentication
  slug: oscar-emr-authentication
  summary_line: oauth1a/oauth2 · 2 schemes
- kind: domain-security
  name: OSCAR EMR Domain Security
  slug: oscar-emr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oscar-emr
tags:
- Healthcare
- Canada
- Electronic Health Records
- Primary Care
- Open Source
- FHIR
- HL7
- Interoperability
- SMART on FHIR
- OAuth
- Authentication
website: https://oscar-emr.com/
---

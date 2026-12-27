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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Deep-integration Mobility-as-a-Service API for partners to complete full user journeys inside their own apps - register users, discover vehicles by zone, get per-vehicle pricing, start and end rentals
  name: Voi MaaS Partner API
  slug: voi-maas-partner-api
- description: Voi's implementation of the Open Mobility Foundation Mobility Data Specification (MDS) provider API, giving cities and authorized partners historical trips, status changes, and a near-real-time events
  name: Voi MDS Provider API
  slug: voi-mds-provider-api
- description: 'A flavored implementation of the General Bikeshare Feed Specification for Voi''s dockless fleet, supporting the gbfs.json auto-discovery file, system_information, and free_bike_status per zone, with a '
  name: Voi GBFS API
  slug: voi-gbfs-api
artifact_total: 5
common:
- group: commercial
  title: CC0-1.0
  type: License
  url: https://github.com/voiapp/mobility-data-specification/blob/dev/LICENSE
- group: auth
  href: https://artifacts.apis.io/voi/security/voi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.voi.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/voiapp/partner-api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/voiapp/partner-api-docs/blob/gh-pages/maas-pro.md
- group: start
  title: ''
  type: GettingStarted
  url: https://www.voi.com/help/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.voi.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.voi.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voiapp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.voi.com/pricing-and-passes
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voi.com/legal/user-agreement/uk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voi.com/legal/privacy-policy/uk
- group: auth
  href: https://artifacts.apis.io/voi/authentication/voi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voi-authentication.yml
- group: design
  href: https://artifacts.apis.io/voi/errors/voi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/voi-error-codes.yml
- group: start
  href: https://artifacts.apis.io/voi/sandbox/voi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/voi-sandbox.yml
- group: design
  href: https://artifacts.apis.io/voi/conventions/voi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voi-conventions.yml
- group: design
  href: https://artifacts.apis.io/voi/lifecycle/voi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voi/conformance/voi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voi-conformance.yml
- group: design
  href: https://artifacts.apis.io/voi/data-model/voi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voi-data-model.yml
- group: build
  href: https://artifacts.apis.io/voi/packages/voi-packages.yml
  title: ''
  type: Packages
  url: packages/voi-packages.yml
- group: agent
  href: https://artifacts.apis.io/voi/llms/voi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voi-llms.txt
- group: start
  title: ''
  type: Portal
  url: https://docs.voiscooters.com/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/voiapp/mobility-data-specification
- group: other
  title: ''
  type: Company
  url: https://www.voi.com/about
- group: company
  title: ''
  type: About
  url: https://careers.voi.com/pages/our-voiage-so-far
- group: company
  title: ''
  type: Careers
  url: https://careers.voi.com/
- group: company
  title: ''
  type: PressRoom
  url: https://www.voi.com/newsroom
- group: operate
  title: ''
  type: Help
  url: https://www.voi.com/support
- group: operate
  title: ''
  type: Contact
  url: https://www.voi.com/contact
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/voi-technology
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/voi-technology/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/voiscooters
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/voiscooters/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@VoiTechnology
- group: other
  href: https://artifacts.apis.io/voi/eligibility/voi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/voi/data-license/voi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/voi-data-license.yml
created: '2026-07-17'
description: Voi Technology is a Swedish micromobility company founded in Stockholm in 2018 that operates shared e-scooters and e-bikes in more than 100 cities across Europe. Voi publishes a Mobility-as-a-Service partner surface for deep integrations (register users, start and end rentals, pricing, vehicles, and zone areas at partners.voiapp.io), plus MDS provider and flavored GBFS feeds for cities and mobility partners at mds.voiapp.io.
image: https://raw.githubusercontent.com/voiapp/partner-api-docs/gh-pages/assets/images/user/logo_coral.svg
layout: provider
modified: '2026-08-08'
name: Voi
nav: Providers
network: true
overview: 'Voi is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Micromobility, E-Scooter, E-Bikes, Mobility As A Service, and Transportation.


  Voi''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 29 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 28.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.34
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 71.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 29.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voi/voi-2026-06-20T201128.png
security:
- kind: authentication
  name: Voi Authentication
  slug: voi-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Voi Domain Security
  slug: voi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: voi
tags:
- Micromobility
- E-Scooter
- E-Bikes
- Mobility As A Service
- Transportation
- GBFS
- MDS
- Sweden
- Mobility
website: https://www.voi.com
---

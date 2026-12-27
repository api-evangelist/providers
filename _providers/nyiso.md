---
access_model:
  confidence: high
  label: Free - Open bulk data; REST APIs restricted to market participants
  onboarding: open
  pricing: free
  public: true
  source:
  - probe
  trial: false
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: NYISO's Market Information System public archive - the operator's flagship open data surface. Roughly sixty machine-readable report families are published as predictable daily CSV files and monthly ZI
  name: NYISO MIS Public Data Archive
  slug: nyiso-mis-public-data
- description: 'NYISO''s Open Access Same-Time Information System (OASIS) node, the FERC Order 889/890 transmission-service transparency surface. The operator front-end at oasis.nyiso.com is a single-page application '
  name: NYISO OASIS Postings
  slug: nyiso-oasis-postings
- description: The Metering component of NYISO's Finance APIs - submission and retrieval of hourly revenue-grade meter data for generators, ties and subzones, plus retrieval of calculated subzone load in summary and
  name: NYISO Finance Metering API
  slug: nyiso-finance-metering-api
- description: 'The Settlements component of NYISO''s Finance APIs. The published guide documents GET /v1/stationPower, retrieving station power settlement data by billing month with an optional version parameter, as '
  name: NYISO Finance Settlements API
  slug: nyiso-finance-settlements-api
- description: 'The Invoicing component of NYISO''s Finance APIs, retrieving daily reconciliation data for both settlements dollars and energy volumes. The published guide documents GET /v1/dailyReconciliation/dollar '
  name: NYISO Finance Invoicing API
  slug: nyiso-finance-invoicing-api
- description: NYISO's standalone Metering API, documented separately from the Finance APIs guide and served from its own root at api.nyiso.com/metering. It covers submission and retrieval of hourly revenue-grade me
  name: NYISO Metering API
  slug: nyiso-metering-api
artifact_total: 20
common:
- group: auth
  href: https://artifacts.apis.io/nyiso/security/nyiso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nyiso-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nyiso.com/
- group: start
  title: ''
  type: Portal
  url: http://mis.nyiso.com/public/
- group: docs
  title: ''
  type: Documentation
  url: https://www.nyiso.com/energy-market-operational-data
- group: docs
  title: ''
  type: Documentation
  url: https://www.nyiso.com/manuals-tech-bulletins-user-guides
- group: start
  title: ''
  type: Login
  url: https://www.nyiso.com/market-access-login
- group: commercial
  title: ''
  type: Legal
  url: https://www.nyiso.com/legal-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nyiso.com/legal-notice
- group: operate
  title: Stakeholder Services
  type: Support
  url: https://www.nyiso.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.nyiso.com/blog
- group: auth
  href: https://artifacts.apis.io/nyiso/authentication/nyiso-authentication.yml
  title: NYISO authentication profile
  type: Authentication
  url: authentication/nyiso-authentication.yml
- group: design
  href: https://artifacts.apis.io/nyiso/conventions/nyiso-conventions.yml
  title: NYISO API and archive conventions
  type: Conventions
  url: conventions/nyiso-conventions.yml
- group: design
  href: https://artifacts.apis.io/nyiso/errors/nyiso-problem-types.yml
  title: NYISO HTTP status and validation error catalogue
  type: ErrorCatalog
  url: errors/nyiso-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nyiso/lifecycle/nyiso-lifecycle.yml
  title: NYISO versioning, retirement and change communication
  type: Lifecycle
  url: lifecycle/nyiso-lifecycle.yml
- group: operate
  title: SDX Upload/Download application retirement notice (sunset 2025-09-17)
  type: Deprecation
  url: https://www.nyiso.com/documents/20142/20259596/SDX-Upload-Download-Application-Retirement.pdf/93ebf171-b383-520d-b3af-00cb9f433d3c
- group: start
  href: https://artifacts.apis.io/nyiso/sandbox/nyiso-sandbox.yml
  title: API Market Trial environment and validation-only submissions
  type: Sandbox
  url: sandbox/nyiso-sandbox.yml
- group: design
  href: https://artifacts.apis.io/nyiso/conformance/nyiso-conformance.yml
  title: NYISO standards conformance
  type: Conformance
  url: conformance/nyiso-conformance.yml
- group: build
  href: https://artifacts.apis.io/nyiso/packages/nyiso-packages.yml
  title: Third-party NYISO client libraries (no first-party SDK exists)
  type: Packages
  url: packages/nyiso-packages.yml
- group: design
  href: https://artifacts.apis.io/nyiso/data-model/nyiso-data-model.yml
  title: NYISO data model and MIS public report catalogue
  type: DataModel
  url: data-model/nyiso-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nyiso/llms/nyiso-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nyiso-llms.txt
- group: agent
  href: https://artifacts.apis.io/nyiso/skills/_index.yml
  title: NYISO agent skills index
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/nyiso/terms/nyiso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nyiso-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/nyiso/data-license/nyiso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nyiso-data-license.yml
created: '2026-07-27'
description: The New York Independent System Operator (NYISO) is the not-for-profit FERC-jurisdictional entity that operates New York State's bulk electricity grid, administers the state's wholesale energy, capacity and ancillary-services markets, and performs long-term power system planning. Formed in 1999 out of the New York Power Pool, it sits squarely in the wholesale middle of the value chain - between generators, transmission owners and interconnectors on one side and the investor-owned utilities and retail suppliers who actually bill New York consumers on the other. NYISO's API posture is the sector's classic two-speed split, and NYISO lands hard on both ends of it. Market and system data is genuinely open - the MIS public archive at mis.nyiso.com/public serves roughly sixty machine-readable report families (day-ahead and real-time LBMP, actual and forecast load, real-time fuel mix, ATC/TTC, outages, constraints, interface flows, bid data, capacity, uplift, emissions) as daily CSV
  and monthly ZIP with no account, no key and no referrer check, and the FERC-mandated OASIS node publishes an anonymously listable object store of transmission postings. Consumer data is the exact opposite - there is none, and none is expected, because NYISO holds no retail customer relationships. Every real REST API NYISO documents - the Finance APIs (Metering, Settlements, Invoicing) and the Metering API under api.nyiso.com - is market-participant-only, gated behind an MIS user account plus a NAESB-accredited digital certificate, and every one of those endpoints answers 401 anonymously. The United States has no consumer energy data mandate behind Green Button, and in any case Green Button binds distribution utilities, not system operators, so NYISO carries no Green Button or Consumer Data Right obligation at all.
image: https://www.nyiso.com/o/nyiso-main-theme/images/logo.svg
json_schemas:
- name: NYISO Day-Ahead Ancillary Services Prices record
  property_count: 8
  slug: nyiso-damasp
- name: NYISO Day-Ahead Market Generator LBMP record
  property_count: 6
  slug: nyiso-damlbmp-gen
- name: NYISO Day-Ahead Market Zonal LBMP record
  property_count: 6
  slug: nyiso-damlbmp-zone
- name: NYISO ISO Load Forecast record
  property_count: 13
  slug: nyiso-isolf
- name: NYISO Day-Ahead Scheduled Outages record
  property_count: 5
  slug: nyiso-outSched
- name: NYISO Real-Time Actual Load record
  property_count: 5
  slug: nyiso-pal
- name: NYISO Integrated Real-Time Actual Load record
  property_count: 5
  slug: nyiso-palIntegrated
- name: NYISO Real-Time Market Zonal LBMP record
  property_count: 6
  slug: nyiso-realtime-zone
- name: NYISO Real-Time Ancillary Services Prices record
  property_count: 9
  slug: nyiso-rtasp
- name: NYISO Real-Time Fuel Mix record
  property_count: 4
  slug: nyiso-rtfuelmix
layout: provider
modified: '2026-07-27'
name: New York Independent System Operator (NYISO)
nav: Providers
network: true
overview: 'New York Independent System Operator (NYISO) is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, United States, Electricity, Energy Markets, and Grid.


  New York Independent System Operator (NYISO)''s developer surface includes developer portal, documentation, legal docs, support, engineering blog, authentication, sandbox, and 16 more developer resources.'
random_paper: 2
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 13.2
      score: 13.6
      weight: 0.15
    base: 29.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.56
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 0.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 14.3
    developer_ergonomics: 52.9
    discoverability: 71.4
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.6
  provenance:
    conformance: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nyiso/nyiso-2026-08-07T185826.png
security:
- kind: authentication
  name: New York Independent System Operator (NYISO) Authentication
  slug: nyiso-authentication
  summary_line: none/http/mutualTLS · 3 schemes
- kind: domain-security
  name: New York Independent System Operator (NYISO) Domain Security
  slug: nyiso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Pull NYISO market and system data
  slug: nyiso-pull-market-data
  url: https://artifacts.apis.io/nyiso/skills/nyiso-pull-market-data.md
- name: Submit and retrieve revenue-grade meter data (NYISO Finance Metering API)
  slug: nyiso-submit-meter-data
  url: https://artifacts.apis.io/nyiso/skills/nyiso-submit-meter-data.md
slug: nyiso
tags:
- Energy
- United States
- Electricity
- Energy Markets
- Grid
- Open Data
- System Operator
- New York
- Renewables
- Emissions
website: https://www.nyiso.com/
---

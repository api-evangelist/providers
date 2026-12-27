---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The UPMC Health Plan Developer API is the payer-side FHIR API mandated by the ONC 21st Century Cures Act and the CMS Interoperability and Patient Access Final Rule. It allows registered third-party ap
  name: UPMC Health Plan ONC 21st Century Cures Act Developer API
  slug: cures-act-developer-api
artifact_total: 12
common:
- group: auth
  href: https://artifacts.apis.io/upmc/security/upmc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upmc-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.upmc.com/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UPMC
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/upmc
- group: company
  title: ''
  type: Website
  url: https://www.upmc.com/
- group: company
  title: ''
  type: Website
  url: https://www.upmchealthplan.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.upmchealthplan.com/
created: '2026-05-05'
description: A world-renowned health care provider and insurer headquartered in Pittsburgh, Pennsylvania. One of the largest nonprofit health systems in the United States, operating hospitals, physician practices, and a health insurance division (UPMC Health Plan) serving millions of members. UPMC Health Plan exposes an ONC 21st Century Cures Act Developer API for patient-authorized access to clinical and claims data over HL7 FHIR.
features:
- description: Member-authorized access to clinical (USCDI) and claims data per CMS Interoperability and Patient Access Final Rule
  name: Patient Access FHIR API
- description: Public machine-readable provider directory required by CMS Interoperability rules
  name: Provider Directory API
- description: OAuth 2.0 / SMART-on-FHIR app authorization flow for patient-mediated access
  name: SMART-on-FHIR Authorization
- description: USCDI-aligned FHIR R4 resources for clinical and claims data exchange
  name: HL7 FHIR R4 Data Model
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upmc.png
integrations:
- description: Apps register with UPMC Health Plan as SMART-on-FHIR clients to authenticate members
  name: SMART App Launch
- description: USCDI-aligned clinical resources flow to member-authorized third-party applications
  name: USCDI Clinical Data
layout: provider
modified: '2026-05-16'
name: UPMC
nav: Providers
network: true
overview: 'UPMC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Health Insurance, Hospitals, Pennsylvania, and FHIR.


  UPMC''s developer surface includes engineering blog, documentation, and 5 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.58
  coverage:
    artifact_dirs: 5
    catalog_earned: 29.0
    catalog_earned_first_party: 0.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/upmc/upmc-2026-06-20T200522.png
security:
- kind: domain-security
  name: UPMC Domain Security
  slug: upmc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upmc
tags:
- Healthcare
- Health Insurance
- Hospitals
- Pennsylvania
- FHIR
use_cases:
- description: Members move their clinical and claims data into third-party apps for personal use
  name: Patient Data Portability
- description: Authorized clinical applications retrieve member records to improve care coordination across providers
  name: Care Coordination
- description: Consumer-facing personal health record and wellness apps connect to UPMC member data with patient consent
  name: Health Apps and PHRs
- description: Apps and portals discover in-network UPMC Health Plan providers through the public provider directory API
  name: Provider Directory Lookups
website: https://www.upmc.com/
---

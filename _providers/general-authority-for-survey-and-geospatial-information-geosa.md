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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/general-authority-for-survey-and-geospatial-information-geosa/hosts/general-authority-for-survey-and-geospatial-information-geosa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/general-authority-for-survey-and-geospatial-information-geosa-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geosa.gov.sa/ar/controlAndcompliance/Pages/terms.aspx
- group: start
  title: ''
  type: Sandbox
  url: https://geo-licensing.geosa.gov.sa/Landing/service/sandbox/ar
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geosa.gov.sa/ar/controlAndcompliance/Pages/privacypolicy.aspx
- group: company
  title: ''
  type: Newsroom
  url: https://geosa.gov.sa/ar/mediacenter/news/Pages/default.aspx
- group: auth
  href: https://artifacts.apis.io/general-authority-for-survey-and-geospatial-information-geosa/security/general-authority-for-survey-and-geospatial-information-geosa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/general-authority-for-survey-and-geospatial-information-geosa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geosa.gov.sa/
- group: docs
  title: ''
  type: Documentation
  url: https://geosa.gov.sa/en/Pages/default.aspx
- group: commercial
  href: https://artifacts.apis.io/general-authority-for-survey-and-geospatial-information-geosa/terms/general-authority-for-survey-and-geospatial-information-geosa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/general-authority-for-survey-and-geospatial-information-geosa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/general-authority-for-survey-and-geospatial-information-geosa/privacy/general-authority-for-survey-and-geospatial-information-geosa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/general-authority-for-survey-and-geospatial-information-geosa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/general-authority-for-survey-and-geospatial-information-geosa/eligibility/general-authority-for-survey-and-geospatial-information-geosa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/general-authority-for-survey-and-geospatial-information-geosa-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/general-authority-for-survey-and-geospatial-information-geosa/data-license/general-authority-for-survey-and-geospatial-information-geosa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/general-authority-for-survey-and-geospatial-information-geosa-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: The provider's site returns SharePoint HTML for attempted OpenAPI URLs, indicating docs are rendered via JavaScript/SharePoint and no machine‑readable spec is available.
  evidence:
  - status: 200
    url: https://geosa.gov.sa/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: General Authority for Survey and Geospatial Information (GEOSA) is the Saudi Arabian governmental authority responsible for national surveying, mapping, and geospatial data management. It oversees the collection, analysis, and dissemination of geospatial information to support urban planning, infrastructure development, environmental monitoring, and public services. GEOSA provides geospatial datasets, standards, and services to government agencies, private sector partners, and researchers, fostering data-driven decision making across the Kingdom.
image: https://geosa.gov.sa/_layouts/15/geosa/dgadesign/img/Logo-geosa-rgb.png
layout: provider
modified: '2026-10-26'
name: General Authority for Survey and Geospatial Information (GEOSA)
nav: Providers
network: true
overview: 'General Authority for Survey and Geospatial Information (GEOSA) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government, Geospatial, Surveying, and Saudi Arabia.


  General Authority for Survey and Geospatial Information (GEOSA)''s developer surface includes sandbox, documentation, and 10 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 13.3
      score: 11.9
      weight: 0.15
    base: 14.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/general-authority-for-survey-and-geospatial-information-geosa/general-authority-for-survey-and-geospatial-information-geosa-2026-11-03T132607.png
security:
- kind: domain-security
  name: General Authority for Survey and Geospatial Information (GEOSA) Domain Security
  slug: general-authority-for-survey-and-geospatial-information-geosa-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: general-authority-for-survey-and-geospatial-information-geosa
tags:
- Company
- Government
- Geospatial
- Surveying
- Saudi Arabia
website: https://geosa.gov.sa/
---

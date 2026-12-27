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
    rate_limit_signal: documented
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
- description: OGC WFS 2.0.0 and WMS 1.3.0 services (GeoServer workspace 'edp') serving Eau de Paris layers such as drinking fountains (fontaines, fontaines_maj), water supply interruptions (arret_eau_*), works site
  name: Eau de Paris GeoServer OGC Services
  slug: geoserver-ogc
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/eau-de-paris/conformance/eau-de-paris-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eau-de-paris-conformance.yml
- group: other
  href: https://artifacts.apis.io/eau-de-paris/hosts/eau-de-paris-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eau-de-paris-hosts.yml
- group: auth
  href: https://artifacts.apis.io/eau-de-paris/security/eau-de-paris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eau-de-paris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eaudeparis.fr/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eaudeparis.fr/politique-de-confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eaudeparis.fr/les-mentions-legales
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eau-de-paris/
- group: other
  title: ''
  type: Application
  url: https://fontaine.eaudeparis.fr/
- group: other
  title: ''
  type: Application
  url: https://qualite.eaudeparis.fr/
- group: other
  title: ''
  type: Application
  url: https://travaux.eaudeparis.fr/
created: '2026-11-24'
description: Eau de Paris is the public water utility of the City of Paris, responsible for producing and distributing drinking water to Parisians. Beyond its corporate site it publishes public map applications (fontaine.eaudeparis.fr for free drinking fountains, qualite.eaudeparis.fr for water quality, travaux.eaudeparis.fr for works) built on mviewer and fed by an OGC GeoServer (WFS 2.0 / WMS 1.3.0, workspace 'edp') hosted by its contractor Jdev at edp.jdev.fr.
layout: provider
modified: '2026-11-24'
name: Eau de Paris
nav: Providers
network: true
overview: Eau de Paris is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water Utility, Public Sector, Open Data, and Geospatial.
plans:
- name: Eau de Paris Plans Pricing
  plan_count: 0
  slug: eau-de-paris-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Eau de Paris Rate Limits
  slug: eau-de-paris-rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 13.3
      score: 14.3
      weight: 0.15
    base: 11.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eau de Paris Domain Security
  slug: eau-de-paris-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: eau-de-paris
tags:
- Company
- Water Utility
- Public Sector
- Open Data
- Geospatial
- OGC
- France
- Paris
website: https://www.eaudeparis.fr/
---

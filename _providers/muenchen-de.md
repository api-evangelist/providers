---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
api_count: 2
apis:
- description: 'Read-only public CKAN 2.9.9 Action API for the Munich Open Data Portal: list and search datasets, tags, groups, organizations and recent changes (e.g. package_list, package_show, tag_list, group_list)'
  name: Open Data Portal München CKAN Action API
  slug: ckan-action-api
- description: OGC Web Feature Service 2.0 on the Munich geoportal GeoServer (workspace gsm_wfs), documented on the Open Data Portal help page; 26 feature types such as public toilet locations and land parcels.
  name: Geoportal München WFS (gsm_wfs)
  slug: geoportal-gsm-wfs
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/muenchen-de/plans/muenchen-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/muenchen-de-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/muenchen-de/security/muenchen-de-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/muenchen-de-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/muenchen-de/conformance/muenchen-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/muenchen-de-conformance.yml
- group: other
  href: https://artifacts.apis.io/muenchen-de/hosts/muenchen-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/muenchen-de-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://opendata.muenchen.de
- group: auth
  href: https://artifacts.apis.io/muenchen-de/security/muenchen-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/muenchen-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/muenchen-de/security/muenchen-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/muenchen-de-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://opendata.muenchen.de/pages/hilfe
- group: start
  title: ''
  type: GettingStarted
  url: https://it-at-m.github.io/startercode-opendata-munich/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/it-at-m
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opendata.muenchen.de/pages/nutzungsbedingungen
- group: operate
  title: ''
  type: Support
  url: mailto:data.opengov@muenchen.de
- group: company
  title: ''
  type: Blog
  url: https://opendata.muenchen.de/pages/aktuelles
- group: other
  title: ''
  type: Imprint
  url: https://opendata.muenchen.de/pages/impressum
created: '2026-11-10'
description: Landeshauptstadt München (City of Munich) is the municipal government of Munich, Bavaria. Its Open Data Portal (opendata.muenchen.de, run on CKAN 2.9.9) publishes about 337 datasets under Datenlizenz Deutschland 2.0 and exposes the public CKAN Action API (api/3/action) plus DCAT catalog exports; the city geoportal serves an OGC WFS 2.0 (gsm_wfs) with 26 feature types, and the city IT department it@M publishes open-source code on GitHub.
layout: provider
modified: '2026-11-10'
name: Landeshauptstadt München
nav: Providers
network: true
overview: 'Landeshauptstadt München is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Open Data, Municipal, CKAN, and Geospatial.


  Landeshauptstadt München''s developer surface includes documentation, getting-started guide, support, engineering blog, and 10 more developer resources.'
plans:
- name: Landeshauptstadt München Plans Pricing
  plan_count: 1
  slug: muenchen-de-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Landeshauptstadt München Rate Limits
  slug: muenchen-de-rate-limits
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 13.3
      score: 29.1
      weight: 0.15
    base: 20.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 62.5
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Landeshauptstadt München Domain Security
  slug: muenchen-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Landeshauptstadt München Vulnerability Disclosure
  slug: muenchen-de-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: muenchen-de
tags:
- Government
- Open Data
- Municipal
- CKAN
- Geospatial
- OGC
- Germany
- Munich
website: https://opendata.muenchen.de
---

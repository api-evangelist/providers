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
- description: Address database of France, geocoding and reverse
  name: adresse.data.gouv.fr
  slug: adressedatagouvfr
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adresse.data.gouv.fr/mentions-legales
- group: operate
  title: ''
  type: Support
  url: https://www.data.gouv.fr/support/collectivite-territoriale/certification
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adresse.data.gouv.fr/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adresse.data.gouv.fr/donnees-personnelles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BaseAdresseNationale
- group: docs
  title: ''
  type: Documentation
  url: https://doc.adresse.data.gouv.fr/
- group: company
  title: ''
  type: Blog
  url: https://adresse.data.gouv.fr/blog
- group: auth
  href: https://artifacts.apis.io/adresse-data-gouv-fr/security/adresse-data-gouv-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adresse-data-gouv-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adresse.data.gouv.fr
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Address database of France, geocoding and reverse
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adresse-data-gouv-fr.png
layout: provider
modified: '2026-10-06'
name: adresse.data.gouv.fr
nav: Providers
network: true
overview: 'adresse.data.gouv.fr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Geocoding and Public APIs.


  adresse.data.gouv.fr''s developer surface includes support, documentation, engineering blog, and 7 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 13.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.58
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 39.3
    operational_transparency: 19.0
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adresse-data-gouv-fr/adresse-data-gouv-fr-2026-06-20T165115.png
security:
- kind: domain-security
  name: adresse.data.gouv.fr Domain Security
  slug: adresse-data-gouv-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adresse-data-gouv-fr
tags:
- Geocoding
- Public APIs
website: https://adresse.data.gouv.fr
---

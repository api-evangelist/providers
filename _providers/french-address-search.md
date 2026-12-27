---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://geo.api.gouv.fr/adresse'', ''status'': 301, ''note'': ''declared website redirects to https://adresse.data.gouv.fr/outils/api-doc/adresse — a different registrable domain (api.gouv.fr -> data.gouv.fr), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- description: Address search via the French Government
  name: French Address Search
  slug: french-address-search
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adresse.data.gouv.fr/mentions-legales
- group: operate
  title: ''
  type: Support
  url: https://www.data.gouv.fr/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adresse.data.gouv.fr/
- group: start
  title: ''
  type: SignUp
  url: https://www.data.gouv.fr/register?next=/dataservices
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
- group: docs
  title: ''
  type: APIReference
  url: https://www.data.gouv.fr/pages/spd/reference
- group: auth
  href: https://artifacts.apis.io/french-address-search/security/french-address-search-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/french-address-search-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geo.api.gouv.fr/adresse
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://ghost.adresse.data.gouv.fr/rss/
created: '2026-05-28'
description: Address search via the French Government
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/french-address-search.png
layout: provider
modified: '2026-05-28'
name: French Address Search
nav: Providers
network: true
overview: 'French Address Search is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Open Data and Public APIs.


  French Address Search''s developer surface includes support, signup flow, documentation, API reference, engineering blog, and 7 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 16.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.21
  coverage:
    artifact_dirs: 5
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 39.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/french-address-search/french-address-search-2026-06-20T181536.png
security:
- kind: domain-security
  name: French Address Search Domain Security
  slug: french-address-search-domain-security
  summary_line: TLSv1.3 · DMARC
slug: french-address-search
tags:
- Open Data
- Public APIs
website: https://geo.api.gouv.fr/adresse
---

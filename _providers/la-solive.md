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
- group: company
  title: ''
  type: Website
  url: https://www.la-solive.com/
- group: company
  title: ''
  type: Blog
  url: https://www.la-solive.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.la-solive.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.la-solive.com/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.la-solive.com/mentions-legales
- group: company
  title: ''
  type: About
  url: https://www.la-solive.com/mission
- group: company
  title: ''
  type: Press
  url: https://www.la-solive.com/presse
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/lasolive/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@la-solive
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/lasoliveformations/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/lasoliveformations/
- group: agent
  href: https://artifacts.apis.io/la-solive/llms/la-solive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/la-solive-llms.txt
- group: auth
  href: https://artifacts.apis.io/la-solive/security/la-solive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/la-solive-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/la-solive/terms/la-solive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/la-solive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/la-solive/privacy/la-solive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/la-solive-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/la-solive/data-license/la-solive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/la-solive-data-license.yml
created: '2026-07-17'
description: La Solive is a French vocational training organization (organisme de formation) preparing career-changers and apprentices for the trades behind building energy renovation and the climate transition. It runs state-recognized, practice-based programs — chef de projet en rénovation énergétique, conducteur de travaux, plombier chauffagiste pompe à chaleur et gaz, technicien de maintenance CVC, installateur de panneaux photovoltaïques, QualiPAC and agent de maintenance du bâtiment — delivered across campuses in Paris, Lyon, Nantes, Marseille, Toulouse and Lille plus a distance-learning track, with Qualiopi certification and France Travail / Mon Compte Formation / Transitions Pro financing. La Solive reports 1,500+ students trained and 500+ recruiting partner companies. It is a Partech portfolio company in the Climate sector. As of this enrichment pass La Solive publishes no public API, developer portal, or /.well-known/ discovery surface; it does publish an /llms.txt agent-readable
  site index, captured in this repo.
image: https://cdn.prod.website-files.com/67b85fe65bc5b2def96a0ac5/680cf8f4f3ef412f756f8631_la-solive-opengraph.avif
layout: provider
modified: '2026-07-19'
name: La Solive
nav: Providers
network: true
overview: 'La Solive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Climate, Education, Training, and Energy Efficiency.


  La Solive''s developer surface includes engineering blog, support, YouTube channel, and 13 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 18.4
      score: 11.9
      weight: 0.15
    base: 12.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/la-solive/la-solive-2026-07-25T224411.png
security:
- kind: domain-security
  name: La Solive Domain Security
  slug: la-solive-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: la-solive
tags:
- Company
- Climate
- Education
- Training
- Energy Efficiency
- Building Renovation
- Workforce Development
- France
- Sustainability
website: https://www.la-solive.com/
---

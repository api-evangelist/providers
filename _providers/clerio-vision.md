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
- group: auth
  href: https://artifacts.apis.io/clerio-vision/security/clerio-vision-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clerio-vision-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cleriovision.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clerio-vision-inc.
coverage:
  checked: '2026-08-09'
  detail: Clerio Vision sells femtosecond-laser systems and LIRIC-written contact lenses, not software; cleriovision.com is a single-page WordPress site whose sitemap contains exactly one URL, there is no developer, docs or api subdomain in DNS, and the GitHub account referenced in search results does not exist.
  evidence:
  - status: 200
    url: https://www.cleriovision.com/
  - status: 404
    url: https://www.cleriovision.com/developers
  - status: 404
    url: https://www.cleriovision.com/openapi.json
  - status: 404
    url: https://www.cleriovision.com/.well-known/agent-card.json
  - status: 200
    url: https://www.cleriovision.com/sitemap_index.xml
  - status: 404
    url: https://api.github.com/users/cleriovision
  reason: not-a-software-company
  state: none
created: '2026-08-09'
description: 'Clerio Vision is a development-stage ophthalmic medical device company based in Rochester, New York, commercializing LIRIC (Laser Induced Refractive Index Change) — a non-invasive femtosecond-laser platform, licensed from the University of Rochester''s Center for Visual Science, that alters the refractive index of corneal tissue and of polymer optics without cutting or removing material. The company applies LIRIC across four ophthalmic segments: multifocal soft contact lenses for presbyopia, myopia control in children, post-implant intraocular lens (IOL) optimization after cataract surgery, and incisionless corneal refractive correction. Clerio has raised roughly $40 million from Safar Partners, Armory Square Ventures, Topmark Partners, Proxima Ventures, Atma Capital, Hegemon Capital and the National Science Foundation, and holds more than 90 patents across over 30 families. Its products are lasers, optics and lenses rather than software; the company publishes a single-page
  marketing and investor website and operates no public developer program, API, SDK or developer portal.'
image: https://www.cleriovision.com/Images/CV_logo.jpeg
layout: provider
modified: '2026-08-09'
name: Clerio Vision
nav: Providers
network: true
overview: Clerio Vision is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Ophthalmology, Vision Care, and Health.
random_paper: 27
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.3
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
screenshot: https://apis.io/screenshots/clerio-vision/clerio-vision-2026-09-02T145103.png
security:
- kind: domain-security
  name: Clerio Vision Domain Security
  slug: clerio-vision-domain-security
  summary_line: TLSv1.3 · DMARC
slug: clerio-vision
tags:
- Company
- Medical Devices
- Ophthalmology
- Vision Care
- Health
- Laser Systems
- Contact Lenses
- Medical Technology
website: https://www.cleriovision.com/
---

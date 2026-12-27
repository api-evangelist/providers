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
  url: https://www.vialase.com/
- group: company
  title: ''
  type: Blog
  url: https://www.vialase.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.vialase.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vialase.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vialase/
- group: auth
  href: https://artifacts.apis.io/vialase/security/vialase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vialase-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vialase/llms/vialase-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vialase-llms.txt
- group: other
  href: https://artifacts.apis.io/vialase/privacy/vialase-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vialase-privacy-policy.yml
coverage:
  checked: '2026-09-02'
  detail: ViaLase manufactures a single clinical-stage ophthalmic capital device — the ViaLuxe femtosecond laser with its ViaLens patient interface and ViaVue gonio camera — whose only data connectivity is a Bluetooth-paired tablet at the bedside; vialase.com is an eleven-page WordPress marketing and clinical-education site with no api./developer./docs./status./portal./trust. hostname anywhere in DNS, and the only machine-readable JSON served on the domain is the stock WordPress core REST API at /wp-json/, which is CMS scaffolding rather than a product API.
  evidence:
  - status: 404
    url: https://www.vialase.com/openapi.json
  - status: 404
    url: https://www.vialase.com/graphql
  - status: 404
    url: https://www.vialase.com/llms.txt
  - status: 404
    url: https://www.vialase.com/.well-known/agent-card.json
  - status: 404
    url: https://www.vialase.com/.well-known/security.txt
  - status: 404
    url: https://www.vialase.com/.well-known/api-catalog
  - status: 200
    url: https://www.vialase.com/wp-json/
  - status: 200
    url: https://www.vialase.com/
  reason: not-a-software-company
  state: none
created: '2026-09-02'
description: 'ViaLase, Inc. is a globally-minded, venture and strategic capital-backed, clinical stage medical technology company headquartered in Aliso Viejo, California, founded and led by Tibor Juhasz, PhD. The company develops the ViaLuxe Laser System, which combines femtosecond laser technology with micron-resolution OCT image guidance to perform femtosecond laser image-guided high-precision trabeculotomy (FLigHT) — a noninvasive, non-incisional procedure that creates drainage apertures through the trabecular meshwork to lower intraocular pressure in patients with open-angle glaucoma. The system pairs the ViaLuxe laser with the ViaLens patient interface and the ViaVue gonio camera. The company closed an approximately $40 million Series C financing in April 2024 with participation from Venture Investors Health Fund, Arboretum Ventures and Falcon Vision. The ViaLase Laser received CE Mark approval in the European Union in 2024 for adult patients with primary open-angle glaucoma and is
  under evaluation in a US IDE clinical trial; it is not approved for sale in the United States. ViaLase is a medical device manufacturer rather than a software vendor: it publishes no public API, developer portal, SDK, or machine-readable specification, and vialase.com is a WordPress marketing and clinical-education site.'
image: https://www.vialase.com/wp-content/uploads/2024/07/vialase-social-image.png
layout: provider
modified: '2026-09-02'
name: ViaLase
nav: Providers
network: true
overview: 'ViaLase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Medical Technology, and Ophthalmology.


  ViaLase''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.6
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vialase/vialase-2026-10-11T132932.png
security:
- kind: domain-security
  name: ViaLase Domain Security
  slug: vialase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vialase
tags:
- Company
- Medical Devices
- Healthcare
- Medical Technology
- Ophthalmology
- Glaucoma
- Femtosecond Laser
- Surgical Devices
- Clinical Trials
- Medical Imaging
website: https://www.vialase.com/
---

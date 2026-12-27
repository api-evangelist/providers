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
  url: https://www.sceneray.com
- group: company
  title: ''
  type: About
  url: https://www.sceneray.com/about/
- group: other
  title: ''
  type: Products
  url: https://www.sceneray.com/cpzx/
- group: company
  title: ''
  type: Blog
  url: https://www.sceneray.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sceneray.com/yssm/
- group: auth
  href: https://artifacts.apis.io/sceneray/security/sceneray-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sceneray-domain-security.yml
created: '2026-07-17'
description: SceneRay Medical Technology (Suzhou) Co., Ltd. is a Chinese medical-device and brain-computer-interface company founded in 2011 and headquartered in the Suzhou Industrial Park. It designs and manufactures implantable neuromodulation systems, focusing on Deep Brain Stimulation (DBS) devices and "brain-machine control chip" technology used to treat Parkinson's disease, movement disorders, epilepsy, and treatment-resistant psychiatric conditions. Its product line spans implantable pulse generators, programmable external controllers, and clinician programming systems. SceneRay reports over 100 international patents and 700+ total patent applications, with devices used across 18+ countries. It was surfaced in the API Evangelist network as a portfolio company of the venture firm Qiming. As a medical hardware manufacturer, SceneRay publishes no public developer portal, API, SDK, or other machine-readable technical surface at the time of this enrichment pass.
image: https://www.sceneray.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: SceneRay
nav: Providers
network: true
overview: 'SceneRay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Neuromodulation, Deep Brain Stimulation, and Brain-Computer Interface.


  SceneRay''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 12.1
      score: 4.1
      weight: 0.15
    base: 6.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.78
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sceneray/sceneray-2026-09-02T154546.png
security:
- kind: domain-security
  name: SceneRay Domain Security
  slug: sceneray-domain-security
  summary_line: DMARC
slug: sceneray
tags:
- Company
- Medical Devices
- Neuromodulation
- Deep Brain Stimulation
- Brain-Computer Interface
- Health
- Medical Technology
- China
website: https://www.sceneray.com
---

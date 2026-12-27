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
  href: https://artifacts.apis.io/inventisbio/security/inventisbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inventisbio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inventisbio.com
- group: company
  title: News & Information
  type: Blog
  url: https://www.inventisbio.com/en/news-information/
- group: operate
  title: Contact Us
  type: Support
  url: https://www.inventisbio.com/en/contact-us-2/
created: '2026-07-17'
description: 'InventisBio Co., Ltd. (Shanghai Stock Exchange STAR Market: 688382) is a clinical-stage biopharmaceutical company headquartered in the Pudong New Area of Shanghai, China, with operations in New Jersey, United States. Built on independent R&D capabilities, InventisBio discovers and develops innovative small-molecule and targeted therapies for oncology, autoimmune, and metabolic diseases to address unmet medical needs. The company has advanced multiple drug candidates into clinical trials, including late-stage Phase III programs in non-small cell lung cancer and breast cancer, alongside earlier-stage assets targeting KRAS G12C, synthetic-lethal pathways, hyperuricemia/gout, and plaque psoriasis. It was added to the API Evangelist network as a portfolio company of Qiming Venture Partners. InventisBio is a research-driven pharmaceutical company and does not currently publish a public developer API, SDKs, or API documentation.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/inventisbio.png
layout: provider
modified: '2026-07-19'
name: InventisBio
nav: Providers
network: true
overview: 'InventisBio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Oncology, and Autoimmune Disease.


  InventisBio''s developer surface includes engineering blog, support, and 2 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.57
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inventisbio/inventisbio-2026-07-25T222739.png
security:
- kind: domain-security
  name: InventisBio Domain Security
  slug: inventisbio-domain-security
  summary_line: no transport/DNS hardening detected
slug: inventisbio
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Oncology
- Autoimmune Disease
- Metabolic Disease
- Clinical Trials
- Drug Discovery
- China
website: https://inventisbio.com
---

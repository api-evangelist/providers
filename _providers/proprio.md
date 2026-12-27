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
  href: https://artifacts.apis.io/proprio/security/proprio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proprio-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/proprio/llms/proprio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proprio-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.propriovision.com/
- group: company
  title: ''
  type: About
  url: https://www.propriovision.com/about
- group: other
  title: ''
  type: Technology
  url: https://www.propriovision.com/technology
- group: company
  title: ''
  type: Blog
  url: https://www.propriovision.com/resources
- group: company
  title: ''
  type: Careers
  url: https://www.propriovision.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.propriovision.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/proprio-vision/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Proprio_Vision
- group: other
  href: https://artifacts.apis.io/proprio/privacy/proprio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/proprio-privacy-policy.yml
created: '2026-07-17'
description: Proprio is a Seattle-based surgical technology company modernizing how surgery is predicted, performed, and perfected by combining physician expertise with immersive, intelligent technology. Its FDA-cleared Paradigm platform fuses proprietary light-field imaging, an array of advanced sensors (the Prism sensor array), and artificial intelligence to build a continuous, real-time 3D model of anatomy during spine and orthopedic procedures. Paradigm delivers radiation-free intraoperative measurement, per-vertebra registration, and structured surgical data capture, reducing radiation exposure while streamlining surgical workflows. Founded in 2016 and backed by DCVC, Proprio is commercializing surgical navigation, real-time surgical intelligence, and a growing surgical data registry. Proprio is a hardware- and software-based medical device company; it does not currently publish a public developer API, SDK, or developer portal.
image: https://cdn.prod.website-files.com/6296c202ecfe835c15f4e757/6335fd08b193fc5243c3e222_OG.jpg
layout: provider
modified: '2026-07-20'
name: Proprio
nav: Providers
network: true
overview: 'Proprio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Surgery, Surgical Navigation, Medical Devices, and Medical Technology.


  Proprio''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.3
  coverage:
    artifact_dirs: 6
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
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/proprio/proprio-2026-09-02T152206.png
security:
- kind: domain-security
  name: Proprio Domain Security
  slug: proprio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: proprio
tags:
- Company
- Surgery
- Surgical Navigation
- Medical Devices
- Medical Technology
- Artificial Intelligence
- Computer Vision
- Light Field Imaging
- Spine Surgery
- Healthcare
website: https://www.propriovision.com/
---

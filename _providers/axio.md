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
  href: https://artifacts.apis.io/axio/security/axio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://axiobio.com
- group: agent
  href: https://artifacts.apis.io/axio/llms/axio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axio-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://axiobio.com/insights
- group: operate
  title: ''
  type: Support
  url: https://axiobio.com/contact-us
created: '2026-07-17'
description: Axio Biosolutions Private Limited is a medical technology manufacturer headquartered in Ahmedabad, Gujarat, India, focused on advanced chitosan-based solutions for bleeding control, trauma care, surgical care, and advanced wound care. Its Axiostat hemostatic dressings deliver rapid hemostasis for emergency, military, and surgical bleeding, while its MaxioCel microfiber gelling wound dressings support wound healing, exudate management, and infection risk reduction across chronic and acute wounds. Axio operates its own manufacturing and quality systems and holds FDA and CE regulatory certifications. The company publishes no public API or developer platform; this profile captures its public web and discovery surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/axio.png
layout: provider
modified: '2026-07-18'
name: Axio Biosolutions
nav: Providers
network: true
overview: 'Axio Biosolutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Medical Devices, Medical Technology, and Healthcare.


  Axio Biosolutions'' developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.86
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/axio/axio-2026-07-25T202038.png
security:
- kind: domain-security
  name: Axio Biosolutions Domain Security
  slug: axio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: axio
tags:
- Company
- Manufacturing
- Medical Devices
- Medical Technology
- Healthcare
- Wound Care
- Hemostatic Dressings
- Trauma Care
website: https://axiobio.com
---

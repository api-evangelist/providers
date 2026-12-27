---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/forest-laboratories
- group: company
  title: ''
  type: Website
  url: https://www.forest-laboratories.com
description: Forest Laboratories was a pharmaceutical company that developed, manufactured, and sold branded prescription drugs. It was acquired by Actavis in 2014, which later rebranded as Allergan and is now part of AbbVie. As a defunct entity, Forest Laboratories does not publish any APIs or developer resources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/forest-laboratories.png
layout: provider
modified: '2026-04-28'
name: Forest Laboratories
nav: Providers
network: true
overview: Forest Laboratories is profiled on the [APIs.io](https://apis.io/) network.
press:
- date: ''
  title: Actavis to buy Forest Labs for $25bn
  url: https://www.bbc.com/news/business-26252216
- date: ''
  title: 'Company and People Notes: Forest Labs and AstraZeneca ...'
  url: https://www.pharmtech.com/view/company-and-people-notes-forest-labs-and-astrazeneca-form-pact-endo-coo-resigns-more
- date: ''
  title: Forest Labs swallows Clinical Data pill in $1.2B buyout
  url: https://www.fiercebiotech.com/biotech/forest-labs-swallows-clinical-data-pill-1-2b-buyout
- date: ''
  title: Cypress Bioscience Announces Agreement To Discontinue ...
  url: https://www.drugdiscoveryonline.com/doc/cypress-bioscience-announces-agreement-to-0001
- date: ''
  title: Actavis Completes Forest Laboratories Acquisition
  url: https://www.prnewswire.com/news-releases/actavis-completes-forest-laboratories-acquisition-265361771.html
random_paper: 31
score:
  band: minimal
  composite: 1.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 3.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.13
  coverage:
    artifact_dirs: 5
    catalog_earned: 19.0
    catalog_earned_first_party: 0.0
    catalog_gap: 96.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 33.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: never_enriched
  previous_composite: 1.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: forest-laboratories
website: https://www.forest-laboratories.com
---

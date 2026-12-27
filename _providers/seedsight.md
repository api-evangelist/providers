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
  href: https://artifacts.apis.io/seedsight/security/seedsight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seedsight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seedsight.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seedsight.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://seedsight.io/news
- group: other
  href: https://artifacts.apis.io/seedsight/privacy/seedsight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seedsight-privacy-policy.yml
created: '2026-07-17'
description: Seedsight is a Porto, Portugal and Delaware, USA based agri-food technology company applying artificial intelligence and optical sensing to the cereal and grain value chain. Its platform helps farmers, traders, millers, and food processors make smarter, faster, and safer decisions through contaminant and safety screening, biological-fingerprinting traceability for origin and variety identification, Flour Extraction Rate yield prediction, and Flour Rheology quality prediction. Backed by Techstars, Seedsight raised roughly EUR 1.78M to reduce agri-food waste. At present the company exposes no public developer API, SDK, or developer portal; this profile tracks its identity and domain security posture in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/seedsight.png
layout: provider
modified: '2026-07-21'
name: Seedsight
nav: Providers
network: true
overview: 'Seedsight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Food, Artificial Intelligence, and Optical-Sensing.


  Seedsight''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.25
  coverage:
    artifact_dirs: 5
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seedsight/seedsight-2026-09-02T154738.png
security:
- kind: domain-security
  name: Seedsight Domain Security
  slug: seedsight-domain-security
  summary_line: TLSv1.3 · DMARC
slug: seedsight
tags:
- Company
- Agriculture
- Food
- Artificial Intelligence
- Optical-Sensing
- Grain
- Traceability
- Food Safety
- Supply Chain
website: https://seedsight.io/
---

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
  href: https://artifacts.apis.io/evreka/security/evreka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evreka-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evreka.co
- group: company
  title: ''
  type: Blog
  url: https://evreka.co/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evreka.co/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://evreka.co/contact-us/
- group: other
  href: https://artifacts.apis.io/evreka/privacy/evreka-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evreka-privacy-policy.yml
created: '2026-07-17'
description: Evreka is a smart waste and recycling management technology company offering an end-to-end "Sustainability as a Service" platform that digitizes the entire waste management lifecycle. Its software suite spans operations, fleet, asset, MRF, and workforce management, route optimization, citizen engagement, and EPR/PRO management, complemented by IoT hardware such as fill-level sensors, vehicle and container trackers, and RFID readers. Evreka serves dumpster rental, recycling centers, medical, hazardous and liquid waste, construction and demolition, local authorities, and cross-border waste operators. Backed by 500 Global, it is tracked in the API Evangelist network; no public API or developer portal is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/evreka.png
layout: provider
modified: '2026-07-19'
name: Evreka
nav: Providers
network: true
overview: 'Evreka is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Waste Management, Recycling, Sustainability, and IoT.


  Evreka''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.57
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evreka/evreka-2026-07-25T213818.png
security:
- kind: domain-security
  name: Evreka Domain Security
  slug: evreka-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: evreka
tags:
- Company
- Waste Management
- Recycling
- Sustainability
- IoT
- Fleet Management
- Route Optimization
- Environmental
- Software-as-a-Service
- Asset Management
website: https://evreka.co
---

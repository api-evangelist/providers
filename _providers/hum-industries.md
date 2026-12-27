---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  type: Blog
  url: https://humindustries.com/blog/
- group: auth
  href: https://artifacts.apis.io/hum-industries/security/hum-industries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hum-industries-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://humindustries.com
- group: start
  title: ''
  type: SignUp
  url: https://humindustries.com
created: '2026-07-17'
description: HUM Industries is a consumer hardware company building a wearable AI assistant designed to enhance social presence. The device records conversations locally, maintains a rolling buffer of recent audio, and surfaces contextual information such as names, personal details, and commitments back to the wearer through subtle audio cues. The company frames the product as giving people "the freedom to forget" by offloading memory to the device so they can stay present in the moment. At the time of profiling the product is pre-launch, offered through a preorder waitlist, with no public API, developer portal, or third-party integration surface. Backed by a16z; added to the API Evangelist network as a portfolio lead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hum-industries.png
layout: provider
modified: '2026-10-06'
name: HUM Industries
nav: Providers
network: true
overview: 'HUM Industries is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wearables, Artificial Intelligence, Consumer Hardware, and Voice.


  HUM Industries'' developer surface includes engineering blog, signup flow, and 2 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.75
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hum-industries/hum-industries-2026-07-25T221641.png
security:
- kind: domain-security
  name: HUM Industries Domain Security
  slug: hum-industries-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hum-industries
tags:
- Company
- Wearables
- Artificial Intelligence
- Consumer Hardware
- Voice
- Memory
- AI Assistant
website: https://humindustries.com
---

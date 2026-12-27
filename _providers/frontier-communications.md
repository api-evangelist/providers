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
  href: https://artifacts.apis.io/frontier-communications/security/frontier-communications-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontier-communications-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/frontier-communications
- group: company
  title: ''
  type: Website
  url: https://www.frontier-communications.com
description: Frontier Communications is a leading communications and technology provider offering broadband internet, video, and voice services to residential and business customers in multiple U.S. states.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/frontier-communications.png
layout: provider
modified: '2026-04-28'
name: Frontier Communications
nav: Providers
network: true
overview: Frontier Communications is profiled on the [APIs.io](https://apis.io/) network.
press:
- date: ''
  title: Frontier Communications
  url: https://www.databricks.com/customers/frontier-communications
- date: ''
  title: Verizon Communications Inc. said its acquisition of Frontier ...
  url: https://www.facebook.com/13WHAM/posts/verizon-communications-inc-said-its-acquisition-of-frontier-communications-will-/928703739299379/
- date: ''
  title: Verizon Acquires Frontier Communications
  url: https://www.benton.org/headlines/verizon-acquires-frontier-communications
- date: ''
  title: Verizon buying Frontier in $20B deal
  url: https://apnews.com/article/verizon-frontier-ai-iot-fiber-f67a9a1c160815e57c2bb949f19bd0ee
- date: ''
  title: Frontier Launches Network-as-a-Service for ...
  url: https://www.businesswire.com/news/home/20240125901225/en/Frontier-Launches-Network-as-a-Service-for-Business-Customers
random_paper: 31
score:
  band: minimal
  composite: 1.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 3.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.16
  coverage:
    artifact_dirs: 6
    catalog_earned: 14.0
    catalog_earned_first_party: 0.0
    catalog_gap: 101.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 32.1
    operational_transparency: 0.0
  previous_composite: 1.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frontier-communications/frontier-communications-2026-06-20T181555.png
security:
- kind: domain-security
  name: Frontier Communications Domain Security
  slug: frontier-communications-domain-security
  summary_line: no transport/DNS hardening detected
slug: frontier-communications
website: https://www.frontier-communications.com
---

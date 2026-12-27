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
  type: Blog
  url: https://www.neuehealth.com/news
- group: auth
  href: https://artifacts.apis.io/neuehealth/security/neuehealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuehealth-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/neuehealth
- group: company
  title: ''
  type: Website
  url: https://neuehealth.com/
- group: start
  title: ''
  type: Portal
  url: https://neuehealth.com/partners/portal
created: '2026-05-04'
description: 'NeueHealth operates a healthcare platform that aligns interests across consumers, payors, and providers to enable value-driven, consumer-centric care. The company serves more than 600,000 health consumers and manages approximately $2.5 billion in medical expenses through partnerships with 21 payors and over 3,000 affiliated providers. NeueHealth operates two segments: NeueCare for direct clinical delivery and NeueSolutions for supporting independent providers in performance-based care arrangements.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neuehealth.png
layout: provider
modified: '2026-10-06'
name: NeueHealth
nav: Providers
network: true
overview: 'NeueHealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Value-Based Care, Health Insurance, Population Health, and ACO.


  NeueHealth''s developer surface includes engineering blog, developer portal, and 3 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 6.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.57
  coverage:
    artifact_dirs: 5
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/neuehealth/neuehealth-2026-06-20T190219.png
security:
- kind: domain-security
  name: NeueHealth Domain Security
  slug: neuehealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neuehealth
tags:
- Healthcare
- Value-Based Care
- Health Insurance
- Population Health
- ACO
website: https://neuehealth.com/
---

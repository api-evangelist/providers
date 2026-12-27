---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.behaviosec.com'', ''status'': 301, ''note'': ''declared website redirects to https://risk.lexisnexis.com/products/behaviosec — a different registrable domain (behaviosec.com -> lexisnexis.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: other
  title: LexisNexis Risk Solutions
  type: ParentCompany
  url: https://apis.io/providers/lexisnexis-risk-solutions/
- group: company
  title: ''
  type: Website
  url: https://www.behaviosec.com
- group: other
  title: ''
  type: ProductPage
  url: https://risk.lexisnexis.com/products/behaviosec
- group: auth
  href: https://artifacts.apis.io/behaviosec/security/behaviosec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/behaviosec-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/behaviosec/llms/behaviosec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/behaviosec-llms.txt
created: '2026-07-17'
description: BehavioSec is a behavioral biometrics and behavioral intelligence platform that continuously authenticates users and detects fraud by analyzing how people interact with digital environments — mouse movements, typing rhythm and cadence, touch gestures, and device handling — producing real-time, explainable risk scores. Originally a Swedish company spun out of research at Luleå University of Technology, BehavioSec was acquired by LexisNexis Risk Solutions in 2022 and is now delivered as part of the LexisNexis Dynamic Decision Platform, integrating with ThreatMetrix for combined device and behavioral intelligence. It detects account takeover, bots, remote access tool (RAT) fraud, and social-engineering scams across financial services, ecommerce, gaming, telecommunications, and travel. Access is via an enterprise API; there is no public developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/behaviosec.png
layout: provider
modified: '2026-07-18'
name: BehavioSec
nav: Providers
network: true
overview: BehavioSec is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Behavioral Biometrics, Fraud Prevention, and Authentication.
random_paper: 9
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 17.9
      score: 3.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.34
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 3.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/behaviosec/behaviosec-2026-07-25T202659.png
security:
- kind: domain-security
  name: BehavioSec Domain Security
  slug: behaviosec-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: behaviosec
tags:
- Company
- Enterprise
- Behavioral Biometrics
- Fraud Prevention
- Authentication
- Identity
- Security
- Risk Management
- Continuous Authentication
website: https://www.behaviosec.com
---

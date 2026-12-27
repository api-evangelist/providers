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
  - '{''url'': ''https://nortonlifelock.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.gendigital.com/us/en/ — a different registrable domain (nortonlifelock.com -> gendigital.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/nortonlifelock/security/nortonlifelock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nortonlifelock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nortonlifelock.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nortonlifelock
created: '2026-07-17'
description: 'NortonLifeLock was a consumer cyber-safety company built from the Norton antivirus / consumer security business and the LifeLock identity-theft-protection brand, offering device security, VPN, password management, dark-web monitoring, and identity restoration to individuals and families. It was formed in 2019 when Symantec sold its enterprise-security business to Broadcom and renamed the remaining consumer unit NortonLifeLock, and in September 2022 it merged with Avast to form Gen Digital (NASDAQ: GEN), the current parent of Norton, LifeLock, Avast, AVG, Avira, and CCleaner. The company sells consumer subscription products rather than a public developer platform: nortonlifelock.com now redirects to gendigital.com, and there is no first-party public REST/OAuth developer API, SDK, or developer portal. This profile was surfaced as a portfolio lead and enriched to record that no public API surface exists.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nortonlifelock.png
layout: provider
modified: '2026-07-20'
name: NortonLifeLock
nav: Providers
network: true
overview: NortonLifeLock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Consumer Security, Identity Protection, and Antivirus.
random_paper: 33
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.67
  coverage:
    artifact_dirs: 5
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
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nortonlifelock/nortonlifelock-2026-08-07T185533.png
security:
- kind: domain-security
  name: NortonLifeLock Domain Security
  slug: nortonlifelock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nortonlifelock
tags:
- Company
- Cybersecurity
- Consumer Security
- Identity Protection
- Antivirus
- VPN
- Privacy
- Anti Malware
website: https://nortonlifelock.com
---

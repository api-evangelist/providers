---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.gem.security/'', ''status'': 308, ''note'': ''declared website redirects to https://www.wiz.io/blog/wiz-acquires-gem-security-to-reinvent-threat-detection-in-the-cloud — a different registrable domain (gem.security -> wiz.io), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  title: Wiz
  type: ParentCompany
  url: https://apis.io/providers/wiz/
- group: auth
  href: https://artifacts.apis.io/gem/security/gem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gem-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gem.security/
created: '2026-07-17'
description: 'Gem Security was a cloud detection and response (CDR) company, founded in 2022 in Tel Aviv, that built a real-time cloud threat detection, investigation, and response platform to shorten the time to investigate and contain cloud-native attacks. It raised roughly $34M from Team8, GGV/Notable Capital, IBM Ventures, Cisco Investments, and Silicon Valley CISO Investments, and was acquired by Wiz for about $350M in April 2024 to expand Wiz''s CDR offering. Gem no longer operates as an independent product: the gem.security domain permanently redirects to Wiz and there is no standalone Gem developer portal, public API, OpenAPI, SDK, or documentation surface to enrich. This record is retained as an acquired-company / portfolio lead.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gem.png
layout: provider
modified: '2026-07-19'
name: Gem
nav: Providers
network: true
overview: Gem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cloud Security, Cloud Detection and Response, and CDR.
random_paper: 33
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.66
      facet: regulatory
      mean: 20.4
      score: 2.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.17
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gem/gem-2026-07-25T215523.png
security:
- kind: domain-security
  name: Gem Domain Security
  slug: gem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gem
tags:
- Company
- Security
- Cloud Security
- Cloud Detection and Response
- CDR
- Threat Detection
- Acquired
website: https://www.gem.security/
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://datarank.com'', ''status'': 301, ''note'': ''declared website redirects to https://sproutsocial.com/ — a different registrable domain (datarank.com -> sproutsocial.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  title: Sprout Social
  type: ParentCompany
  url: https://apis.io/providers/sprout-social/
- group: auth
  href: https://artifacts.apis.io/ttagg/security/ttagg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ttagg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datarank.com
- group: agent
  href: https://artifacts.apis.io/ttagg/llms/ttagg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ttagg-llms.txt
created: '2026-07-17'
description: TTAGG was a social media analytics startup founded in October 2011 in Fayetteville, Arkansas, and backed by 500 Global. It rebranded as DataRank in 2013, providing brand managers with tools to monitor and rank conversations about their brands and competitors across social media, blogs, forums, and e-commerce sites. DataRank was acquired by Simply Measured in 2015, which was in turn acquired by Sprout Social in 2017. The company no longer operates independently and publishes no public API; datarank.com redirects to sproutsocial.com and ttagg.com is parked.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ttagg.png
layout: provider
modified: '2026-07-21'
name: TTAGG
nav: Providers
network: true
overview: TTAGG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Analytics, Sentiment Analysis, and Brand Monitoring.
random_paper: 15
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ttagg/ttagg-2026-10-11T194011.png
security:
- kind: domain-security
  name: TTAGG Domain Security
  slug: ttagg-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ttagg
tags:
- Company
- Social Media
- Analytics
- Sentiment Analysis
- Brand Monitoring
- Acquired
website: https://datarank.com
---

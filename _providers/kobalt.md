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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.kobaltmusic.com
- group: start
  title: ''
  type: Login
  url: https://portal.kobaltmusic.com
- group: agent
  href: https://artifacts.apis.io/kobalt/well-known/kobalt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kobalt-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kobalt/well-known/kobalt-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kobalt-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.kobaltmusic.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/kobalt/security/kobalt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kobalt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kobalt/security/kobalt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kobalt-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kobalt/llms/kobalt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kobalt-llms.txt
created: '2026-07-17'
description: 'Kobalt Music Group is an independent music rights management and administrative publishing company founded in 2000 by Willard Ahdritz, operating from New York and London. Unlike traditional publishers it administers copyrights rather than owning them, running Kobalt Music Publishing, a neighbouring rights division, and AMRA, the digital-first collection society it acquired in 2014. Royalty and rights processing runs on KTech, the rights and content management platform built to independently serve both Kobalt Music Publishing and AMRA at the scale of billions of music micro-transactions, with songwriters and rightsholders viewing statements and analytics through the authenticated Kobalt Portal. Kobalt publishes no public developer program: a 2026-07-19 probe found no developer portal, no API documentation, no OpenAPI or AsyncAPI description, and no API discovery documents under /.well-known/. Integration is arranged commercially through Kobalt or KTech rather than through a
  self-service API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kobalt.png
layout: provider
modified: '2026-07-19'
name: Kobalt
nav: Providers
network: true
overview: Kobalt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Music Publishing, Rights Management, and Royalties.
random_paper: 37
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 8.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.01
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kobalt/kobalt-2026-07-25T224028.png
security:
- kind: domain-security
  name: Kobalt Domain Security
  slug: kobalt-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Kobalt Vulnerability Disclosure
  slug: kobalt-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kobalt
tags:
- Company
- Music
- Music Publishing
- Rights Management
- Royalties
- Copyright
- Media and Entertainment
- Enterprise
website: https://www.kobaltmusic.com
---

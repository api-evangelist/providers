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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://distributional.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://distributional.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/distributional/security/distributional-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/distributional-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/distributional/well-known/distributional-security.txt
  title: ''
  type: Security
  url: well-known/distributional-security.txt
- group: auth
  href: https://artifacts.apis.io/distributional/security/distributional-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/distributional-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://distributional.com
- group: auth
  href: https://artifacts.apis.io/distributional/well-known/distributional-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/distributional-security.txt
- group: agent
  href: https://artifacts.apis.io/distributional/well-known/distributional-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/distributional-well-known.yml
- group: agent
  href: https://artifacts.apis.io/distributional/llms/distributional-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/distributional-llms.txt
created: '2026-07-17'
description: 'Distributional is an a16z-backed company (security contact Scott Clark) tracked in the API Evangelist network. As of July 2026 distributional.com serves a pre-launch holding page ("Something new is coming") with no public API, backend, or authentication surface. The site does publish machine-readable discovery surfaces, however: an RFC 9116 security.txt at /.well-known/security.txt and an llms.txt with plain-markdown page twins for direct LLM ingestion. This profile captures those published surfaces and probed domain-security posture, and will be enriched further once the company launches a developer or API offering.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/distributional.png
layout: provider
modified: '2026-10-06'
name: Distributional
nav: Providers
network: true
overview: 'Distributional is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, AI Testing, and Reliability.


  Distributional''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.83
  coverage:
    artifact_dirs: 7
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
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/distributional/distributional-2026-07-25T212114.png
security:
- kind: domain-security
  name: Distributional Domain Security
  slug: distributional-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Distributional Vulnerability Disclosure
  slug: distributional-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: distributional
tags:
- Company
- Artificial Intelligence
- Machine Learning
- AI Testing
- Reliability
- MLOps
website: https://distributional.com
---

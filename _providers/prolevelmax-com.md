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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'ProLevelMax API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: ProLevelMax API
  slug: prolevelmax-com-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/prolevelmax-com/rules/prolevelmax-com-rules.yml
  title: ''
  type: Spectral
  url: rules/prolevelmax-com-rules.yml
- group: design
  href: https://artifacts.apis.io/prolevelmax-com/json-ld/prolevelmax-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prolevelmax-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/prolevelmax-com/vocabulary/prolevelmax-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prolevelmax-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/prolevelmax-com/data-model/prolevelmax-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prolevelmax-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://prolevelmax.com/security
- group: design
  href: https://artifacts.apis.io/prolevelmax-com/conformance/prolevelmax-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prolevelmax-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prolevelmax-com/llms/prolevelmax-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prolevelmax-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/prolevelmax-com/well-known/prolevelmax-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prolevelmax-com-security.txt
- group: agent
  href: https://artifacts.apis.io/prolevelmax-com/well-known/prolevelmax-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prolevelmax-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/prolevelmax-com/hosts/prolevelmax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prolevelmax-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://prolevelmax.com/security
- group: operate
  title: ''
  type: Roadmap
  url: https://prolevelmax.com/roadmap
- group: docs
  title: ''
  type: Documentation
  url: https://prolevelmax.com/docs
- group: auth
  href: https://artifacts.apis.io/prolevelmax-com/security/prolevelmax-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prolevelmax-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/prolevelmax-com/security/prolevelmax-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/prolevelmax-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/prolevelmax-com/security/prolevelmax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prolevelmax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prolevelmax.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://prolevelmax.com/mcp
  - status: 200
    url: https://prolevelmax.com/
  reason: partner-login
  state: gated
created: '2026-11-21'
description: ProLevelMax provides real-time social media data streams for AI applications, aggregating posts, comments, profiles, and engagement metrics from over 157 platforms including Reddit, TikTok, Instagram, X, YouTube, Xiaohongshu, and Douyin. The service offers pay‑per‑use pricing and aims to empower developers with up‑to‑date social insights for training and inference. It targets AI developers, data scientists, and enterprises seeking comprehensive social context across global platforms.
image: https://prolevelmax.com/assets/og.png
json_schemas:
- name: PostV1RunRequest
  property_count: 2
  slug: prolevelmax-com-post-v1-run-request
jsonld:
- class_count: 1
  name: Prolevelmax Com Context
  property_count: 2
  slug: prolevelmax-com-context
layout: provider
modified: '2026-11-21'
name: ProLevelMax
nav: Providers
network: true
overview: 'ProLevelMax is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media Data, Data API, Marketing, Brand Monitoring, and User Research.


  The ProLevelMax catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ProLevelMax''s developer surface includes documentation and 16 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: ProLevelMax API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: prolevelmax-com-rules
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    base: 19.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.46
  coverage:
    artifact_dirs: 16
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 9.6
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ProLevelMax Domain Security
  slug: prolevelmax-com-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: ProLevelMax Vulnerability Disclosure
  slug: prolevelmax-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ProLevelMax Trust Center
  slug: prolevelmax-com-trust-center
  summary_line: SOC 2, ISO 27001
slug: prolevelmax-com
tags:
- Social Media Data
- Data API
- Marketing
- Brand Monitoring
- User Research
- Competitor Analysis
website: https://prolevelmax.com/
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 11.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.zumba.com/en-US/blog
- group: auth
  href: https://artifacts.apis.io/zumba-fitness/security/zumba-fitness-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zumba-fitness-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zumba-fitness/security/zumba-fitness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zumba-fitness-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.zumba.com/
created: '2026-07-17'
description: Zumba Fitness is a company surfaced as a portfolio company of insight-partners and added to the API Evangelist network as a stub for enrichment. This profile is a lead awaiting the enrichment pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zumba-fitness.png
layout: provider
modified: '2026-10-06'
name: Zumba Fitness
nav: Providers
network: true
overview: 'Zumba Fitness is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Zumba Fitness'' developer surface includes engineering blog and 3 more developer resources.'
random_paper: 32
scopes:
- name: Zumba Fitness Scopes
  scope_count: 3
  slug: zumba-fitness-scopes
  summary_line: 3 scopes
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 7.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.76
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 9.5
  previous_composite: 9.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zumba-fitness/zumba-fitness-2026-09-02T171857.png
security:
- kind: authentication
  name: Zumba Fitness Authentication
  slug: zumba-fitness-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zumba Fitness Domain Security
  slug: zumba-fitness-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Zumba Fitness Vulnerability Disclosure
  slug: zumba-fitness-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zumba-fitness
tags:
- Company
website: http://www.zumba.com/
---

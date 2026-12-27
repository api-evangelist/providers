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
  type: Blog
  url: https://www.singulate.com/blog
- group: auth
  href: https://artifacts.apis.io/singulate/security/singulate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/singulate-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.singulate.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/singulate/well-known/singulate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/singulate-security.txt
- group: agent
  href: https://artifacts.apis.io/singulate/well-known/singulate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/singulate-well-known.yml
- group: auth
  href: https://artifacts.apis.io/singulate/security/singulate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/singulate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://singulate.com
created: '2026-07-17'
description: Singulate is a company surfaced as a portfolio company of seedcamp and added to the API Evangelist network as a stub for enrichment. This profile is a lead awaiting the enrichment pipeline.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/singulate.png
layout: provider
modified: '2026-10-06'
name: Singulate
nav: Providers
network: true
overview: 'Singulate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Singulate''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 4.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 4.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.3
  coverage:
    artifact_dirs: 6
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 30.4
    operational_transparency: 9.5
  previous_composite: 4.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/singulate/singulate-2026-09-02T155616.png
security:
- kind: domain-security
  name: Singulate Domain Security
  slug: singulate-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Singulate Vulnerability Disclosure
  slug: singulate-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: singulate
tags:
- Company
website: http://singulate.com
---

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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/openshorts-co/llms/openshorts-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openshorts-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/openshorts-co/well-known/openshorts-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openshorts-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/openshorts-co/hosts/openshorts-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openshorts-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/openshorts-co/vendors/openshorts-co-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openshorts-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openshorts.co/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://openshorts.co/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openshorts.co/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://openshorts.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://openshorts.co/blog
- group: auth
  href: https://artifacts.apis.io/openshorts-co/security/openshorts-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openshorts-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openshorts.co
- group: docs
  title: ''
  type: Documentation
  url: https://openshorts.co/llms.txt
coverage:
  checked: '2026-12-24'
  detail: 'Identity guard (roadmap#1203): the record names openshorts.co, but the body the pass wrote describes a different business -- the recorded name ''openshorts.co'' was replaced with ''Shortvane'', which shares nothing with it'
  evidence:
  - status: null
    url: https://openshorts.co
  reason: domain-reassigned
  state: none
created: '2026-12-24'
description: 'openshorts.co is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://openshorts.co/og.jpg
layout: provider
modified: '2026-12-24'
name: openshorts.co
nav: Providers
network: true
overview: 'openshorts.co is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  openshorts.co''s developer surface includes support, pricing, engineering blog, documentation, and 8 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 12.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.29
  coverage:
    artifact_dirs: 6
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 37.5
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: openshorts.co Domain Security
  slug: openshorts-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openshorts-co
tags:
- Company
website: https://openshorts.co
---

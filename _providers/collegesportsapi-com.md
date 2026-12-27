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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/collegesportsapi-com/llms/collegesportsapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/collegesportsapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/collegesportsapi-com/well-known/collegesportsapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/collegesportsapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/collegesportsapi-com/hosts/collegesportsapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/collegesportsapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/collegesportsapi-com/vendors/collegesportsapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/collegesportsapi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.collegesportsapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.collegesportsapi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://collegesportsapi.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.collegesportsapi.com/login
- group: auth
  href: https://artifacts.apis.io/collegesportsapi-com/security/collegesportsapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/collegesportsapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://collegesportsapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://collegesportsapi.com/docs/
coverage:
  checked: '2026-12-09'
  detail: 'Identity guard (roadmap#1203): the record names College Sports API, but the body the pass wrote describes a different business -- the recorded name ''College Sports API'' was replaced with ''OWSH Unlimited LLC'', which shares nothing with it'
  evidence:
  - status: null
    url: https://collegesportsapi.com
  reason: domain-reassigned
  state: none
created: '2026-12-09'
description: 'College Sports API is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://collegesportsapi.com/og.png
layout: provider
modified: '2026-12-09'
name: College Sports API
nav: Providers
network: true
overview: 'College Sports API is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  College Sports API''s developer surface includes pricing, documentation, and 9 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.74
  coverage:
    artifact_dirs: 6
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: College Sports API Domain Security
  slug: collegesportsapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: collegesportsapi-com
tags:
- Company
website: https://collegesportsapi.com
---

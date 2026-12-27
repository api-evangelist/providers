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
- group: auth
  href: https://artifacts.apis.io/dedyn-io/security/dedyn-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dedyn-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dedyn-io/well-known/dedyn-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dedyn-io-security.txt
- group: agent
  href: https://artifacts.apis.io/dedyn-io/well-known/dedyn-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dedyn-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/dedyn-io/hosts/dedyn-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dedyn-io-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.dedyn.io/
- group: auth
  href: https://artifacts.apis.io/dedyn-io/security/dedyn-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dedyn-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dedyn-io/security/dedyn-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dedyn-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dedyn.io/
coverage:
  checked: '2026-12-24'
  detail: 'Identity guard (roadmap#1203): the record names channel-lab, but the body the pass wrote describes a different business -- the recorded name ''channel-lab'' was replaced with ''deSEC'', which shares nothing with it'
  evidence:
  - status: null
    url: https://dedyn.io/
  reason: domain-reassigned
  state: none
created: '2026-12-24'
description: 'channel-lab is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-24'
name: channel-lab
nav: Providers
network: true
overview: 'channel-lab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  channel-lab''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 5.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.18
  coverage:
    artifact_dirs: 5
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 37.5
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: channel-lab Domain Security
  slug: dedyn-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: channel-lab Vulnerability Disclosure
  slug: dedyn-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dedyn-io
tags:
- Company
website: https://dedyn.io/
---

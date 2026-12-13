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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/xrechnung-pro-de/well-known/xrechnung-pro-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xrechnung-pro-de-security.txt
- group: agent
  href: https://artifacts.apis.io/xrechnung-pro-de/well-known/xrechnung-pro-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xrechnung-pro-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/xrechnung-pro-de/hosts/xrechnung-pro-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xrechnung-pro-de-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xrechnung-pro.de/datenschutz
- group: auth
  href: https://artifacts.apis.io/xrechnung-pro-de/security/xrechnung-pro-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xrechnung-pro-de-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://xrechnung-pro.de/ki-agenten
created: '2026-12-08'
description: 'XRechnung Pro is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
image: https://xrechnung-pro.de/opengraph-image?e09e330cd5f84e6c
layout: provider
modified: '2026-12-08'
name: XRechnung Pro
nav: Providers
network: true
overview: 'XRechnung Pro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  XRechnung Pro''s developer surface includes documentation and 5 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 8.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.11
  coverage:
    artifact_dirs: 5
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 41.1
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: XRechnung Pro Domain Security
  slug: xrechnung-pro-de-domain-security
  summary_line: DMARC
slug: xrechnung-pro-de
tags:
- Company
---

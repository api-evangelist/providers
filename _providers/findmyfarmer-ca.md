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
- group: auth
  href: https://artifacts.apis.io/findmyfarmer-ca/security/findmyfarmer-ca-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/findmyfarmer-ca-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/findmyfarmer-ca/well-known/findmyfarmer-ca-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/findmyfarmer-ca-security.txt
- group: agent
  href: https://artifacts.apis.io/findmyfarmer-ca/well-known/findmyfarmer-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findmyfarmer-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/findmyfarmer-ca/hosts/findmyfarmer-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findmyfarmer-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/findmyfarmer-ca/vendors/findmyfarmer-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findmyfarmer-ca-vendors.yml
- group: auth
  href: https://artifacts.apis.io/findmyfarmer-ca/security/findmyfarmer-ca-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/findmyfarmer-ca-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/findmyfarmer-ca/security/findmyfarmer-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findmyfarmer-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findmyfarmer.ca/
created: '2026-11-08'
description: 'findmyfarmer-ca is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-08'
name: findmyfarmer-ca
nav: Providers
network: true
overview: findmyfarmer-ca is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 5
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    base: 4.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.81
  coverage:
    artifact_dirs: 5
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 37.5
    operational_transparency: 9.5
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: findmyfarmer-ca Domain Security
  slug: findmyfarmer-ca-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: findmyfarmer-ca Vulnerability Disclosure
  slug: findmyfarmer-ca-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: findmyfarmer-ca
tags:
- Company
website: https://findmyfarmer.ca/
---

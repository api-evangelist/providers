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
    agent_card: conformant
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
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
  score: 30.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: India's open restaurant graph API
  name: IndiaRestros API
  slug: indiarestros-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://indiarestros.com/terms
- group: design
  href: https://artifacts.apis.io/indiarestros-com/conformance/indiarestros-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indiarestros-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/indiarestros-com/llms/indiarestros-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indiarestros-com-llms.txt
- group: other
  href: https://artifacts.apis.io/indiarestros-com/a2a/indiarestros-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/indiarestros-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/indiarestros-com/well-known/indiarestros-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/indiarestros-com-security.txt
- group: agent
  href: https://artifacts.apis.io/indiarestros-com/well-known/indiarestros-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/indiarestros-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/indiarestros-com/hosts/indiarestros-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indiarestros-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/indiarestros-com/vendors/indiarestros-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indiarestros-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/indiarestros-com/security/indiarestros-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/indiarestros-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/indiarestros-com/security/indiarestros-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indiarestros-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://indiarestros.com/
created: '2026-11-12'
description: 'indiarestros-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-12'
name: indiarestros-com
nav: Providers
network: true
overview: indiarestros-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 27
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 8.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 9.5
  previous_composite: 9.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: indiarestros-com Domain Security
  slug: indiarestros-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: indiarestros-com Vulnerability Disclosure
  slug: indiarestros-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: indiarestros-com
tags:
- Company
website: https://indiarestros.com/
---

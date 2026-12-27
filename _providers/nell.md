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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/nell/security/nell-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nell-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/nell/llms/nell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nell-llms.txt
- group: agent
  href: https://artifacts.apis.io/nell/well-known/nell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nell-well-known.yml
- group: other
  href: https://artifacts.apis.io/nell/hosts/nell-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nell-hosts.yml
- group: other
  href: https://artifacts.apis.io/nell/vendors/nell-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nell-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nell/security/nell-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nell-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nell/security/nell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nell.ai
coverage:
  checked: '2026-12-23'
  detail: Front page returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://nell.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-23'
description: 'Nell is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio; backed by homebrew) and added to the network as a stub for full-pipeline profiling.'
image: https://nell.ai/api/og/private-beta
layout: provider
modified: '2026-12-23'
name: Nell
nav: Providers
network: true
overview: Nell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 27
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 4.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.72
  coverage:
    artifact_dirs: 8
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 37.5
    operational_transparency: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nell Domain Security
  slug: nell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nell Vulnerability Disclosure
  slug: nell-vulnerability-disclosure
  summary_line: no policy recorded
slug: nell
tags:
- Company
website: https://nell.ai
---

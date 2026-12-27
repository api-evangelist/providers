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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/invertix/llms/invertix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invertix-llms.txt
- group: agent
  href: https://artifacts.apis.io/invertix/well-known/invertix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/invertix-well-known.yml
- group: other
  href: https://artifacts.apis.io/invertix/hosts/invertix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invertix-hosts.yml
- group: other
  href: https://artifacts.apis.io/invertix/vendors/invertix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/invertix-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.invertix.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://www.invertix.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.invertix.ai/privacy
- group: auth
  href: https://artifacts.apis.io/invertix/security/invertix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invertix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.invertix.ai
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.invertix.ai
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Invertix builds AI agents for energy infrastructure, enabling operators to monitor assets, investigate issues, and coordinate workflows across teams. Their platform connects operational data, applies superintelligence to critical infrastructure, and offers customizable AI workforce solutions for asset management, power generation, and energy operations. Invertix aims to enhance reliability and efficiency of energy systems through AI-driven insights and automation.
image: https://www.invertix.ai/logo.png
layout: provider
modified: '2026-12-17'
name: Invertix
nav: Providers
network: true
overview: Invertix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Energy, Infrastructure, and Automation.
random_paper: 9
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 13.2
      score: 13.6
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Invertix Domain Security
  slug: invertix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: invertix
tags:
- Company
- Artificial Intelligence
- Energy
- Infrastructure
- Automation
website: https://www.invertix.ai
---

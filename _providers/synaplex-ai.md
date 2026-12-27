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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/synaplex-ai/hosts/synaplex-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/synaplex-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/synaplex-ai/vendors/synaplex-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/synaplex-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evanfollis
- group: auth
  href: https://artifacts.apis.io/synaplex-ai/security/synaplex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synaplex-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://synaplex.ai/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI or other machine-readable spec found at api.synaplex.ai endpoints.
  evidence:
  - status: error
    url: https://api.synaplex.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Synaplex is a systematic discovery platform that aggregates external sources into typed conjectures, registers falsifiable claims, and publishes findings only when supported by evidence and an accepting decision. It provides a public research system with transparent methodology, case studies, lineage records, and source documentation, aiming to make epistemic state inspectable and reproducible for developers and researchers.
image: https://synaplex.ai/social-card.svg
layout: provider
modified: '2026-11-26'
name: Synaplex
nav: Providers
network: true
overview: Synaplex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Discovery, Research, Open Data, and Knowledge.
random_paper: 11
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 13.3
      score: 1.1
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.61
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Synaplex Domain Security
  slug: synaplex-ai-domain-security
  summary_line: TLSv1.3
slug: synaplex-ai
tags:
- Company
- Discovery
- Research
- Open Data
- Knowledge
website: https://synaplex.ai/
---

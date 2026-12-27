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
api_count: 1
apis:
- description: MCP-based API for French cadastral data and geographic queries.
  name: Parcellaire API
  slug: parcellaire-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/parcellai-re/security/parcellai-re-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/parcellai-re-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/parcellai-re/llms/parcellai-re-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parcellai-re-llms.txt
- group: auth
  href: https://artifacts.apis.io/parcellai-re/well-known/parcellai-re-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/parcellai-re-security.txt
- group: agent
  href: https://artifacts.apis.io/parcellai-re/well-known/parcellai-re-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parcellai-re-well-known.yml
- group: other
  href: https://artifacts.apis.io/parcellai-re/hosts/parcellai-re-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parcellai-re-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parcellai.re/mentions-legales
- group: auth
  href: https://artifacts.apis.io/parcellai-re/security/parcellai-re-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/parcellai-re-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parcellai-re/security/parcellai-re-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parcellai-re-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parcellai.re/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec is published; only an MCP tool list is available.
  evidence:
  - status: 200
    url: https://parcellai.re/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: 'parcellai-re is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://parcellai.re/static/parcellaire-og.png
layout: provider
modified: '2026-11-20'
name: Parcellaire
nav: Providers
network: true
overview: Parcellaire is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cadastre, DPE, and Open Data.
random_paper: 1
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 13.3
      score: 18.1
      weight: 0.15
    base: 8.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parcellaire Domain Security
  slug: parcellai-re-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Parcellaire Vulnerability Disclosure
  slug: parcellai-re-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: parcellai-re
tags:
- Cadastre
- DPE
- Open Data
website: https://parcellai.re/
---

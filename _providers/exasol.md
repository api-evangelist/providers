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
    agent_skills: partial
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Exasol API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Exasol API
  slug: exasol-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/exasol/rules/exasol-rules.yml
  title: ''
  type: Spectral
  url: rules/exasol-rules.yml
- group: design
  href: https://artifacts.apis.io/exasol/vocabulary/exasol-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exasol-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/exasol/conformance/exasol-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exasol-conformance.yml
- group: agent
  href: https://artifacts.apis.io/exasol/llms/exasol-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exasol-llms.txt
- group: auth
  href: https://artifacts.apis.io/exasol/well-known/exasol-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exasol-security.txt
- group: agent
  href: https://artifacts.apis.io/exasol/well-known/exasol-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exasol-well-known.yml
- group: other
  href: https://artifacts.apis.io/exasol/hosts/exasol-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exasol-hosts.yml
- group: other
  href: https://artifacts.apis.io/exasol/vendors/exasol-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exasol-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exasol.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.exasol.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.exasol.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.exasol.com/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exasol
- group: company
  title: ''
  type: Blog
  url: https://www.exasol.com/blog/
- group: auth
  href: https://artifacts.apis.io/exasol/security/exasol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exasol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exasol.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.exasol.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.exasol.com/developers/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/exasol/exasol-personal
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/exasol/mcp-server
coverage:
  checked: '2026-11-16'
  detail: Exasol documentation pages serve HTML without a discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specification.
  evidence:
  - status: 200
    url: https://docs.exasol.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Exasol provides a high-performance, in‑memory analytics database designed for fast, scalable data warehousing, AI/ML workloads, and real‑time analytics. The platform accelerates queries, supports a lakehouse architecture, and offers enterprise‑grade security and deployment options for cloud and on‑premises environments.
image: https://www.exasol.com/app/uploads/2026/09/exasol-site-image-26-sm.jpg
layout: provider
modified: '2026-11-15'
name: Exasol
nav: Providers
network: true
overview: 'Exasol is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Database, Analytics, Artificial Intelligence, and Data Warehouse.


  The Exasol catalog on APIs.io includes 1 Spectral governance ruleset.


  Exasol''s developer surface includes support, engineering blog, documentation, and 17 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Exasol API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: exasol-rules
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    base: 25.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.23
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 31.9
    discoverability: 76.8
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exasol Domain Security
  slug: exasol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exasol
tags:
- Company
- Database
- Analytics
- Artificial Intelligence
- Data Warehouse
website: https://exasol.com/
---

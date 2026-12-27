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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PTPGE Agentic Access
  operation_count: 9
  slug: ptpge-org-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://api.ptpge.org/v1
  baseurl_source: declared
  description: The Context API from PTPGE — 1 operation(s) for context.
  name: PTPGE Context API
  slug: ptpge-org-context-api
- baseURL: https://api.ptpge.org/v1
  baseurl_source: declared
  description: The PTPGE API API from PTPGE — 1 operation(s) for ptpge api.
  name: PTPGE PTPGE API
  slug: ptpge-org-ptpge-api-api
- baseURL: https://api.ptpge.org/v1
  baseurl_source: declared
  description: The Schemas API from PTPGE — 2 operation(s) for schemas.
  name: PTPGE Schemas API
  slug: ptpge-org-schemas-api
- baseURL: https://api.ptpge.org/v1
  baseurl_source: declared
  description: The Scheme API from PTPGE — 1 operation(s) for scheme.
  name: PTPGE Scheme API
  slug: ptpge-org-scheme-api
- baseURL: https://api.ptpge.org/v1
  baseurl_source: declared
  description: The Search Index API from PTPGE — 1 operation(s) for search index.
  name: PTPGE Search Index API
  slug: ptpge-org-search-index-api
- baseURL: https://api.ptpge.org/v1
  baseurl_source: declared
  description: The Suppliers API from PTPGE — 1 operation(s) for suppliers.
  name: PTPGE Suppliers API
  slug: ptpge-org-suppliers-api
- baseURL: https://api.ptpge.org/v1
  baseurl_source: declared
  description: The Terms API from PTPGE — 1 operation(s) for terms.
  name: PTPGE Terms API
  slug: ptpge-org-terms-api
- baseURL: https://api.ptpge.org/v1
  baseurl_source: declared
  description: The Version API from PTPGE — 1 operation(s) for version.
  name: PTPGE Version API
  slug: ptpge-org-version-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/ptpge-org/agentic-access/ptpge-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ptpge-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ptpge-org/rules/ptpge-org-rules.yml
  title: ''
  type: Spectral
  url: rules/ptpge-org-rules.yml
- group: agent
  href: https://artifacts.apis.io/ptpge-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/ptpge-org/changelog/ptpge-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ptpge-org-changelog.yml
- group: design
  href: https://artifacts.apis.io/ptpge-org/errors/ptpge-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ptpge-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ptpge-org/conformance/ptpge-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ptpge-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ptpge-org/llms/ptpge-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ptpge-org-llms.txt
- group: other
  href: https://artifacts.apis.io/ptpge-org/hosts/ptpge-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ptpge-org-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://ptpge.org/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ptpge.org/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://ptpge.org/press/
- group: docs
  title: ''
  type: Documentation
  url: https://ptpge.org/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ptpge.org/developers/
- group: auth
  href: https://artifacts.apis.io/ptpge-org/security/ptpge-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ptpge-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ptpge.org/
created: '2026-11-22'
description: PTPGE (Periodic Table of Print & Graphic Elements) is an open, non‑profit specification that provides permanent URIs and multilingual definitions for every element of a printed product. It enables buyers, printers, suppliers, software and AI agents to communicate using a shared identity, supporting 750 terms across 12 languages under a CC‑BY‑4.0 license. The platform offers a REST API and an open MCP server for querying the specification, with documentation, changelog, and privacy policy publicly available.
image: https://ptpge.org/assets/og.png
layout: provider
modified: '2026-11-22'
name: PTPGE
nav: Providers
network: true
overview: 'PTPGE publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Context API, PTPGE API, Schemas API, and 5 more. Tagged areas include Print, Specification, Open Data, Non-Profit, and Multilingual.


  The PTPGE catalog on APIs.io includes 1 Spectral governance ruleset.


  PTPGE''s developer surface includes changelog, sandbox, documentation, and 12 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: PTPGE API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: ptpge-org-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 13.3
      score: 9.4
      weight: 0.15
    base: 33.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 48.5
    developer_ergonomics: 31.9
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: PTPGE Domain Security
  slug: ptpge-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ptpge-org
tags:
- Print
- Specification
- Open Data
- Non-Profit
- Multilingual
website: https://ptpge.org/
---

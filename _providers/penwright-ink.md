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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Penwright Agentic Access
  operation_count: 7
  slug: penwright-ink-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://penwright.ink
  baseurl_source: declared
  description: Public read-only library, guide, and magazine metadata.
  name: Penwright Penwright Public API
  slug: penwright-ink-penwright-public-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/penwright-ink/agentic-access/penwright-ink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/penwright-ink-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/penwright-ink/rules/penwright-ink-rules.yml
  title: ''
  type: Spectral
  url: rules/penwright-ink-rules.yml
- group: design
  href: https://artifacts.apis.io/penwright-ink/vocabulary/penwright-ink-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/penwright-ink-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/penwright-ink/errors/penwright-ink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/penwright-ink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/penwright-ink/conformance/penwright-ink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/penwright-ink-conformance.yml
- group: agent
  href: https://artifacts.apis.io/penwright-ink/llms/penwright-ink-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/penwright-ink-llms.txt
- group: build
  href: https://artifacts.apis.io/penwright-ink/mcp/penwright-ink-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/penwright-ink-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/penwright-ink/mcp/penwright-ink-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/penwright-ink-mcp.yml
- group: agent
  href: https://artifacts.apis.io/penwright-ink/well-known/penwright-ink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/penwright-ink-well-known.yml
- group: other
  href: https://artifacts.apis.io/penwright-ink/hosts/penwright-ink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/penwright-ink-hosts.yml
- group: other
  href: https://artifacts.apis.io/penwright-ink/vendors/penwright-ink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/penwright-ink-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://penwright.ink/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://penwright.ink/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://penwright.ink/guides
- group: docs
  title: ''
  type: APIReference
  url: https://penwright.ink/llms.txt
- group: auth
  href: https://artifacts.apis.io/penwright-ink/security/penwright-ink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/penwright-ink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://penwright.ink/
created: '2026-11-20'
description: Penwright is a writing library for authors, offering craft guides, publishing advice, and source‑grounded book profiles. It provides free guides on memoir, nonfiction, fiction, and publishing, plus a magazine, library, and community resources for serious writers seeking to improve their craft and navigate the path to publication.
layout: provider
mcp_servers:
- description: Remote MCP server at penwright.ink.
  name: Penwright MCP Server
  slug: penwright-ink-mcp-yml
modified: '2026-11-20'
name: Penwright
nav: Providers
network: true
overview: 'Penwright publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Penwright Public API. Tagged areas include Writing, Guides, Publishing, Authors, and Community.


  The Penwright catalog on APIs.io includes 1 Spectral governance ruleset.


  Penwright''s developer surface includes support, documentation, API reference, and 14 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Penwright API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: penwright-ink-rules
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 27.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.88
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.7
    contract_governance: 22.0
    contract_quality: 53.3
    developer_ergonomics: 14.0
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Penwright Domain Security
  slug: penwright-ink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: penwright-ink
tags:
- Writing
- Guides
- Publishing
- Authors
- Community
- Company
website: https://penwright.ink/
---

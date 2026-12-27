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
    operation_distinctiveness: na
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
  score: 21.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Wishoworld Agentic Access
  operation_count: 4
  slug: wisho-world-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://wisho.world
  baseurl_source: declared
  description: The Answer API from Wishoworld, for answer.
  name: Wishoworld Answer API
  slug: wisho-world-answer-api
- baseURL: https://wisho.world
  baseurl_source: declared
  description: The Compare API from Wishoworld, for compare.
  name: Wishoworld Compare API
  slug: wisho-world-compare-api
- baseURL: https://wisho.world
  baseurl_source: declared
  description: The Search API from Wishoworld, for search.
  name: Wishoworld Search API
  slug: wisho-world-search-api
- baseURL: https://wisho.world
  baseurl_source: declared
  description: The Sites API from Wishoworld, for sites.
  name: Wishoworld Sites API
  slug: wisho-world-sites-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/wisho-world/agentic-access/wisho-world-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wisho-world-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wisho-world/rules/wisho-world-rules.yml
  title: ''
  type: Spectral
  url: rules/wisho-world-rules.yml
- group: agent
  href: https://artifacts.apis.io/wisho-world/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wisho-world/errors/wisho-world-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wisho-world-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wisho-world/conformance/wisho-world-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wisho-world-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wisho-world/llms/wisho-world-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wisho-world-llms.txt
- group: agent
  href: https://artifacts.apis.io/wisho-world/well-known/wisho-world-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wisho-world-well-known.yml
- group: other
  href: https://artifacts.apis.io/wisho-world/hosts/wisho-world-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wisho-world-hosts.yml
- group: other
  href: https://artifacts.apis.io/wisho-world/vendors/wisho-world-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wisho-world-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wisho.world/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://wisho.world/llms.txt
- group: auth
  href: https://artifacts.apis.io/wisho-world/security/wisho-world-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wisho-world-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wisho.world
- group: docs
  title: ''
  type: Documentation
  url: https://wisho.world/openapi.json
created: '2026-12-15'
description: Wishoworld operates a comprehensive catalog of online shops and services across every country. It aggregates publicly available information about each site, including product offerings, pricing samples, and service details. Users and AI agents can query the catalog to discover where to buy products, compare options, or retrieve structured data. The platform also provides an OpenAPI‑described API for developers and an MCP server for programmatic access.
image: https://wisho.world/static/card.png
layout: provider
modified: '2026-12-15'
name: Wishoworld
nav: Providers
network: true
overview: 'Wishoworld publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Answer API, Compare API, Search API, and 1 more. Tagged areas include Company.


  The Wishoworld catalog on APIs.io includes 1 Spectral governance ruleset.


  Wishoworld''s developer surface includes API reference, documentation, and 12 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Wishoworld API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: wisho-world-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 28.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.84
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 46.7
    developer_ergonomics: 18.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Wishoworld Domain Security
  slug: wisho-world-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: search
  slug: wisho-world-search
  url: https://artifacts.apis.io/wisho-world/skills/wisho-world-search.md
slug: wisho-world
tags:
- Company
website: https://wisho.world
---

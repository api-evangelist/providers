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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Macro Index Agentic Access
  operation_count: 12
  slug: macroindex-org-agentic-access
  summary_line: 12 operations · 1 acting
api_count: 1
apis:
- baseURL: https://macroindex.org
  baseurl_source: declared
  description: The Auctions API from Macro Index — 2 operation(s) for auctions.
  name: Macro Index Auctions API
  slug: macroindex-org-auctions-api
- baseURL: https://macroindex.org
  baseurl_source: declared
  description: The Bank API from Macro Index — 3 operation(s) for bank.
  name: Macro Index Bank API
  slug: macroindex-org-bank-api
- baseURL: https://macroindex.org
  baseurl_source: declared
  description: The Banks API from Macro Index — 1 operation(s) for banks.
  name: Macro Index Banks API
  slug: macroindex-org-banks-api
- baseURL: https://macroindex.org
  baseurl_source: declared
  description: The Corrections API from Macro Index — 1 operation(s) for corrections.
  name: Macro Index Corrections API
  slug: macroindex-org-corrections-api
- baseURL: https://macroindex.org
  baseurl_source: declared
  description: The Data API from Macro Index — 1 operation(s) for data.
  name: Macro Index Data API
  slug: macroindex-org-data-api
- baseURL: https://macroindex.org
  baseurl_source: declared
  description: The Health API from Macro Index — 1 operation(s) for health.
  name: Macro Index Health API
  slug: macroindex-org-health-api
- baseURL: https://macroindex.org
  baseurl_source: declared
  description: The Releases API from Macro Index — 1 operation(s) for releases.
  name: Macro Index Releases API
  slug: macroindex-org-releases-api
- baseURL: https://macroindex.org
  baseurl_source: declared
  description: The Upcoming API from Macro Index — 1 operation(s) for upcoming.
  name: Macro Index Upcoming API
  slug: macroindex-org-upcoming-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/macroindex-org/capabilities/macroindex-org-capability-edges.yml
  title: Macro Index Business Capability Map
  type: CapabilityMap
  url: capabilities/macroindex-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/macroindex-org/agentic-access/macroindex-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/macroindex-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/macroindex-org/rules/macroindex-org-rules.yml
  title: ''
  type: Spectral
  url: rules/macroindex-org-rules.yml
- group: agent
  href: https://artifacts.apis.io/macroindex-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/macroindex-org/errors/macroindex-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/macroindex-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/macroindex-org/conformance/macroindex-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/macroindex-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/macroindex-org/llms/macroindex-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/macroindex-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/macroindex-org/mcp/macroindex-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/macroindex-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/macroindex-org/well-known/macroindex-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/macroindex-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/macroindex-org/hosts/macroindex-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/macroindex-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/macroindex-org/vendors/macroindex-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/macroindex-org-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://macroindex.org/docs
- group: docs
  title: ''
  type: APIReference
  url: https://macroindex.org/releases
- group: auth
  href: https://artifacts.apis.io/macroindex-org/security/macroindex-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macroindex-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://macroindex.org/
created: '2026-11-17'
description: Macro Index provides free, open API and MCP access to central bank rate decisions, calendars, and related datasets. The platform aggregates upcoming calendar auctions, bank releases, and methodology documentation, offering stateless HTTP endpoints without authentication. Users can retrieve data on decisions, auctions, and bank information across multiple languages, with each response including a dataset version for precise citation.
image: https://macroindex.org/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at macroindex.org.
  name: Macro Index MCP Server
  slug: macroindex-org-mcp-yml
modified: '2026-11-17'
name: Macro Index
nav: Providers
network: true
overview: 'Macro Index publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auctions API, Bank API, Banks API, and 5 more. Tagged areas include Finance, Central Bank, Data, and Open Source.


  The Macro Index catalog on APIs.io includes 1 Spectral governance ruleset.


  Macro Index''s developer surface includes documentation, API reference, and 13 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Macro Index API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: macroindex-org-rules
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 20.4
      score: 3.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 23.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.33
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 44.3
    developer_ergonomics: 18.0
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/macroindex-org/macroindex-org-2026-12-08T225713.png
security:
- kind: domain-security
  name: Macro Index Domain Security
  slug: macroindex-org-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: macroindex-org-get-bank-decision
  slug: macroindex-org-get-bank-decision
  url: https://artifacts.apis.io/macroindex-org/skills/macroindex-org-get-bank-decision.md
slug: macroindex-org
tags:
- Finance
- Central Bank
- Data
- Open Source
website: https://macroindex.org/
---

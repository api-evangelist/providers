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
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Savvly Agentic Access
  operation_count: 12
  slug: savvly-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://api.savvly.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Comparisons API from Savvly — 2 operation(s) for comparisons.
  name: Savvly Comparisons API
  slug: savvly-comparisons-api
- baseURL: https://api.savvly.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Product API from Savvly — 6 operation(s) for product.
  name: Savvly Product API
  slug: savvly-product-api
- baseURL: https://api.savvly.com
  baseurl_source: spec
  description: The Projections API from Savvly — 4 operation(s) for projections.
  name: Savvly Projections API
  slug: savvly-projections-api
artifact_total: 12
collections:
- collection_type: open
  name: Savvly Public Comparisons API
  slug: open-savvly-comparisons-api
- collection_type: open
  name: Savvly Public Comparisons Product API
  slug: open-savvly-product-api
- collection_type: open
  name: Savvly Public Comparisons Projections API
  slug: open-savvly-projections-api
common:
- group: auth
  href: https://artifacts.apis.io/savvly/security/savvly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savvly-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/savvly/skills/savvly-compare-and-explain.md
  title: ''
  type: AgentSkill
  url: skills/savvly-compare-and-explain.md
- group: agent
  href: https://artifacts.apis.io/savvly/mcp/savvly-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/savvly-mcp.yml
- group: other
  href: https://artifacts.apis.io/savvly/overlays/savvly-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/savvly-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/savvly/a2a/savvly-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/savvly-a2a.yml
- group: company
  title: ''
  type: Website
  url: https://savvly.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://savvly.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Savvly is a company surfaced as a portfolio company of techstars and added to the API Evangelist network as a stub for enrichment. This profile is a lead awaiting the enrichment pipeline.
layout: provider
mcp_servers:
- description: First-party Savvly MCP server exposing the Savvly Public API (product data, projections, comparisons, eligibility, FAQ) to AI agents. No authentication; rate-limited. Also distributed as npm @savvly/m
  name: Savvly MCP Server
  slug: savvly
modified: '2026-07-17'
name: Savvly
nav: Providers
network: true
overview: 'Savvly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Comparisons API, Product API, and Projections API. Tagged areas include Company and A2A.


  The Savvly catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Savvly API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: savvly-rules
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 20.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.57
  coverage:
    artifact_dirs: 22
    catalog_earned: 19.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 1.7
    discoverability: 38.3
    operational_transparency: 0.0
  previous_composite: 18.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/savvly/savvly-2026-09-02T154449.png
security:
- kind: domain-security
  name: Savvly Domain Security
  slug: savvly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Compare Savvly and explain the product
  slug: savvly-compare-and-explain
  url: https://artifacts.apis.io/savvly/skills/savvly-compare-and-explain.md
- name: Project a retirement scenario with Savvly
  slug: savvly-project-retirement
  url: https://artifacts.apis.io/savvly/skills/savvly-project-retirement.md
slug: savvly
tags:
- Company
- A2A
website: https://savvly.com/
---

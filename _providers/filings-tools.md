---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: filings.tools Agentic Access
  operation_count: 7
  slug: filings-tools-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://filings.tools
  baseurl_source: declared
  description: Read your own allowance. Uses none of it.
  name: filings.tools Account API
  slug: filings-tools-account-api
- baseURL: https://filings.tools
  baseurl_source: declared
  description: Lookup, sections, facts, comparison and the batch call. Counted in calls.
  name: filings.tools Filings API
  slug: filings-tools-filings-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/filings-tools/capabilities/filings-tools-capability-edges.yml
  title: filings.tools Business Capability Map
  type: CapabilityMap
  url: capabilities/filings-tools-capability-edges.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://filings.tools/mcp
- group: agent
  href: https://artifacts.apis.io/filings-tools/agentic-access/filings-tools-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/filings-tools-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/filings-tools/rate-limits/filings-tools-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/filings-tools-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/filings-tools/plans/filings-tools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filings-tools-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filings-tools/rules/filings-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/filings-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/filings-tools/json-ld/filings-tools-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/filings-tools-context.jsonld
- group: design
  href: https://artifacts.apis.io/filings-tools/vocabulary/filings-tools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/filings-tools-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/filings-tools/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/filings-tools/data-model/filings-tools-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filings-tools-data-model.yml
- group: design
  href: https://artifacts.apis.io/filings-tools/conventions/filings-tools-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filings-tools-conventions.yml
- group: auth
  href: https://artifacts.apis.io/filings-tools/authentication/filings-tools-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filings-tools-authentication.yml
- group: design
  href: https://artifacts.apis.io/filings-tools/lifecycle/filings-tools-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/filings-tools-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/filings-tools/errors/filings-tools-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/filings-tools-problem-types.yml
- group: design
  href: https://artifacts.apis.io/filings-tools/conformance/filings-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filings-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/filings-tools/llms/filings-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filings-tools-llms.txt
- group: build
  href: https://artifacts.apis.io/filings-tools/mcp/filings-tools-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/filings-tools-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/filings-tools/hosts/filings-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filings-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/filings-tools/vendors/filings-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filings-tools-vendors.yml
- group: auth
  href: https://artifacts.apis.io/filings-tools/security/filings-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filings-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filings.tools/
- group: docs
  title: ''
  type: Documentation
  url: https://filings.tools/guides
- group: docs
  title: ''
  type: APIReference
  url: https://filings.tools/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://filings.tools/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filings.tools/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filings.tools/terms
- group: company
  title: ''
  type: Newsroom
  url: https://filings.tools/media
created: '2026-11-07'
description: filings.tools is a free SEC filings reader by Dark Vector Cognition that renders the latest 10-K, 10-Q and 8-K for any company on the SEC's ticker list (around 8,000 issuers) as a clean, section-navigable document, and compares each new 10-K with the prior year sentence by sentence — counting rewritten, added, removed and unchanged sentences across items such as Risk Factors. The site is free to read with no signup, and a documented HTTP API exposes the same filings catalog, section text and year-over-year diffs for programmatic use alongside an MCP endpoint for assistants.
image: https://filings.tools/opengraph-image?5d544cec17c187c0
json_schemas:
- name: BatchResult
  property_count: 6
  slug: filings-tools-batch-result
- name: Comparison
  property_count: 12
  slug: filings-tools-comparison
- name: FactsResult
  property_count: 3
  slug: filings-tools-facts-result
- name: NotComparable
  property_count: 8
  slug: filings-tools-not-comparable
- name: ParsedFiling
  property_count: 8
  slug: filings-tools-parsed-filing
- name: Standing
  property_count: 18
  slug: filings-tools-standing
jsonld:
- class_count: 20
  name: Filings Tools Context
  property_count: 80
  slug: filings-tools-context
layout: provider
mcp_servers:
- description: ''
  name: filings.tools MCP Server
  slug: mcp
modified: '2026-11-07'
name: filings.tools
nav: Providers
network: true
overview: 'filings.tools publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Account API and Filings API. Tagged areas include SEC Filings, 10-K, 10-Q, 8-K, and Risk Factors.


  The filings.tools catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  filings.tools'' developer surface includes authentication, documentation, API reference, pricing, and 23 more developer resources.'
plans:
- name: filings.tools Plans Pricing
  plan_count: 4
  slug: filings-tools-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: filings.tools Rate Limits
  slug: filings-tools-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: filings.tools API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 4
    warn: 2
  slug: filings-tools-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 20.6
      score: 26.1
      weight: 0.15
    base: 52.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.12
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 81.9
    developer_ergonomics: 29.7
    discoverability: 76.7
    operational_transparency: 28.6
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 26.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: filings.tools Authentication
  slug: filings-tools-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: filings.tools Domain Security
  slug: filings-tools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: compare-filing-year-over-year
  slug: filings-tools-compare-filing-year-over-year
  url: https://artifacts.apis.io/filings-tools/skills/filings-tools-compare-filing-year-over-year.md
- name: compare-section-across-companies
  slug: filings-tools-compare-section-across-companies
  url: https://artifacts.apis.io/filings-tools/skills/filings-tools-compare-section-across-companies.md
- name: list-company-filings
  slug: filings-tools-list-company-filings
  url: https://artifacts.apis.io/filings-tools/skills/filings-tools-list-company-filings.md
- name: read-filing-facts
  slug: filings-tools-read-filing-facts
  url: https://artifacts.apis.io/filings-tools/skills/filings-tools-read-filing-facts.md
- name: read-filing-section
  slug: filings-tools-read-filing-section
  url: https://artifacts.apis.io/filings-tools/skills/filings-tools-read-filing-section.md
slug: filings-tools
tags:
- SEC Filings
- 10-K
- 10-Q
- 8-K
- Risk Factors
- Financial Documents
- Diff
- MCP
- Developer API
website: https://filings.tools/
---

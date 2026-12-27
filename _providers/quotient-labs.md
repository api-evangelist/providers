---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Quotient Labs Agentic Access
  operation_count: 3
  slug: quotient-labs-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.quotientlabs.com
  baseurl_source: declared
  description: The Health API from Quotient Labs, for health.
  name: Quotient Labs Health API
  slug: quotient-labs-health-api
- baseURL: https://api.quotientlabs.com
  baseurl_source: declared
  description: The Me API from Quotient Labs, for me.
  name: Quotient Labs Me API
  slug: quotient-labs-me-api
- baseURL: https://api.quotientlabs.com
  baseurl_source: declared
  description: The Stage2 API from Quotient Labs, for stage2.
  name: Quotient Labs Stage2 API
  slug: quotient-labs-stage2-api
artifact_total: 9
common:
- group: build
  href: https://artifacts.apis.io/quotient-labs/integrations/quotient-labs-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/quotient-labs-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/quotient-labs/agentic-access/quotient-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quotient-labs-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/quotient-labs/plans/quotient-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quotient-labs-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quotient-labs/rules/quotient-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/quotient-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/quotient-labs/json-ld/quotient-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quotient-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/quotient-labs/vocabulary/quotient-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quotient-labs-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/quotient-labs/data-model/quotient-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quotient-labs-data-model.yml
- group: build
  href: https://artifacts.apis.io/quotient-labs/cli/quotient-labs-cli.yml
  title: ''
  type: CLI
  url: cli/quotient-labs-cli.yml
- group: design
  href: https://artifacts.apis.io/quotient-labs/conventions/quotient-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quotient-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/quotient-labs/errors/quotient-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quotient-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quotient-labs/conformance/quotient-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quotient-labs-conformance.yml
- group: other
  href: https://artifacts.apis.io/quotient-labs/hosts/quotient-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quotient-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/quotient-labs/vendors/quotient-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quotient-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/quotient-labs/packages/quotient-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/quotient-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/quotient-labs/packages/quotient-labs-packages.yml
  title: ''
  type: Packages
  url: packages/quotient-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/quotient-labs/security/quotient-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quotient-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quotientlabs.com
- group: company
  title: ''
  type: Blog
  url: https://www.quotientlabs.com/blog
- group: start
  title: ''
  type: Login
  url: https://console.quotientlabs.com/
created: '2026-12-23'
description: Quotient Labs is a San Francisco company backed by Y Combinator that builds Fermat's Last Token, a tool that runs alongside Claude Code as a local wrapper and lightweight proxy to cut token spend by pruning and compressing context, compressing tool outputs and supplying optimized agent tools, with an enterprise edition (Mersenne) that performs all optimization locally. Its Fermat backend API handles identity and context compression for the CLI.
jsonld:
- class_count: 2
  name: Quotient Labs Context
  property_count: 4
  slug: quotient-labs-context
layout: provider
modified: '2026-12-23'
name: Quotient Labs
nav: Providers
network: true
overview: 'Quotient Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Health API, Me API, and Stage2 API. Tagged areas include Company, Artificial Intelligence, Developer Tools, Claude Code, and Token Optimization.


  The Quotient Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Quotient Labs'' developer surface includes CLI, engineering blog, and 17 more developer resources.'
plans:
- name: Quotient Labs Plans Pricing
  plan_count: 2
  slug: quotient-labs-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Quotient Labs Rate Limits
  slug: quotient-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Quotient Labs API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: quotient-labs-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.1
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.8
    catalog_earned_first_party: 8.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 46.8
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Quotient Labs Domain Security
  slug: quotient-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quotient-labs
tags:
- Company
- Artificial Intelligence
- Developer Tools
- Claude Code
- Token Optimization
- Context Compression
- LLM Cost Optimization
website: https://quotientlabs.com
---

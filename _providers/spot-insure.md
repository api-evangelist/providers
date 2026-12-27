---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Spot Agentic Access
  operation_count: 2
  slug: spot-insure-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://spot.insure
  baseurl_source: declared
  description: The Public information API from Spot — 2 operation(s) for public information.
  name: Spot Public information API
  slug: spot-insure-public-information-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/spot-insure/agentic-access/spot-insure-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spot-insure-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/spot-insure/plans/spot-insure-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spot-insure-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spot-insure/rules/spot-insure-rules.yml
  title: ''
  type: Spectral
  url: rules/spot-insure-rules.yml
- group: design
  href: https://artifacts.apis.io/spot-insure/json-ld/spot-insure-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spot-insure-context.jsonld
- group: design
  href: https://artifacts.apis.io/spot-insure/vocabulary/spot-insure-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spot-insure-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spot-insure/data-model/spot-insure-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spot-insure-data-model.yml
- group: design
  href: https://artifacts.apis.io/spot-insure/errors/spot-insure-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spot-insure-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spot-insure/conformance/spot-insure-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spot-insure-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spot-insure/llms/spot-insure-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spot-insure-llms.txt
- group: agent
  href: https://artifacts.apis.io/spot-insure/mcp/spot-insure-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spot-insure-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spot-insure/well-known/spot-insure-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spot-insure-well-known.yml
- group: other
  href: https://artifacts.apis.io/spot-insure/hosts/spot-insure-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spot-insure-hosts.yml
- group: other
  href: https://artifacts.apis.io/spot-insure/vendors/spot-insure-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spot-insure-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://spot.insure/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://spot.insure/insurance-providers/aig/media
- group: start
  title: ''
  type: GettingStarted
  url: https://spot.insure/certificate-of-insurance/vendor-onboarding
- group: docs
  title: ''
  type: APIReference
  url: https://spot.insure/developers
- group: auth
  href: https://artifacts.apis.io/spot-insure/security/spot-insure-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spot-insure-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spot.insure/
created: '2026-11-25'
description: Spot is a commercial‑insurance service that combines AI software with a human insurance team to help startups and growing companies (25‑200 employees) buy the right coverage, meet insurance requirements, and manage renewals. It is free for the business, takes no commissions on premiums, and offers savings of 20‑40% on average. Spot is the first product from Tools for Enlightenment, an applied AI company.
image: https://spot.insure/opengraph-image?8703dc94cfa0e9e2
json_schemas:
- name: PublicProfile
  property_count: 13
  slug: spot-insure-public-profile
jsonld:
- class_count: 3
  name: Spot Insure Context
  property_count: 21
  slug: spot-insure-context
layout: provider
mcp_servers:
- description: Remote MCP server at spot.insure.
  name: Spot MCP Server
  slug: spot-insure-mcp-yml
modified: '2026-11-25'
name: Spot
nav: Providers
network: true
overview: 'Spot publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public information API. Tagged areas include Insurance, Artificial Intelligence, Startups, Commercial, and Software-as-a-Service.


  The Spot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spot''s developer surface includes pricing, getting-started guide, API reference, and 16 more developer resources.'
plans:
- name: Spot Plans Pricing
  plan_count: 1
  slug: spot-insure-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Spot API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: spot-insure-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 16.6
      score: 11.4
      weight: 0.15
    base: 35.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.18
  coverage:
    artifact_dirs: 19
    catalog_earned: 64.2
    catalog_earned_first_party: 8.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 63.3
    developer_ergonomics: 18.6
    discoverability: 86.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.2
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
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Spot Domain Security
  slug: spot-insure-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spot-insure
tags:
- Insurance
- Artificial Intelligence
- Startups
- Commercial
- Software-as-a-Service
website: https://spot.insure/
---

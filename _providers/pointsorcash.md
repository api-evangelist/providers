---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Points or Cash Agentic Access
  operation_count: 3
  slug: pointsorcash-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://pointsorcash.app/open-data
  baseurl_source: declared
  description: 'Free static JSON datasets: credit card points transfer partners and ratios with active transfer bonuses, typical one-way saver award prices by program, market and cabin, and bank points currencies ran'
  name: Points or Cash Open Data
  slug: points-or-cash-open-data
- description: Read-only remote MCP server over streamable HTTP with no sign-in, exposing transfer options, award prices, a points-or-cash verdict, cash-back cards, card earn rates, best card for spending, lounge ac
  name: Points or Cash MCP Server
  slug: points-or-cash-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/pointsorcash/conventions/pointsorcash-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pointsorcash-conventions.yml
- group: agent
  href: https://artifacts.apis.io/pointsorcash/agentic-access/pointsorcash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pointsorcash-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pointsorcash/rules/pointsorcash-rules.yml
  title: ''
  type: Spectral
  url: rules/pointsorcash-rules.yml
- group: design
  href: https://artifacts.apis.io/pointsorcash/json-ld/pointsorcash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pointsorcash-context.jsonld
- group: design
  href: https://artifacts.apis.io/pointsorcash/vocabulary/pointsorcash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pointsorcash-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pointsorcash/data-model/pointsorcash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pointsorcash-data-model.yml
- group: design
  href: https://artifacts.apis.io/pointsorcash/conformance/pointsorcash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pointsorcash-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pointsorcash/well-known/pointsorcash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pointsorcash-well-known.yml
- group: docs
  title: ''
  type: APIReference
  url: https://pointsorcash.app/open-data/openapi.json
- group: commercial
  href: https://artifacts.apis.io/pointsorcash/plans/pointsorcash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pointsorcash-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pointsorcash/llms/pointsorcash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pointsorcash-llms.txt
- group: other
  href: https://artifacts.apis.io/pointsorcash/hosts/pointsorcash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pointsorcash-hosts.yml
- group: other
  href: https://artifacts.apis.io/pointsorcash/vendors/pointsorcash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pointsorcash-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pointsorcash.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pointsorcash.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pointsorcash.app/plans
- group: company
  title: ''
  type: Newsroom
  url: https://pointsorcash.app/news
- group: auth
  href: https://artifacts.apis.io/pointsorcash/security/pointsorcash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pointsorcash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pointsorcash.app
- group: docs
  title: ''
  type: Documentation
  url: https://pointsorcash.app/claude
- group: start
  title: ''
  type: SignUp
  url: https://pointsorcash.app/account
- group: docs
  title: ''
  type: Documentation
  url: https://pointsorcash.app/mcp-server
- group: docs
  title: ''
  type: Documentation
  url: https://pointsorcash.app/open-data
created: '2026-12-05'
description: Points or Cash helps travelers decide whether to use credit card points or pay cash for a trip, comparing award prices, cash fares and transfer partners and valuing each option in cents per point. It publishes free open data (transfer partners and ratios, typical saver award prices and a points value ranking) as static JSON files described by an OpenAPI document, with no key, open CORS and a CC BY 4.0 licence, and a read-only remote MCP server that Claude, ChatGPT and other MCP clients can connect to without signing in.
image: https://images.unsplash.com/photo-1729350038150-495c628bd695?w=1200&h=630&q=80&auto=format&fit=crop
json_schemas:
- name: AwardChart
  property_count: 13
  slug: pointsorcash-award-chart
- name: PointsValueRanking
  property_count: 14
  slug: pointsorcash-points-value-ranking
- name: TransferPartners
  property_count: 15
  slug: pointsorcash-transfer-partners
jsonld:
- class_count: 6
  name: Pointsorcash Context
  property_count: 35
  slug: pointsorcash-context
layout: provider
mcp_servers:
- description: Remote MCP server at pointsorcash.app over streamable HTTP; 8 tools listed.
  name: Points or Cash MCP server
  slug: points-or-cash-mcp-server
modified: '2026-12-16'
name: Points or Cash
nav: Providers
network: true
overview: 'Points or Cash publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Open Data, and 1 more. Tagged areas include Cash, Company, MCP, Open Data, and Points.


  The Points or Cash catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Points or Cash''s developer surface includes API reference, pricing, documentation, signup flow, and 19 more developer resources.'
plans:
- name: Points or Cash Plans Pricing
  plan_count: 2
  slug: pointsorcash-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Points or Cash API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: pointsorcash-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 13.3
      score: 15.4
      weight: 0.15
    base: 43.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.85
  coverage:
    artifact_dirs: 21
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 16.3
    discoverability: 86.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Points or Cash Domain Security
  slug: pointsorcash-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pointsorcash
tags:
- Cash
- Company
- MCP
- Open Data
- Points
- Rewards
- Travel
website: https://pointsorcash.app
---

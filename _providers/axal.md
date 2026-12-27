---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Axal Agentic Access
  operation_count: 10
  slug: axal-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- baseURL: https://pcba.axal.ai
  baseurl_source: declared
  description: Your company, emails, addresses and fab defaults.
  name: Axal Account API
  slug: axal-account-api
- baseURL: https://pcba.axal.ai
  baseurl_source: declared
  description: Upload a design and get its DFM and BOM checks.
  name: Axal Boards API
  slug: axal-boards-api
- baseURL: https://pcba.axal.ai
  baseurl_source: declared
  description: Order a quote. Binding; nothing is bought automatically.
  name: Axal Orders API
  slug: axal-orders-api
- baseURL: https://pcba.axal.ai
  baseurl_source: declared
  description: Price a board at a quantity and build option.
  name: Axal Quotes API
  slug: axal-quotes-api
- baseURL: https://pcba.axal.ai
  baseurl_source: declared
  description: Part substitutions Axal has approved for you.
  name: Axal Substitutions API
  slug: axal-substitutions-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/axal/agentic-access/axal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/axal-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/axal/rules/axal-rules.yml
  title: ''
  type: Spectral
  url: rules/axal-rules.yml
- group: design
  href: https://artifacts.apis.io/axal/json-ld/axal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/axal-context.jsonld
- group: design
  href: https://artifacts.apis.io/axal/vocabulary/axal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/axal-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/axal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/axal/data-model/axal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/axal-data-model.yml
- group: design
  href: https://artifacts.apis.io/axal/errors/axal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/axal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/axal/conformance/axal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/axal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/axal/llms/axal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/axal-llms.txt
- group: agent
  href: https://artifacts.apis.io/axal/well-known/axal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/axal-well-known.yml
- group: other
  href: https://artifacts.apis.io/axal/hosts/axal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/axal-hosts.yml
- group: other
  href: https://artifacts.apis.io/axal/vendors/axal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/axal-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://pcba.axal.ai/mcp-setup
- group: docs
  title: ''
  type: APIReference
  url: https://pcba.axal.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/axal/authentication/axal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/axal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/axal/security/axal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/axal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.axal.ai/
created: '2026-12-10'
description: Axal provides quick-turn printed circuit board (PCB) assembly services in San Francisco, offering rapid prototyping and low‑volume production. Customers can upload PCB designs, receive sourcing, assembly, inspection, and delivery, often within 48 hours for under ten boards. The company emphasizes fast turnaround, quality control, and integration with existing contract manufacturers for larger orders.
image: https://www.axal.ai/opengraph-image.jpg?opengraph-image.01ln1umxjpgfi.jpg
json_schemas:
- name: AccountOut
  property_count: 8
  slug: axal-account-out
- name: BoardChecks
  property_count: 6
  slug: axal-board-checks
- name: BoardOut
  property_count: 25
  slug: axal-board-out
- name: Body_update_board_api_boards_patch
  property_count: 4
  slug: axal-body-update-board-api-boards-patch
- name: OrderOut
  property_count: 18
  slug: axal-order-out
- name: QuoteOut
  property_count: 23
  slug: axal-quote-out
jsonld:
- class_count: 34
  name: Axal Context
  property_count: 97
  slug: axal-context
layout: provider
modified: '2026-12-10'
name: Axal
nav: Providers
network: true
overview: 'Axal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Boards API, Orders API, and 2 more. Tagged areas include Company, PCB, Assembly, Manufacturing, and Rapid-Prototype.


  The Axal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Axal''s developer surface includes getting-started guide, API reference, authentication, and 14 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Axal API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 3
  slug: axal-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.19
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 32.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Axal Authentication
  slug: axal-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Axal Domain Security
  slug: axal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: axal-account-setup-and-retrieve
  slug: axal-account-setup-and-retrieve
  url: https://artifacts.apis.io/axal/skills/axal-account-setup-and-retrieve.md
- name: axal-board-management
  slug: axal-board-management
  url: https://artifacts.apis.io/axal/skills/axal-board-management.md
- name: axal-quote-board-and-retrieve
  slug: axal-quote-board-and-retrieve
  url: https://artifacts.apis.io/axal/skills/axal-quote-board-and-retrieve.md
slug: axal
tags:
- Company
- PCB
- Assembly
- Manufacturing
- Rapid-Prototype
website: https://www.axal.ai/
---

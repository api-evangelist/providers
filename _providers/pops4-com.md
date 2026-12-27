---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    pagination_ratio: paginated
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
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: pops4-com Agentic Access
  operation_count: 15
  slug: pops4-com-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- description: Search 70,000 premium branded products for corporate gifting, executive rewards, events, and brand identity.
  name: POPS4 Luxury Branded Products API
  slug: pops4-luxury-branded-products-api
- baseURL: https://www.pops4.com/boards
  baseurl_source: declared
  conformant_ops: 1
  description: What was filed, by event
  name: pops4-com Boards API
  slug: pops4-com-boards-api
- baseURL: https://www.pops4.com/boards
  baseurl_source: declared
  description: Who they are, from their own filings
  name: pops4-com Companies API
  slug: pops4-com-companies-api
- baseURL: https://www.pops4.com/boards
  baseurl_source: declared
  conformant_ops: 0
  description: What we said before we knew
  name: pops4-com Ledger API
  slug: pops4-com-ledger-api
- baseURL: https://www.pops4.com/boards
  baseurl_source: declared
  conformant_ops: 2
  description: Freshness and counting
  name: pops4-com Status API
  slug: pops4-com-status-api
artifact_total: 19
common:
- group: design
  href: https://artifacts.apis.io/pops4-com/rules/pops4-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pops4-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pops4-com/json-ld/pops4-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pops4-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pops4-com/vocabulary/pops4-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pops4-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pops4-com/conformance/pops4-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pops4-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pops4-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pops4-com/data-model/pops4-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pops4-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/pops4-com/llms/pops4-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pops4-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pops4-com/mcp/pops4-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pops4-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pops4-com/well-known/pops4-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pops4-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pops4-com/hosts/pops4-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pops4-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pops4-com/vendors/pops4-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pops4-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pops4.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.pops4.com/guides/the-stash-playbook
- group: docs
  title: ''
  type: APIReference
  url: https://www.pops4.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/pops4-com/security/pops4-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pops4-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pops4.com/
- group: other
  href: https://artifacts.apis.io/pops4-com/privacy/pops4-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pops4-com-privacy-policy.yml
created: '2026-10-30'
description: POPS4 is a wholesale corporate gifts and branded merchandise provider offering a wide range of customizable products for businesses. Established in 1997, POPS4 serves clients across various industries, providing items such as apparel, accessories, and promotional goods. While primarily a retail operation, the company maintains an online platform for ordering and managing corporate branding projects. The site includes sections for product catalogs, pricing, and customer support, reflecting its focus on B2B commerce and brand promotion.
json_schemas:
- name: BoardIndex
  property_count: 7
  slug: pops4-com-board-index
- name: Board
  property_count: 16
  slug: pops4-com-board
- name: CompanyCard
  property_count: 21
  slug: pops4-com-company-card
- name: Status
  property_count: 14
  slug: pops4-com-status
jsonld:
- class_count: 6
  name: Pops4 Com Context
  property_count: 68
  slug: pops4-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.pops4.com.
  name: pops4-com MCP Server
  slug: pops4-com-mcp-yml
modified: '2026-10-30'
name: pops4-com
nav: Providers
network: true
overview: 'pops4-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Boards API, Companies API, Ledger API, and 2 more. Tagged areas include Company, Wholesale, Corporate Gifts, Branding, and B2B.


  The pops4-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  pops4-com''s developer surface includes documentation, API reference, and 15 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: pops4-com API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: pops4-com-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 34.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.25
  coverage:
    artifact_dirs: 30
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 39.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 26.1
    contract_governance: 22.0
    contract_quality: 61.5
    developer_ergonomics: 22.6
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/pops4-com/pops4-com-2026-11-03T141409.png
security:
- kind: authentication
  name: pops4-com Authentication
  slug: pops4-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: pops4-com Domain Security
  slug: pops4-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: get-categories
  slug: pops4-com-get-categories
  url: https://artifacts.apis.io/pops4-com/skills/pops4-com-get-categories.md
- name: get-product
  slug: pops4-com-get-product
  url: https://artifacts.apis.io/pops4-com/skills/pops4-com-get-product.md
- name: get-quote
  slug: pops4-com-get-quote
  url: https://artifacts.apis.io/pops4-com/skills/pops4-com-get-quote.md
- name: search-products
  slug: pops4-com-search-products
  url: https://artifacts.apis.io/pops4-com/skills/pops4-com-search-products.md
slug: pops4-com
tags:
- Company
- Wholesale
- Corporate Gifts
- Branding
- B2B
website: https://pops4.com/
---

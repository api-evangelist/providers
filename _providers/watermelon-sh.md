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
    agent_card: conformant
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Watermelon Agentic Access
  operation_count: 10
  slug: watermelon-sh-agentic-access
  summary_line: 10 operations
api_count: 2
apis:
- baseURL: https://ui.watermelon.sh
  baseurl_source: declared
  description: The Catalog API from Watermelon, for catalog.
  name: Watermelon Catalog API
  slug: watermelon-sh-catalog-api
- baseURL: https://ui.watermelon.sh
  baseurl_source: declared
  description: The Docs API from Watermelon, for docs.
  name: Watermelon Docs API
  slug: watermelon-sh-docs-api
- baseURL: https://studio.watermelon.sh
  baseurl_source: declared
  description: Case studies of products Watermelon Studio has built
  name: Watermelon Products API
  slug: watermelon-sh-products-api
- baseURL: https://studio.watermelon.sh
  baseurl_source: declared
  description: Facts about the studio itself
  name: Watermelon Studio API
  slug: watermelon-sh-studio-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/watermelon-sh/agentic-access/watermelon-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/watermelon-sh-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/watermelon-sh/rules/watermelon-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/watermelon-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/watermelon-sh/json-ld/watermelon-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/watermelon-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/watermelon-sh/vocabulary/watermelon-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/watermelon-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/watermelon-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/watermelon-sh/data-model/watermelon-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/watermelon-sh-data-model.yml
- group: design
  href: https://artifacts.apis.io/watermelon-sh/errors/watermelon-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/watermelon-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/watermelon-sh/conformance/watermelon-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/watermelon-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/watermelon-sh/llms/watermelon-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/watermelon-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/watermelon-sh/a2a/watermelon-sh-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/watermelon-sh-a2a.yml
- group: build
  href: https://artifacts.apis.io/watermelon-sh/mcp/watermelon-sh-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/watermelon-sh-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/watermelon-sh/mcp/watermelon-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/watermelon-sh-mcp.yml
- group: auth
  href: https://artifacts.apis.io/watermelon-sh/well-known/watermelon-sh-ui-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/watermelon-sh-ui-security.txt
- group: auth
  href: https://artifacts.apis.io/watermelon-sh/well-known/watermelon-sh-studio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/watermelon-sh-studio-security.txt
- group: agent
  href: https://artifacts.apis.io/watermelon-sh/well-known/watermelon-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/watermelon-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/watermelon-sh/hosts/watermelon-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/watermelon-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/watermelon-sh/vendors/watermelon-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/watermelon-sh-vendors.yml
- group: auth
  href: https://artifacts.apis.io/watermelon-sh/security/watermelon-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/watermelon-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://watermelon.sh/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://watermelon.sh/privacy
created: '2026-11-28'
description: Watermelon is a design ecosystem helping startups design, launch, and scale digital products faster. It provides a component library, AI‑powered workflows, and design partnership services, aiming to remove design bottlenecks for fast‑moving startups.
json_schemas:
- name: ApiDocsIndexResponse
  property_count: 9
  slug: watermelon-sh-api-docs-index-response
- name: CatalogEntriesResponse
  property_count: 6
  slug: watermelon-sh-catalog-entries-response
- name: CatalogEntryResponse
  property_count: 2
  slug: watermelon-sh-catalog-entry-response
- name: CatalogSummaryResponse
  property_count: 3
  slug: watermelon-sh-catalog-summary-response
- name: ProductDetail
  property_count: 18
  slug: watermelon-sh-product-detail
- name: ProductList
  property_count: 4
  slug: watermelon-sh-product-list
- name: Studio
  property_count: 6
  slug: watermelon-sh-studio
jsonld:
- class_count: 13
  name: Watermelon Sh Context
  property_count: 52
  slug: watermelon-sh-context
layout: provider
mcp_servers:
- description: Remote MCP server at studio.watermelon.sh.
  name: Watermelon MCP Server
  slug: watermelon-sh-mcp-yml
modified: '2026-11-28'
name: Watermelon
nav: Providers
network: true
overview: 'Watermelon publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Catalog API, Docs API, Products API, and 1 more. Tagged areas include Design, Startups, UI, Component Library, and Artificial Intelligence.


  The Watermelon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Watermelon API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 2
  slug: watermelon-sh-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 18.4
      score: 14.0
      weight: 0.15
    base: 32.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.21
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 39.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 1.7
    discoverability: 81.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Watermelon Domain Security
  slug: watermelon-sh-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: studio
  slug: watermelon-sh-studio
  url: https://artifacts.apis.io/watermelon-sh/skills/watermelon-sh-studio.md
slug: watermelon-sh
tags:
- Design
- Startups
- UI
- Component Library
- Artificial Intelligence
website: https://watermelon.sh/
---

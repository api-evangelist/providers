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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only API for book series, reading orders and authors.
  name: ListOfBooks Catalog API
  slug: listofbooks-catalog-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/listofbooks-net/plans/listofbooks-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/listofbooks-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/listofbooks-net/vocabulary/listofbooks-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/listofbooks-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/listofbooks-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/listofbooks-net/conformance/listofbooks-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/listofbooks-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/listofbooks-net/llms/listofbooks-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/listofbooks-net-llms.txt
- group: build
  href: https://artifacts.apis.io/listofbooks-net/mcp/listofbooks-net-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/listofbooks-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/listofbooks-net/mcp/listofbooks-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/listofbooks-net-mcp.yml
- group: other
  href: https://artifacts.apis.io/listofbooks-net/hosts/listofbooks-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/listofbooks-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/listofbooks-net/vendors/listofbooks-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/listofbooks-net-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.listofbooks.net/sign-in
- group: auth
  href: https://artifacts.apis.io/listofbooks-net/security/listofbooks-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listofbooks-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.listofbooks.net
- group: docs
  title: ''
  type: Documentation
  url: https://www.listofbooks.net/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.listofbooks.net/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.listofbooks.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.listofbooks.net/privacy
- group: operate
  title: ''
  type: Contact
  url: https://www.listofbooks.net/contact
created: '2026-11-16'
description: List Of Books provides a free public REST API and MCP server offering comprehensive book series data, author bibliographies, and reading order lookups. Users can search series, retrieve author information, and integrate catalog data into applications or AI assistants. The service includes an OpenAPI 3.1 specification, generous rate limits, and clear documentation for developers.
image: https://www.listofbooks.net/images/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.listofbooks.net requiring an API key.
  name: List Of Books MCP Server
  slug: listofbooks-net-mcp-yml
modified: '2026-11-16'
name: List Of Books
nav: Providers
network: true
overview: 'List Of Books is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Book, Catalog, Open Data, Literature, and Free.


  List Of Books'' developer surface includes documentation, API reference, and 15 more developer resources.'
plans:
- name: List Of Books Plans Pricing
  plan_count: 2
  slug: listofbooks-net-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 13.3
      score: 14.3
      weight: 0.15
    base: 21.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.11
  coverage:
    artifact_dirs: 14
    catalog_earned: 46.3
    catalog_earned_first_party: 8.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/listofbooks-net/listofbooks-net-2026-12-08T224923.png
security:
- kind: domain-security
  name: List Of Books Domain Security
  slug: listofbooks-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: listofbooks-net
tags:
- Book
- Catalog
- Open Data
- Literature
- Free
website: https://www.listofbooks.net
---

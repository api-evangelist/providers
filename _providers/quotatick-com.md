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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: QuotaTick provides a free tracker for AI coding tool quota resets, credit deals, and discounts.
  name: QuotaTick API
  slug: quotatick-api
- description: 'QuotaTick API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: QuotaTick API
  slug: quotatick-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/quotatick-com/plans/quotatick-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quotatick-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quotatick-com/rules/quotatick-com-rules.yml
  title: ''
  type: Spectral
  url: rules/quotatick-com-rules.yml
- group: design
  href: https://artifacts.apis.io/quotatick-com/json-ld/quotatick-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/quotatick-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/quotatick-com/vocabulary/quotatick-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quotatick-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/quotatick-com/data-model/quotatick-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/quotatick-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/quotatick-com/changelog/quotatick-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quotatick-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/quotatick-com/conformance/quotatick-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quotatick-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quotatick-com/llms/quotatick-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quotatick-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/quotatick-com/mcp/quotatick-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/quotatick-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/quotatick-com/hosts/quotatick-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quotatick-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/quotatick-com/vendors/quotatick-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quotatick-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quotatick.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quotatick.com/en/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://quotatick.com/en/news
- group: auth
  href: https://artifacts.apis.io/quotatick-com/security/quotatick-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quotatick-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quotatick.com/
coverage:
  checked: '2026-11-22'
  detail: Only an MCP endpoint is available, no OpenAPI/AsyncAPI/GraphQL spec was found despite probing documented paths.
  evidence:
  - status: 405
    url: https://quotatick.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: QuotaTick provides a free tracker for AI coding tool quota resets, credit deals, and discounts. It aggregates updates from various AI services, offering users alerts on reset times, free credits, and promotional offers. The platform is independent and not affiliated with any AI vendor, emphasizing transparency and user privacy.
image: https://quotatick.com/en/opengraph-image?a1b31bf0ad43d974
json_schemas:
- name: GetApiV1StatusSlugResponse
  property_count: 8
  slug: quotatick-com-get-api-v1-status-slug-response
jsonld:
- class_count: 1
  name: Quotatick Com Context
  property_count: 8
  slug: quotatick-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at quotatick.com.
  name: QuotaTick MCP Server
  slug: quotatick-com-mcp-yml
modified: '2026-11-22'
name: QuotaTick
nav: Providers
network: true
overview: 'QuotaTick is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Tracker, Credit, Deals, and Open Source.


  The QuotaTick catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QuotaTick''s developer surface includes changelog and 15 more developer resources.'
plans:
- name: QuotaTick Plans Pricing
  plan_count: 26
  slug: quotatick-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: QuotaTick API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: quotatick-com-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 26.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.81
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 18.4
    developer_ergonomics: 0.0
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QuotaTick Domain Security
  slug: quotatick-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: quotatick-com
tags:
- Artificial Intelligence
- Tracker
- Credit
- Deals
- Open Source
website: https://quotatick.com/
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Baking conversion API offering ingredient amount, temperature conversion, ingredient search, recipe scaling, and unit listing.
  name: BakingTab API
  slug: bakingtab-api
- description: 'BakingTab API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-02); not the provider''s own document.'
  name: BakingTab API
  slug: bakingtab-com-api
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/bakingtab-com/rate-limits/bakingtab-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bakingtab-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bakingtab-com/rules/bakingtab-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bakingtab-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bakingtab-com/json-ld/bakingtab-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bakingtab-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/bakingtab-com/vocabulary/bakingtab-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bakingtab-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bakingtab-com/data-model/bakingtab-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bakingtab-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/bakingtab-com/authentication/bakingtab-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bakingtab-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/bakingtab-com/conformance/bakingtab-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bakingtab-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/bakingtab-com/hosts/bakingtab-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bakingtab-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bakingtab-com/vendors/bakingtab-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bakingtab-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bakingtab-com/security/bakingtab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bakingtab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bakingtab.com/
- group: agent
  href: https://artifacts.apis.io/bakingtab-com/mcp/bakingtab-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bakingtab-com-mcp.yml
created: '2026-11-02'
description: BakingTab provides a beautiful, precise baking conversion tool that lets home bakers instantly convert cups to grams, ounces to milliliters, and scale recipes. The service offers a searchable ingredient database, multiple conversion categories like flour, sugar, butter, eggs, and liquids, and integrates with partner tools for image compression and headline generation. It aims to simplify baking calculations and improve recipe accuracy.
image: https://bakingtab.com/favicon.svg
json_schemas:
- name: PostApiV1ScaleRequest
  property_count: 3
  slug: bakingtab-com-post-api-v1-scale-request
jsonld:
- class_count: 1
  name: Bakingtab Com Context
  property_count: 3
  slug: bakingtab-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.bakingtab.com.
  name: BakingTab MCP Server
  slug: bakingtab-com-mcp-yml
modified: '2026-11-02'
name: BakingTab
nav: Providers
network: true
overview: 'BakingTab is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Baking, Cooking, Conversion, Recipes, and Food.


  The BakingTab catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BakingTab''s developer surface includes authentication and 11 more developer resources.'
random_paper: 15
rate_limits:
- limit_count: 1
  name: BakingTab Rate Limits
  slug: bakingtab-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: BakingTab API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: bakingtab-com-rules
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 18.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.62
  coverage:
    artifact_dirs: 26
    catalog_earned: 56.2
    catalog_earned_first_party: 8.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 11.6
    discoverability: 60.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BakingTab Authentication
  slug: bakingtab-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BakingTab Domain Security
  slug: bakingtab-com-domain-security
  summary_line: TLSv1.3
slug: bakingtab-com
tags:
- Baking
- Cooking
- Conversion
- Recipes
- Food
website: https://bakingtab.com/
---

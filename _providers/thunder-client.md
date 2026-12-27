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
  band: human-only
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Thunder Client is the flagship VS Code REST API client extension offering a lightweight GUI for sending HTTP requests, managing collections with environment variables, and running scriptless tests. Fe
  name: Thunder Client
  slug: thunder-client
- description: The Thunder Client CLI (@thunderclient/cli) is a Node.js command-line tool for running Thunder Client requests, collections, and cURL commands from the terminal. It supports CI/CD integration, paralle
  name: Thunder Client CLI
  slug: thunder-client-cli
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/thunder-client/plans/thunder-client-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thunder-client-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thunder-client/rate-limits/thunder-client-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thunder-client-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thunder-client/finops/thunder-client-finops.yml
  title: ''
  type: FinOps
  url: finops/thunder-client-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://medium.com/thunderclient
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/thunderclient
- group: other
  href: https://artifacts.apis.io/thunder-client/vendor-facets/thunder-client-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/thunder-client-vendor-facets.yml
- group: auth
  href: https://artifacts.apis.io/thunder-client/security/thunder-client-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thunder-client-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thunderclient
- group: company
  title: ''
  type: Website
  url: https://www.thunderclient.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thunderclient.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/thunderclient/thunder-client-support
- group: build
  title: ''
  type: VS Code Marketplace
  url: https://marketplace.visualstudio.com/items?itemName=rangav.vscode-thunder-client
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thunderclient.com/pricing
- group: build
  title: ''
  type: npm
  url: https://www.npmjs.com/package/@thunderclient/cli
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/thunderclient/thunder-client-support/releases
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/thunder-client/refs/heads/main/json-schema/thunder-client-collection-schema.json
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/thunder-client/refs/heads/main/json-schema/thunder-client-environment-schema.json
- group: design
  title: ''
  type: JSONStructure
  url: https://raw.githubusercontent.com/api-evangelist/thunder-client/refs/heads/main/json-structure/thunder-client-collection-structure.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/thunder-client/refs/heads/main/json-ld/thunder-client-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/thunder-client/refs/heads/main/vocabulary/thunder-client-vocabulary.yml
created: '2026-03-16'
description: Thunder Client is a lightweight REST API client extension for Visual Studio Code created by Ranga Vadhineni, providing a clean interface for sending HTTP requests, managing collections, and testing APIs without leaving the editor. With nearly 7 million installs, it pioneered GUI-based API testing in VS Code with 100% local storage, scriptless testing, Git Sync for team collaboration, GraphQL support, and an advanced CLI for CI/CD integration. Thunder Client supports importing collections from Postman, Insomnia, Hoppscotch, and OpenAPI 3.0, and offers pre/post-request scripting and environment variables.
examples:
- key_count: 7
  name: Thunder Client Collection Example
  slug: thunder-client-collection-example
- key_count: 5
  name: Thunder Client Environment Example
  slug: thunder-client-environment-example
finops:
- has_sources: false
  method: generated
  name: Thunder Client Finops
  primary_unit: request
  service_category: API
  slug: thunder-client-finops
  template: true
graphqls:
- description: Thunder Client is the flagship VS Code REST API client extension offering a lightweight GUI for sending HTTP requests, managing collections with environment variables, and running scriptless tests. Fe
  name: Thunder Client GraphQL API
  slug: thunder-client-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thunder-client.png
json_schemas:
- name: Thunder Client Collection
  property_count: 7
  slug: thunder-client-collection
- name: Thunder Client Environment
  property_count: 5
  slug: thunder-client-environment
json_structures:
- name: Thunder Client Collection Structure
  property_count: 0
  slug: thunder-client-collection-structure
jsonld:
- class_count: 14
  name: Thunder Client Context
  property_count: 27
  slug: thunder-client-context
layout: provider
modified: '2026-10-06'
name: Thunder Client
nav: Providers
network: true
overview: 'Thunder Client is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Client, API Testing, CI/CD, CLI, and Collection.


  The Thunder Client catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Thunder Client''s developer surface includes engineering blog, documentation, GitHub presence, pricing, changelog, and 15 more developer resources.'
plans:
- name: Thunder Client Plans Pricing
  plan_count: 3
  slug: thunder-client-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Thunder Client Rate Limits
  slug: thunder-client-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Thunder Client — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: thunder-client-jsonschema-spectral-rules
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 22.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.08
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 17.5
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 26.2
  previous_composite: 21.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thunder-client/thunder-client-2026-06-20T195320.png
security:
- kind: domain-security
  name: Thunder Client Domain Security
  slug: thunder-client-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thunder-client
tags:
- API Client
- API Testing
- CI/CD
- CLI
- Collection
- GraphQL
- REST Client
- VS Code
website: https://www.thunderclient.com
---

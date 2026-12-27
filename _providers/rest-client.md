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
    openapi_examples: documented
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
  score: 1.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST Client is a Visual Studio Code extension for sending HTTP requests and viewing responses directly within the editor. It supports .http and .rest file formats, GraphQL, cURL, multiple auth schemes
  name: REST Client
  slug: rest-client
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/rest-client/plans/rest-client-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rest-client-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rest-client/rate-limits/rest-client-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rest-client-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rest-client/finops/rest-client-finops.yml
  title: ''
  type: FinOps
  url: finops/rest-client-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Huachao/vscode-restclient/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/Huachao/vscode-restclient/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/Huachao/vscode-restclient/blob/master/CODE_OF_CONDUCT.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Huachao/vscode-restclient/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/rest-client/security/rest-client-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rest-client-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketplace.visualstudio.com/items?itemName=humao.rest-client
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Huachao/vscode-restclient#readme
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Huachao/vscode-restclient
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/rest-client/refs/heads/main/vocabulary/rest-client-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/rest-client/refs/heads/main/json-ld/rest-client-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/rest-client/data-license/rest-client-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rest-client-data-license.yml
created: '2026-03-27'
description: REST Client is a Visual Studio Code extension developed by Huachao Mao that enables developers to send HTTP requests and view responses directly within the VS Code editor. It supports RFC 2616 HTTP request format using .http and .rest files, GraphQL queries, cURL commands, multiple authentication schemes (Basic, Digest, SSL Client Certificates, Azure AD, AWS Signature v4, AWS Cognito), environment and file variables, request chaining, cookie management, code generation to multiple languages, and response saving. The extension is installed via the VS Code Marketplace under the identifier humao.rest-client and is widely used as a lightweight alternative to dedicated API clients like Postman and Insomnia.
examples:
- key_count: 5
  name: REST Client Get Request Example
  slug: rest-client-get-request-example
- key_count: 4
  name: REST Client Request Chaining Example
  slug: rest-client-request-chaining-example
finops:
- has_sources: false
  method: generated
  name: REST Client Finops
  primary_unit: request
  service_category: API
  slug: rest-client-finops
  template: true
graphqls:
- description: REST Client is a Visual Studio Code extension for sending HTTP requests and viewing responses directly within the editor. It supports .http and .rest file formats, GraphQL, cURL, multiple auth schemes
  name: REST Client GraphQL API
  slug: rest-client-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rest-client.png
json_schemas:
- name: REST Client HTTP Request
  property_count: 9
  slug: rest-client-request
json_structures:
- name: REST Client Request Structure
  property_count: 0
  slug: rest-client-request-structure
jsonld:
- class_count: 8
  name: Rest Client Context
  property_count: 13
  slug: rest-client-context
layout: provider
modified: '2026-05-02'
name: REST Client
nav: Providers
network: true
overview: 'REST Client is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Clients, HTTP Client, IDE Extension, VS Code, and API Testing.


  The REST Client catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  REST Client''s developer surface includes documentation and 13 more developer resources.'
plans:
- name: REST Client Plans Pricing
  plan_count: 3
  slug: rest-client-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: REST Client Rate Limits
  slug: rest-client-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: REST Client — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rest-client-jsonschema-spectral-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: base
      contribution: 1.37
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 26.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.41
  coverage:
    artifact_dirs: 15
    catalog_earned: 62.2
    catalog_earned_first_party: 0.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 23.5
    contract_quality: 33.8
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 40.0
  previous_composite: 26.4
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
screenshot: https://apis.io/screenshots/rest-client/rest-client-2026-06-20T193111.png
security:
- kind: domain-security
  name: REST Client Domain Security
  slug: rest-client-domain-security
  summary_line: TLSv1.3
slug: rest-client
tags:
- Clients
- HTTP Client
- IDE Extension
- VS Code
- API Testing
- Developer Tools
website: https://marketplace.visualstudio.com/items?itemName=humao.rest-client
---

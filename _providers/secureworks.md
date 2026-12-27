---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Secureworks Agentic Access
  operation_count: 3
  slug: secureworks-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.ctpx.secureworks.com
  baseurl_source: declared
  description: The Authentication API from Secureworks — 1 operation(s) for authentication.
  name: Secureworks Authentication API
  slug: secureworks-authentication-api
- baseURL: https://api.ctpx.secureworks.com
  baseurl_source: declared
  description: The System API from Secureworks — 1 operation(s) for system.
  name: Secureworks System API
  slug: secureworks-system-api
- baseURL: https://api.ctpx.secureworks.com
  baseurl_source: declared
  description: The Graph QL API from Secureworks — 1 operation(s) for graph ql.
  name: Secureworks Graph QL API
  slug: secureworks-graph-ql-api
artifact_total: 20
collections:
- collection_type: open
  name: Secureworks Taegis XDR Authentication API
  slug: open-secureworks-authentication-api
- collection_type: open
  name: Secureworks Taegis XDR Authentication GraphQL API
  slug: open-secureworks-graphql-api
- collection_type: open
  name: Secureworks Taegis XDR Authentication System API
  slug: open-secureworks-system-api
- collection_type: open
  name: Secureworks Taegis XDR API
  slug: open-secureworks-taegis-xdr
common:
- group: commercial
  href: https://artifacts.apis.io/secureworks/plans/secureworks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/secureworks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/secureworks/rate-limits/secureworks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/secureworks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/secureworks/finops/secureworks-finops.yml
  title: ''
  type: FinOps
  url: finops/secureworks-finops.yml
- group: agent
  href: https://artifacts.apis.io/secureworks/agentic-access/secureworks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/secureworks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/secureworks/security/secureworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secureworks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/secureworks/authentication/secureworks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/secureworks-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/secureworks
- group: company
  title: Website
  type: Website
  url: https://www.secureworks.com
- group: docs
  title: Taegis API Documentation
  type: Documentation
  url: https://docs.taegis.secureworks.com/apis/using_xdr_apis/
- group: auth
  title: API Authentication
  type: Authentication
  url: https://docs.taegis.secureworks.com/apis/api_authenticate/
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/secureworks
- group: build
  title: Taegis Python SDK
  type: SDKs
  url: https://github.com/secureworks/taegis-sdk-python
- group: docs
  title: VDR API Documentation
  type: Documentation
  url: https://us2.vdr.secureworks.com/api/v2/spec
- group: company
  title: API Blog Post
  type: Blog
  url: https://www.secureworks.com/blog/show-me-the-apis
- group: docs
  href: https://artifacts.apis.io/secureworks/json-schema/secureworks-alert-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/secureworks-alert-schema.json
- group: design
  href: https://artifacts.apis.io/secureworks/json-structure/secureworks-investigation-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/secureworks-investigation-structure.json
- group: design
  href: https://artifacts.apis.io/secureworks/json-ld/secureworks-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/secureworks-context.jsonld
- group: build
  href: https://artifacts.apis.io/secureworks/examples/secureworks-query-alerts-example.json
  title: ''
  type: Examples
  url: examples/secureworks-query-alerts-example.json
- group: design
  href: https://artifacts.apis.io/secureworks/rules/secureworks-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/secureworks-rules.yml
- group: design
  href: https://artifacts.apis.io/secureworks/vocabulary/secureworks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/secureworks-vocabulary.yml
created: '2026-05-02'
description: Secureworks is a cybersecurity company that provides the Taegis XDR (Extended Detection and Response) platform, offering threat detection, investigation, and response capabilities backed by 20 years of security intelligence. Taegis ingests and correlates telemetry across endpoints, network, cloud, and identity sources to detect threats and automate response workflows. The Taegis XDR API exposes GraphQL APIs for alerts, investigations, endpoint assets, identities, threat intelligence, connectors, collectors, playbooks, and users, with OAuth2 client credentials authentication and multi-region deployment support.
examples:
- key_count: 2
  name: Secureworks Query Alerts Example
  slug: secureworks-query-alerts-example
finops:
- has_sources: false
  method: generated
  name: Secureworks Finops
  primary_unit: request
  service_category: API
  slug: secureworks-finops
  template: true
graphqls:
- description: 'The Secureworks Taegis XDR API provides GraphQL-based programmatic access to the Taegis extended detection and response platform. The API supports alerts, investigations, endpoint assets, identities, '
  name: Secureworks GraphQL API
  slug: secureworks-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/secureworks.png
json_schemas:
- name: Secureworks Taegis Alert
  property_count: 10
  slug: secureworks-alert
json_structures:
- name: Secureworks Investigation Structure
  property_count: 10
  slug: secureworks-investigation-structure
jsonld:
- class_count: 25
  name: Secureworks Context
  property_count: 3
  slug: secureworks-context
layout: provider
modified: '2026-05-19'
name: Secureworks
nav: Providers
network: true
overview: 'Secureworks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Authentication API, System API, and Graph QL API. Tagged areas include Cybersecurity, XDR, Threat Detection, Security Operations, and Incident Response.


  The Secureworks catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Secureworks'' developer surface includes authentication, documentation, engineering blog, code examples, and 16 more developer resources.'
plans:
- name: Secureworks Plans Pricing
  plan_count: 3
  slug: secureworks-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Secureworks Rate Limits
  slug: secureworks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Secureworks — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: secureworks-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Secureworks API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 3
  slug: secureworks-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.52
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 17.4
    contract_quality: 63.6
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/secureworks/secureworks-2026-06-20T193632.png
security:
- kind: authentication
  name: Secureworks Authentication
  slug: secureworks-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Secureworks Domain Security
  slug: secureworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: secureworks
tags:
- Cybersecurity
- XDR
- Threat Detection
- Security Operations
- Incident Response
- MDR
- Threat Intelligence
website: https://www.secureworks.com
---

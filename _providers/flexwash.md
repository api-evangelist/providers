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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: FlexWash API lets approved partners read and write FlexWash data over HTTPS, including members, customers, vehicles, promotions, sales, and analytics.
  name: FlexWash API
  slug: flexwash-api-2
- baseURL: https://api.flexwash.com
  baseurl_source: declared
  description: FlexWash API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: FlexWash API
  slug: flexwash-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/flexwash/rules/flexwash-rules.yml
  title: ''
  type: Spectral
  url: rules/flexwash-rules.yml
- group: design
  href: https://artifacts.apis.io/flexwash/json-ld/flexwash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flexwash-context.jsonld
- group: design
  href: https://artifacts.apis.io/flexwash/vocabulary/flexwash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flexwash-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flexwash/data-model/flexwash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flexwash-data-model.yml
- group: design
  href: https://artifacts.apis.io/flexwash/conformance/flexwash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flexwash-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flexwash/llms/flexwash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flexwash-llms.txt
- group: other
  href: https://artifacts.apis.io/flexwash/a2a/flexwash-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/flexwash-a2a.yml
- group: auth
  href: https://artifacts.apis.io/flexwash/well-known/flexwash-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flexwash-help-security.txt
- group: agent
  href: https://artifacts.apis.io/flexwash/well-known/flexwash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flexwash-well-known.yml
- group: other
  href: https://artifacts.apis.io/flexwash/hosts/flexwash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flexwash-hosts.yml
- group: other
  href: https://artifacts.apis.io/flexwash/vendors/flexwash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flexwash-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.flexwash.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flexwash.com/resources/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FlexWashTech
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.flexwash.com/getting-started/introduction
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.flexwash.com`
- group: auth
  href: https://artifacts.apis.io/flexwash/security/flexwash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexwash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flexwash.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.flexwash.com/
coverage:
  checked: '2026-12-16'
  detail: Documentation provides markdown pages but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts were found.
  evidence:
  - status: 404
    url: https://api.flexwash.com/openapi.json
  - status: 500
    url: https://api.flexwash.com/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: FlexWash provides an AI‑enhanced point‑of‑sale and CRM platform for car wash operators. Founded by two brothers with hands‑on experience running a family car wash, the solution integrates membership management, license‑plate recognition, payment processing, reporting, and third‑party tools such as accounting and marketing systems. The platform aims to reduce overhead, increase average ticket size, and enable operators to build robust membership programs while leveraging AI for operational insights.
image: https://www.flexwash.com/images/og-flexwash-brand-2026-12.png
json_schemas:
- name: PostExternalAccessTokenRequest
  property_count: 2
  slug: flexwash-post-external-access-token-request
jsonld:
- class_count: 1
  name: Flexwash Context
  property_count: 2
  slug: flexwash-context
layout: provider
modified: '2026-12-16'
name: FlexWash
nav: Providers
network: true
overview: 'FlexWash is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Car Wash, Point-of-Sale, CRM, and Artificial Intelligence.


  The FlexWash catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlexWash''s developer surface includes support, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: FlexWash API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: flexwash-rules
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 15.1
      score: 14.2
      weight: 0.15
    base: 25.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.84
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 25.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FlexWash Domain Security
  slug: flexwash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flexwash
tags:
- Company
- Car Wash
- Point-of-Sale
- CRM
- Artificial Intelligence
website: https://www.flexwash.com/
---

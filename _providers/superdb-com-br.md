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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 30.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://auth.superdb.com.br
  baseurl_source: declared
  description: SuperDB API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: SuperDB API
  slug: superdb-com-br-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/superdb-com-br/plans/superdb-com-br-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superdb-com-br-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/superdb-com-br/rules/superdb-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/superdb-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/superdb-com-br/json-ld/superdb-com-br-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/superdb-com-br-context.jsonld
- group: design
  href: https://artifacts.apis.io/superdb-com-br/vocabulary/superdb-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/superdb-com-br-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/superdb-com-br/data-model/superdb-com-br-data-model.yml
  title: ''
  type: DataModel
  url: data-model/superdb-com-br-data-model.yml
- group: build
  href: https://artifacts.apis.io/superdb-com-br/cli/superdb-com-br-cli.yml
  title: ''
  type: CLI
  url: cli/superdb-com-br-cli.yml
- group: auth
  href: https://artifacts.apis.io/superdb-com-br/authentication/superdb-com-br-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superdb-com-br-authentication.yml
- group: design
  href: https://artifacts.apis.io/superdb-com-br/conformance/superdb-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superdb-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/superdb-com-br/llms/superdb-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superdb-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/superdb-com-br/well-known/superdb-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superdb-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/superdb-com-br/hosts/superdb-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superdb-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/superdb-com-br/vendors/superdb-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/superdb-com-br-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.superdb.com.br
- group: start
  title: ''
  type: Login
  url: https://app.superdb.com.br/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superdb-br
- group: start
  title: ''
  type: GettingStarted
  url: https://superdb.com.br/docs/quickstart/cloud
- group: auth
  href: https://artifacts.apis.io/superdb-com-br/security/superdb-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superdb-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superdb.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://superdb.com.br/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://superdb.com.br/precos
- group: company
  title: ''
  type: Blog
  url: https://superdb.com.br/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superdb.com.br/termos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://superdb.com.br/privacidade
- group: operate
  title: ''
  type: Support
  url: https://superdb.com.br/suporte
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://superdb.com.br/docs/api-rest
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: SuperDB is a Brazilian backend-as-a-service platform that provides a multi-tenant PostgreSQL database, authentication, real‑time features, storage and other services tailored for developers in Brazil. It offers pricing in Brazilian reais, integrates with local payment methods like PIX and boleto, and includes native support for Brazilian identifiers (CPF/CNPJ) and WhatsApp OTP. The service is hosted in Brazil, ensuring data residency and compliance with local regulations.
image: https://superdb.com.br/og/home.png
json_schemas:
- name: DeleteGroupsV1GroupidTenantsSlugPurgeResponse
  property_count: 4
  slug: superdb-com-br-delete-groups-v1-groupid-tenants-slug-purge-response
- name: GetGroupsV1GroupidTenantsIdResponse
  property_count: 4
  slug: superdb-com-br-get-groups-v1-groupid-tenants-id-response
- name: GetGroupsV1GroupidTenantsResponse
  property_count: 7
  slug: superdb-com-br-get-groups-v1-groupid-tenants-response
- name: GetPlatformV1GroupsIdResponse
  property_count: 5
  slug: superdb-com-br-get-platform-v1-groups-id-response
- name: GetPlatformV1GroupsResponse
  property_count: 1
  slug: superdb-com-br-get-platform-v1-groups-response
- name: PostPlatformV1GroupsResponse
  property_count: 1
  slug: superdb-com-br-post-platform-v1-groups-response
jsonld:
- class_count: 17
  name: Superdb Com Br Context
  property_count: 27
  slug: superdb-com-br-context
layout: provider
modified: '2026-11-26'
name: SuperDB
nav: Providers
network: true
overview: 'SuperDB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Backend-as-a-Service, Brazil, PostgreSQL, Authentication, and Real-Time.


  The SuperDB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SuperDB''s developer surface includes CLI, authentication, getting-started guide, documentation, pricing, engineering blog, support, and 17 more developer resources.'
plans:
- name: SuperDB Plans Pricing
  plan_count: 3
  slug: superdb-com-br-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: SuperDB API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 2
  slug: superdb-com-br-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 43.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.26
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 44.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SuperDB Authentication
  slug: superdb-com-br-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SuperDB Domain Security
  slug: superdb-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superdb-com-br
tags:
- Backend-as-a-Service
- Brazil
- PostgreSQL
- Authentication
- Real-Time
website: https://superdb.com.br/
---

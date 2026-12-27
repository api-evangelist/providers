---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    consent_identity: deployed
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
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sandbox.observesdata.com
  baseurl_source: declared
  description: ObservesData API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: ObservesData API
  slug: observesdata-com-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/observesdata-com/rules/observesdata-com-rules.yml
  title: ''
  type: Spectral
  url: rules/observesdata-com-rules.yml
- group: design
  href: https://artifacts.apis.io/observesdata-com/json-ld/observesdata-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/observesdata-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/observesdata-com/vocabulary/observesdata-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/observesdata-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/observesdata-com/data-model/observesdata-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/observesdata-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/observesdata-com/conventions/observesdata-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/observesdata-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/observesdata-com/authentication/observesdata-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/observesdata-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/observesdata-com/conformance/observesdata-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/observesdata-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/observesdata-com/llms/observesdata-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/observesdata-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/observesdata-com/well-known/observesdata-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/observesdata-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/observesdata-com/hosts/observesdata-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/observesdata-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/observesdata-com/vendors/observesdata-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/observesdata-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://observesdata.com/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://observesdata.com/solutions/developers
- group: auth
  href: https://artifacts.apis.io/observesdata-com/security/observesdata-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/observesdata-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://observesdata.com
- group: docs
  title: ''
  type: Documentation
  url: https://observesdata.com/guides/domain-api/sandbox-quickstart
coverage:
  checked: '2026-12-23'
  detail: Documentation pages are reachable but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://observesdata.com/solutions/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: ObservesData provides synthetic observation data for API testing, focusing on UK domain status records. The platform offers a sandbox with example facts about domain observations over time and supplies test keys via a registration endpoint. Documentation and quick‑start guides are available at its developer portal, though live data access is not yet open to the public.
image: https://observesdata.com/static/og.png
json_schemas:
- name: PostMcpRequest
  property_count: 3
  slug: observesdata-com-post-mcp-request
- name: PostV1DomainsLookupRequest
  property_count: 1
  slug: observesdata-com-post-v1-domains-lookup-request
jsonld:
- class_count: 2
  name: Observesdata Com Context
  property_count: 4
  slug: observesdata-com-context
layout: provider
modified: '2026-12-23'
name: ObservesData
nav: Providers
network: true
overview: 'ObservesData is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Sandbox, and Observability.


  The ObservesData catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ObservesData''s developer surface includes authentication, documentation, and 14 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: ObservesData API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: observesdata-com-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 22.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.1
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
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
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ObservesData Authentication
  slug: observesdata-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ObservesData Domain Security
  slug: observesdata-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: observesdata-com
tags:
- Company
- Data
- Sandbox
- Observability
website: https://observesdata.com
---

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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides utility APIs such as business‑day calculations, DNS over HTTPS, RDAP domain data, and other infrastructure data.
  name: Toolvend API
  slug: toolvend-api
- baseURL: https://toolvend.dev
  baseurl_source: declared
  description: Toolvend API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Toolvend API
  slug: toolvend-dev-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/toolvend-dev/rules/toolvend-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/toolvend-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/toolvend-dev/json-ld/toolvend-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toolvend-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/toolvend-dev/vocabulary/toolvend-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toolvend-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/toolvend-dev/data-model/toolvend-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toolvend-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/toolvend-dev/conformance/toolvend-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toolvend-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toolvend-dev/llms/toolvend-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toolvend-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/toolvend-dev/hosts/toolvend-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toolvend-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/toolvend-dev/vendors/toolvend-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toolvend-dev-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://toolvend.dev/docs/url-inspect
- group: start
  title: ''
  type: GettingStarted
  url: https://toolvend.dev/quickstart
- group: auth
  href: https://artifacts.apis.io/toolvend-dev/security/toolvend-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolvend-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toolvend.dev/
coverage:
  checked: '2026-11-26'
  detail: The provider's documentation pages are readable HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract is published.
  evidence:
  - status: 200
    url: https://toolvend.dev/docs/url-inspect
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Toolvend provides a portfolio of small, fast, machine-payable utility APIs that operate without accounts or API keys. Payments are made per call using USDC via the x402 protocol on supported blockchain networks. The platform offers services such as business‑day calculations, DNS over HTTPS, RDAP domain data, and more, targeting developers who need simple, pay‑as‑you‑go access to infrastructure data.
json_schemas:
- name: GetUrlInspectResponse
  property_count: 10
  slug: toolvend-dev-get-url-inspect-response
jsonld:
- class_count: 1
  name: Toolvend Dev Context
  property_count: 10
  slug: toolvend-dev-context
layout: provider
modified: '2026-11-26'
name: Toolvend
nav: Providers
network: true
overview: 'Toolvend is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Utility, Blockchain, Payments, and Infrastructure.


  The Toolvend catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Toolvend''s developer surface includes documentation, getting-started guide, and 10 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Toolvend API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: toolvend-dev-rules
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 13.2
      score: 6.7
      weight: 0.15
    base: 17.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.85
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.2
    catalog_earned_first_party: 0.0
    catalog_gap: 70.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 23.3
    developer_ergonomics: 20.9
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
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
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Toolvend Domain Security
  slug: toolvend-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: toolvend-dev
tags:
- Utility
- Blockchain
- Payments
- Infrastructure
website: https://toolvend.dev/
---

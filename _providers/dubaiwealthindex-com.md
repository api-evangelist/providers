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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Independent property intelligence API providing Dubai property price, rent and return data.
  name: Dubai Wealth Index API
  slug: dubai-wealth-index-api
- baseURL: https://dubaiwealthindex.com
  baseurl_source: declared
  description: Registered Dubai prices, rents, gross yields and short-term rates, apartments by building and area, villas by community, published as data. Medians of Dubai Land Department sale transactions and Ejari
  name: Dubai Wealth Index HTTP API API
  slug: dubai-wealth-index-http-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/dubaiwealthindex-com/rules/dubaiwealthindex-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dubaiwealthindex-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dubaiwealthindex-com/json-ld/dubaiwealthindex-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dubaiwealthindex-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/dubaiwealthindex-com/vocabulary/dubaiwealthindex-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dubaiwealthindex-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dubaiwealthindex-com/conformance/dubaiwealthindex-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dubaiwealthindex-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/dubaiwealthindex-com/data-model/dubaiwealthindex-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dubaiwealthindex-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/dubaiwealthindex-com/errors/dubaiwealthindex-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dubaiwealthindex-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/dubaiwealthindex-com/llms/dubaiwealthindex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dubaiwealthindex-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/dubaiwealthindex-com/well-known/dubaiwealthindex-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dubaiwealthindex-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dubaiwealthindex-com/hosts/dubaiwealthindex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dubaiwealthindex-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dubaiwealthindex-com/vendors/dubaiwealthindex-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dubaiwealthindex-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dubaiwealthindex-com/security/dubaiwealthindex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dubaiwealthindex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dubaiwealthindex.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://dubaiwealthindex.com/openapi.json
  - status: 401
    url: https://dubaiwealthindex.com/api/mcp
  - status: 403
    url: https://dubaiwealthindex.com/
  reason: partner-login
  state: gated
created: '2026-11-06'
description: Dubai Wealth Index provides independent property intelligence for Dubai, aggregating recorded sale prices, registered rents, and comparable returns from Dubai Land Department and Ejari records. It offers forward Airbnb asking rates, building data, and market analytics to help investors, developers, and renters understand property performance across the emirate.
jsonld:
- class_count: 4
  name: Dubaiwealthindex Com Context
  property_count: 67
  slug: dubaiwealthindex-com-context
layout: provider
modified: '2026-11-06'
name: Dubai Wealth Index
nav: Providers
network: true
overview: 'Dubai Wealth Index publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including HTTP API API, and 1 more. Tagged areas include Real Estate, Data Analytics, Dubai, Property Market, and Investment.


  The Dubai Wealth Index catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Dubai Wealth Index API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: dubaiwealthindex-com-rules
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 19.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.69
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 41.3
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    conformance: derived
    mcp: derived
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Dubai Wealth Index Domain Security
  slug: dubaiwealthindex-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dubaiwealthindex-com
tags:
- Real Estate
- Data Analytics
- Dubai
- Property Market
- Investment
website: https://dubaiwealthindex.com/
---

---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Unique Domains API provides domain availability, pricing, registrar data, and comparable sales. Free calls need no key.
  name: Unique Domains API
  slug: unique-domains-api-2
- baseURL: https://api.unique.domains
  baseurl_source: declared
  description: 'Unique Domains API as documented publicly: 80 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Unique Domains API
  slug: unique-domains-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/unique-domains/rate-limits/unique-domains-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unique-domains-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unique-domains/plans/unique-domains-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unique-domains-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unique-domains/rules/unique-domains-rules.yml
  title: ''
  type: Spectral
  url: rules/unique-domains-rules.yml
- group: design
  href: https://artifacts.apis.io/unique-domains/json-ld/unique-domains-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unique-domains-context.jsonld
- group: design
  href: https://artifacts.apis.io/unique-domains/vocabulary/unique-domains-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unique-domains-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/unique-domains/data-model/unique-domains-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unique-domains-data-model.yml
- group: design
  href: https://artifacts.apis.io/unique-domains/conventions/unique-domains-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unique-domains-conventions.yml
- group: design
  href: https://artifacts.apis.io/unique-domains/conformance/unique-domains-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unique-domains-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unique-domains/llms/unique-domains-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unique-domains-llms.txt
- group: other
  href: https://artifacts.apis.io/unique-domains/hosts/unique-domains-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unique-domains-hosts.yml
- group: other
  href: https://artifacts.apis.io/unique-domains/vendors/unique-domains-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unique-domains-vendors.yml
- group: build
  href: https://artifacts.apis.io/unique-domains/packages/unique-domains-packages.yml
  title: ''
  type: SDKs
  url: packages/unique-domains-packages.yml
- group: build
  href: https://artifacts.apis.io/unique-domains/packages/unique-domains-packages.yml
  title: ''
  type: Packages
  url: packages/unique-domains-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unique.domains/terms
- group: start
  title: ''
  type: SignUp
  url: https://unique.domains/business-ideas/trends/sign-up-bonus-apps
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unique.domains/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://unique.domains/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://unique.domains/news
- group: other
  title: ''
  type: Leadership
  url: https://unique.domains/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uniquedomains
- group: docs
  title: ''
  type: APIReference
  url: https://unique.domains/llms.txt
- group: auth
  href: https://artifacts.apis.io/unique-domains/security/unique-domains-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unique-domains-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unique.domains
- group: docs
  title: ''
  type: Documentation
  url: https://unique.domains/api
coverage:
  checked: '2026-11-12'
  detail: The API documentation is HTML only and no OpenAPI/GraphQL/AsyncAPI spec could be found.
  evidence:
  - status: 200
    url: https://unique.domains/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Unique Domains provides a searchable database of one-word domain names across over 500 TLDs, offering pricing, demand, and risk context. Users can explore available domains, filter by price, popularity, and TLD, and obtain detailed metrics such as median ask price, renewal costs, and brandability scores. The platform updates daily, delivering real-time data to help businesses and individuals identify valuable domain opportunities.
image: https://unique.domains/public/og/master-1200x630.png
json_schemas:
- name: GetV1DomainsDropsResponse
  property_count: 1
  slug: unique-domains-get-v1-domains-drops-response
- name: GetV1NamesGetPlumbingRegistryResponse
  property_count: 1
  slug: unique-domains-get-v1-names-get-plumbing-registry-response
- name: PostNamesBatchRequest
  property_count: 1
  slug: unique-domains-post-names-batch-request
jsonld:
- class_count: 3
  name: Unique Domains Context
  property_count: 2
  slug: unique-domains-context
layout: provider
modified: '2026-11-12'
name: Unique Domains
nav: Providers
network: true
overview: 'Unique Domains is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Domain, Data, Pricing, and Search.


  The Unique Domains catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Unique Domains'' developer surface includes signup flow, pricing, API reference, documentation, and 20 more developer resources.'
plans:
- name: Unique Domains Plans Pricing
  plan_count: 2
  slug: unique-domains-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 4
  name: Unique Domains Rate Limits
  slug: unique-domains-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Unique Domains API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 2
  slug: unique-domains-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 34.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.11
  coverage:
    artifact_dirs: 21
    catalog_earned: 66.8
    catalog_earned_first_party: 20.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 24.3
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unique Domains Domain Security
  slug: unique-domains-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unique-domains
tags:
- Domain
- Data
- Pricing
- Search
website: https://unique.domains
---

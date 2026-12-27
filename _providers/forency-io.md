---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Forency API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Forency API
  slug: forency-io-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/forency-io/plans/forency-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forency-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/forency-io/rules/forency-io-rules.yml
  title: ''
  type: Spectral
  url: rules/forency-io-rules.yml
- group: design
  href: https://artifacts.apis.io/forency-io/json-ld/forency-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/forency-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/forency-io/vocabulary/forency-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/forency-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/forency-io/data-model/forency-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/forency-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/forency-io/conformance/forency-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/forency-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/forency-io/hosts/forency-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forency-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/forency-io/vendors/forency-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forency-io-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://forency.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://forency.io/docs
- group: company
  title: ''
  type: Blog
  url: https://forency.io/blog/forency-vs-builtwith-vs-wappalyzer
- group: auth
  href: https://artifacts.apis.io/forency-io/security/forency-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forency-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forency.io/
coverage:
  checked: '2026-11-08'
  detail: Docs page at https://forency.io/docs returns a JavaScript-rendered HTML shell with no machine-readable spec.
  evidence:
  - status: 200
    url: https://forency.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Forency provides website technology forensics, offering a REST API and MCP server that scans any URL to identify its CMS, frameworks, analytics, payments, CRM, and over 100 other technologies. The service targets AI agents and sales teams, delivering free scans with optional paid plans up to $49/mo. It emphasizes modern stacks like Next.js, Astro, Svelte, Supabase, and Tailwind, and positions itself as a cost-effective alternative to competitors such as BuiltWith and Wappalyzer.
json_schemas:
- name: PostApiV1BatchRequest
  property_count: 1
  slug: forency-io-post-api-v1-batch-request
- name: PostApiV1BatchResponse
  property_count: 15
  slug: forency-io-post-api-v1-batch-response
- name: PostApiV1LookupRequest
  property_count: 1
  slug: forency-io-post-api-v1-lookup-request
- name: PostApiV1LookupResponse
  property_count: 2
  slug: forency-io-post-api-v1-lookup-response
jsonld:
- class_count: 4
  name: Forency Io Context
  property_count: 17
  slug: forency-io-context
layout: provider
modified: '2026-11-08'
name: Forency
nav: Providers
network: true
overview: 'Forency is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Forensics, Artificial Intelligence, and Sales.


  The Forency catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Forency''s developer surface includes pricing, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Forency Plans Pricing
  plan_count: 4
  slug: forency-io-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Forency API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: forency-io-rules
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 23.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.97
  coverage:
    artifact_dirs: 17
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 24.6
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forency-io/forency-io-2026-12-08T210421.png
security:
- kind: domain-security
  name: Forency Domain Security
  slug: forency-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forency-io
tags:
- Company
- Technology
- Forensics
- Artificial Intelligence
- Sales
website: https://forency.io/
---

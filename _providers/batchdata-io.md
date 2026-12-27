---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BatchData offers property data APIs covering assessor data, property owner data, address verification, skip tracing, phone verification and more.
  name: BatchData API
  slug: batchdata-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/batchdata-io/plans/batchdata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/batchdata-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/batchdata-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/batchdata-io/changelog/batchdata-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/batchdata-io-changelog.yml
- group: agent
  href: https://artifacts.apis.io/batchdata-io/llms/batchdata-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/batchdata-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/batchdata-io/well-known/batchdata-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/batchdata-io-help-security.txt
- group: agent
  href: https://artifacts.apis.io/batchdata-io/well-known/batchdata-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/batchdata-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/batchdata-io/hosts/batchdata-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/batchdata-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/batchdata-io/vendors/batchdata-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/batchdata-io-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.batchdata.io/en/
- group: company
  title: ''
  type: Newsroom
  url: https://batchdata.io/news
- group: other
  title: ''
  type: Leadership
  url: https://batchdata.io/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://help.batchdata.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.batchdata.com/
- group: auth
  href: https://artifacts.apis.io/batchdata-io/security/batchdata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/batchdata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://batchdata.io
- group: commercial
  title: ''
  type: Pricing
  url: https://batchdata.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://batchdata.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://batchdata.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://batchdata.io/blog
coverage:
  checked: '2026-11-16'
  detail: Documentation pages exist but no OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://batchdata.io/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: BatchData provides real‑estate and property‑related data APIs, offering extensive datasets for property ownership, address verification, skip‑tracing, phone DNC, demographic, and valuation information. Their platform serves developers, marketers, and financial services with searchable APIs for property search, owner enrichment, and risk underwriting, backed by transparent pricing plans and a hosted MCP server for bulk data delivery.
image: https://batchdata.io/wp-content/uploads/2024/12/Batchdata-Meta-image-1.jpg
layout: provider
modified: '2026-11-16'
name: BatchData
nav: Providers
network: true
overview: 'BatchData is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Data API, Property Verification, and Skip Tracing.


  BatchData''s developer surface includes changelog, support, documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: BatchData Plans Pricing
  plan_count: 4
  slug: batchdata-io-plans-pricing
random_paper: 25
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 27.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.4
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 78.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BatchData Domain Security
  slug: batchdata-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: batchdata-io
tags:
- Company
- Real Estate
- Data API
- Property Verification
- Skip Tracing
website: https://batchdata.io
---

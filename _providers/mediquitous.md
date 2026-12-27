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
    auth_clarity: served
    cli: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API documented on the Mediquitous website, but no machine‑readable contract was found.
  name: Mediquitous API
  slug: mediquitous-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mediquitous/llms/mediquitous-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mediquitous-llms.txt
- group: agent
  href: https://artifacts.apis.io/mediquitous/well-known/mediquitous-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mediquitous-well-known.yml
- group: other
  href: https://artifacts.apis.io/mediquitous/hosts/mediquitous-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mediquitous-hosts.yml
- group: other
  href: https://artifacts.apis.io/mediquitous/vendors/mediquitous-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mediquitous-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://mediquitous.com/News
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.mediquitous.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.imweb.me/
- group: auth
  href: https://artifacts.apis.io/mediquitous/security/mediquitous-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mediquitous-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mediquitous.com
- group: other
  title: ''
  type: Image
  url: https://cdn.imweb.me/upload/S20230323275b55422f172/66c379089ec90.png
coverage:
  checked: '2026-12-16'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract could be located.
  evidence:
  - status: 200
    url: https://mediquitous.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-15'
description: Mediquitous is a global e‑commerce platform and brand builder offering a marketplace for fashion, wellness, and lifestyle products. It provides tools for merchants to create online stores, manage inventory, process payments, and engage customers through integrated marketing features. The company emphasizes quality, social impact, and innovative digital experiences, serving both consumers and businesses across multiple regions.
image: https://cdn.imweb.me/upload/S20230323275b55422f172/66c379089ec90.png
layout: provider
modified: '2026-12-15'
name: Mediquitous
nav: Providers
network: true
overview: 'Mediquitous is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Marketplace, Fashion, and Wellness.


  Mediquitous'' developer surface includes documentation and 9 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 11.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: Mediquitous Domain Security
  slug: mediquitous-domain-security
  summary_line: TLSv1.3
slug: mediquitous
tags:
- Company
- E-Commerce
- Marketplace
- Fashion
- Wellness
- Brand Builder
website: https://mediquitous.com
---

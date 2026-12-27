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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Freightify provides API access to freight rate data and logistics operations as documented in the Help Center.
  name: Freightify API
  slug: freightify-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/freightify/llms/freightify-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freightify-llms.txt
- group: other
  href: https://artifacts.apis.io/freightify/hosts/freightify-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freightify-hosts.yml
- group: other
  href: https://artifacts.apis.io/freightify/vendors/freightify-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freightify-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.freightify.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.freightify.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.freightify.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.freightify.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.freightify.com/en/article/getting-started-with-online-rate-search-admin
- group: docs
  title: ''
  type: Documentation
  url: https://developer.freightify.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.freightify.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/freightify
- group: auth
  href: https://artifacts.apis.io/freightify/security/freightify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freightify-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.freightify.com
coverage:
  checked: '2026-12-02'
  detail: Help Center provides markdown articles but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://help.freightify.com/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Freightify provides an AI‑powered freight rate management platform that centralises, manages and distributes spot and contract rates across global carriers. The solution offers a RateOS engine built on over 100,000 carrier rate sheets, integrates with TMS/ERP systems, and serves forwarders, shippers and logistics tech providers worldwide. It includes a core platform for procurement, management, quotation, customer portal, track‑trace, analytics, and an API product for developers to embed rate data into their workflows.
image: https://cdn.prod.website-files.com/608171a7729d06479059b84b/60ab86b56c028d1c6135501b_Sharing%20thumbnail.png
layout: provider
modified: '2026-12-02'
name: Freightify
nav: Providers
network: true
overview: 'Freightify is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freight, Logistics, and Rate Management.


  Freightify''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freightify/freightify-2026-12-08T210825.png
security:
- kind: domain-security
  name: Freightify Domain Security
  slug: freightify-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freightify
tags:
- Company
- Freight
- Logistics
- Rate Management
website: https://www.freightify.com
---

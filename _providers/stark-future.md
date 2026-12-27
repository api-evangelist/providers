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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/stark-future/llms/stark-future-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stark-future-llms.txt
- group: agent
  href: https://artifacts.apis.io/stark-future/well-known/stark-future-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stark-future-well-known.yml
- group: other
  href: https://artifacts.apis.io/stark-future/hosts/stark-future-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stark-future-hosts.yml
- group: other
  href: https://artifacts.apis.io/stark-future/vendors/stark-future-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stark-future-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://starkfuture.com/terms
- group: operate
  title: ''
  type: Support
  url: https://starkfuture.com/support
- group: start
  title: ''
  type: Login
  url: https://starkfuture.com/login
- group: other
  title: ''
  type: Leadership
  url: https://starkfuture.com/team
- group: auth
  href: https://artifacts.apis.io/stark-future/security/stark-future-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stark-future-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://starkfuture.com
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine-readable contract found at the API host.
  evidence:
  - status: 404
    url: https://api.starkfuture.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Stark Future designs and sells high-performance electric bicycles and accessories, focusing on innovative design, sustainability, and a premium riding experience. Their product line includes the VARG series, offering models such as EX, MX 1.2, and SM, each featuring advanced motor technology, sleek aesthetics, and customizable options. The company also provides a comprehensive support ecosystem, including technical tutorials, a dealer network, and a dedicated customer service portal. Stark Future emphasizes quality, safety, and environmental responsibility, as reflected in their publicly available Quality Policy and Code of Conduct documents.
image: https://starkfuture.com/img/1920x1080/667e1be9-274e-4b20-9a5f-96c4c62f269e.jpg
layout: provider
modified: '2026-12-17'
name: Stark Future
nav: Providers
network: true
overview: 'Stark Future is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electric Bikes, Mobility, Sustainability, and Premium Design.


  Stark Future''s developer surface includes support and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 11.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.34
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stark Future Domain Security
  slug: stark-future-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stark-future
tags:
- Company
- Electric Bikes
- Mobility
- Sustainability
- Premium Design
website: https://starkfuture.com
---

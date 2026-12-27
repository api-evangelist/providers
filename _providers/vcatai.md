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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API not available; attempts to fetch OpenAPI spec returned HTTP 403, and API reference URL returned 404.
  name: Vcatai API
  slug: vcatai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/vcatai/llms/vcatai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vcatai-llms.txt
- group: agent
  href: https://artifacts.apis.io/vcatai/well-known/vcatai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vcatai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vcatai/hosts/vcatai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vcatai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vcatai/vendors/vcatai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vcatai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://original.vcat.ai/policy/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://original.vcat.ai/policy/privacy-policy
- group: company
  href: https://vcat.ai/blog/aiinsight_66
  title: ''
  type: Blog
  url: https://vcat.ai/blog/aiinsight_66?utm_source=hub&utm_medium=internal&utm_campaign=blog_card
- group: auth
  href: https://artifacts.apis.io/vcatai/security/vcatai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vcatai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vcat.ai
- group: other
  title: ''
  type: Image
  url: https://vcat.ai/assets/images/logo_vcat_ai_w.svg
coverage:
  checked: '2026-12-25'
  detail: OpenAPI spec endpoints returned 403 and API reference returned 404, no machine-readable contract found.
  evidence:
  - status: 403
    url: https://api.vcat.ai/openapi.json
  - status: 404
    url: https://agent.vcat.ai/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: VCAT.AI provides AI-powered marketing agents that handle ad creative research, production, operations, and search visibility. Their platform offers tools such as Creagen, Smart Banner, AdCatch, and GEO Agent, serving over 50,000 brands worldwide. The company positions itself as an AI marketing team delivering results across all marketing areas.
image: https://vcat.ai/assets/images/og-image.png
layout: provider
modified: '2026-12-24'
name: Vcatai
nav: Providers
network: true
overview: 'Vcatai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketing, Advertising, and Software-as-a-Service.


  Vcatai''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 10.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vcatai Domain Security
  slug: vcatai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vcatai
tags:
- Company
- Artificial Intelligence
- Marketing
- Advertising
- Software-as-a-Service
website: https://vcat.ai
---

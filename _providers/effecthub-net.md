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
- description: EffectHub provides a JSON-RPC MCP API for searching AI tools, retrieving tool details, listing alternatives, and comparing tools.
  name: EffectHub API
  slug: effecthub-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/effecthub-net/plans/effecthub-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/effecthub-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/effecthub-net/llms/effecthub-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/effecthub-net-llms.txt
- group: other
  href: https://artifacts.apis.io/effecthub-net/hosts/effecthub-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/effecthub-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/effecthub-net/vendors/effecthub-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/effecthub-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://effecthub.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://effecthub.net/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://effecthub.net/news
- group: start
  title: ''
  type: Login
  url: https://effecthub.net/login
- group: docs
  title: ''
  type: Documentation
  url: https://effecthub.net/ai-for/documentation
- group: company
  title: ''
  type: Blog
  url: https://effecthub.net/blog
- group: auth
  href: https://artifacts.apis.io/effecthub-net/security/effecthub-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/effecthub-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://effecthub.net/
created: '2026-11-06'
description: EffectHub is an AI tools catalog that verifies each listed tool for availability, pricing, and alternatives. The platform continuously re‑checks tools to ensure they are alive, provides detailed pricing information, and offers comparative insights, helping users discover reliable AI solutions.
image: https://effecthub.net/opengraph-image?4668bc0e72022652
layout: provider
modified: '2026-11-06'
name: EffectHub
nav: Providers
network: true
overview: 'EffectHub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Catalog, Tools, Pricing, and Verification.


  EffectHub''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
plans:
- name: EffectHub Plans Pricing
  plan_count: 8
  slug: effecthub-net-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 20.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EffectHub Domain Security
  slug: effecthub-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: effecthub-net
tags:
- Artificial Intelligence
- Catalog
- Tools
- Pricing
- Verification
- Company
website: https://effecthub.net/
---

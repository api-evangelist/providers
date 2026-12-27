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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/fiberfinder-ai/plans/fiberfinder-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fiberfinder-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fiberfinder-ai/llms/fiberfinder-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fiberfinder-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/fiberfinder-ai/hosts/fiberfinder-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fiberfinder-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fiberfinder-ai/vendors/fiberfinder-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fiberfinder-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://fiberfinder.ai/status
- group: start
  title: ''
  type: SignUp
  url: https://fiberfinder.ai/signup
- group: auth
  href: https://artifacts.apis.io/fiberfinder-ai/security/fiberfinder-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiberfinder-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fiberfinder.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://fiberfinder.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://fiberfinder.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fiberfinder.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fiberfinder.ai/terms
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.fiberfinder.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: FiberFinder LLC provides a free, independent service that helps consumers discover fiber internet providers at their exact address. It aggregates real‑world speed data and coverage maps, highlighting local ISPs often missed by larger comparison sites. The platform aims to be unbiased, transparent, and AI‑enhanced to deliver accurate, up‑to‑date information for anyone seeking fiber broadband.
layout: provider
modified: '2026-11-07'
name: FiberFinder
nav: Providers
network: true
overview: 'FiberFinder is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fiber, Internet, Broadband, Artificial Intelligence, and Consumer.


  FiberFinder''s developer surface includes signup flow, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: FiberFinder Plans Pricing
  plan_count: 3
  slug: fiberfinder-ai-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 18.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.22
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FiberFinder Domain Security
  slug: fiberfinder-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fiberfinder-ai
tags:
- Fiber
- Internet
- Broadband
- Artificial Intelligence
- Consumer
website: https://fiberfinder.ai/
---

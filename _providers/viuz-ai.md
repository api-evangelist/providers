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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Viuz provides AI‑driven social media content creation and scheduling tools. The API documentation is described on the storage page.
  name: Viuz API
  slug: viuz-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/viuz-ai/plans/viuz-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viuz-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/viuz-ai/conformance/viuz-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viuz-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/viuz-ai/llms/viuz-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viuz-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/viuz-ai/well-known/viuz-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viuz-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/viuz-ai/hosts/viuz-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viuz-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/viuz-ai/vendors/viuz-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viuz-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viuz.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://viuz.ai/support
- group: start
  title: ''
  type: SignUp
  url: https://viuz.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viuz.ai/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://viuz.ai/docs/storage
- group: company
  title: ''
  type: Blog
  url: https://viuz.ai/blog
- group: auth
  href: https://artifacts.apis.io/viuz-ai/security/viuz-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viuz-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viuz.ai/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host.
  evidence:
  - status: 404
    url: https://api.viuz.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Viuz provides AI‑driven social media content creation and scheduling tools for creators, businesses and professionals. The platform generates post ideas, captions, reels scripts, and content calendars, integrates with Instagram, TikTok, Threads, X and LinkedIn, and offers a 7‑day free trial before paid plans. It targets creators, real‑estate agents, coaches, restaurants, fitness, beauty, dentistry, nutrition, law, fashion, education, accounting, retail, aesthetics clinics, and food businesses.
image: https://viuz.ai/og/en
layout: provider
modified: '2026-11-28'
name: Viuz
nav: Providers
network: true
overview: 'Viuz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Social Media, Content Creation, Scheduling, and Marketing.


  Viuz''s developer surface includes support, signup flow, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Viuz Plans Pricing
  plan_count: 10
  slug: viuz-ai-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 22.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Viuz Domain Security
  slug: viuz-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: viuz-ai
tags:
- Artificial Intelligence
- Social Media
- Content Creation
- Scheduling
- Marketing
website: https://viuz.ai/
---

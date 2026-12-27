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
- description: API for Neopress AI website builder platform
  name: Neopress API
  slug: neopress-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/neopress-ai/plans/neopress-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neopress-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/neopress-ai/llms/neopress-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neopress-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/neopress-ai/hosts/neopress-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neopress-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/neopress-ai/vendors/neopress-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neopress-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.neopress.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.neopress.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://neopress.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://neopress.ai/docs
- group: company
  title: ''
  type: Blog
  url: https://neopress.ai/blog
- group: auth
  href: https://artifacts.apis.io/neopress-ai/security/neopress-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neopress-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neopress.ai/
coverage:
  checked: '2026-11-19'
  detail: Docs page https://neopress.ai/docs returns HTML but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://neopress.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Neopress, Inc. provides an AI‑powered website builder that enables businesses to create, publish, and grow SEO‑optimized sites without coding. Leveraging large language models, the platform offers chat‑driven page creation, multilingual support, built‑in analytics, and seamless integration with Supabase and Vercel infrastructure. It targets marketers, founders, and content teams seeking fast, searchable, and scalable web presences.
image: https://pub-64fe6100d2294ad8b151a79d3b20bd94.r2.dev/sites/420/assets/420/metadata/og-image-1784257721934.png
layout: provider
modified: '2026-11-19'
name: Neopress, Inc.
nav: Providers
network: true
overview: 'Neopress, Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Website Builder, SEO, No-Code, and Software-as-a-Service.


  Neopress, Inc.''s developer surface includes pricing, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Neopress, Inc. Plans Pricing
  plan_count: 2
  slug: neopress-ai-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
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
  name: Neopress, Inc. Domain Security
  slug: neopress-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neopress-ai
tags:
- Artificial Intelligence
- Website Builder
- SEO
- No-Code
- Software-as-a-Service
website: https://neopress.ai/
---

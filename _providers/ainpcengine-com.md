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
- description: AINPCEngine offers a REST and WebSocket API for AI‑powered NPCs, documented at the developer portal.
  name: AINPCEngine API
  slug: ainpcengine-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ainpcengine-com/plans/ainpcengine-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ainpcengine-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ainpcengine-com/llms/ainpcengine-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ainpcengine-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ainpcengine-com/hosts/ainpcengine-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ainpcengine-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/ainpcengine-com/packages/ainpcengine-com-packages.yml
  title: ''
  type: SDKs
  url: packages/ainpcengine-com-packages.yml
- group: build
  href: https://artifacts.apis.io/ainpcengine-com/packages/ainpcengine-com-packages.yml
  title: ''
  type: Packages
  url: packages/ainpcengine-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ainpcengine.com/
- group: start
  title: ''
  type: Login
  url: https://ainpcengine.com/auth/login
- group: auth
  href: https://artifacts.apis.io/ainpcengine-com/security/ainpcengine-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ainpcengine-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ainpcengine.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ainpcengine.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://ainpcengine.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ainpcengine.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://ainpcengine.com/docs/quickstart.html
- group: commercial
  title: ''
  type: Pricing
  url: https://ainpcengine.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ainpcengine.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ainpcengine.com/privacy
- group: commercial
  href: https://artifacts.apis.io/ainpcengine-com/terms/ainpcengine-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ainpcengine-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ainpcengine-com/privacy/ainpcengine-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ainpcengine-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ainpcengine-com/eligibility/ainpcengine-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ainpcengine-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ainpcengine-com/ai-preferences/ainpcengine-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ainpcengine-com-ai-preferences.yml
coverage:
  checked: '2026-11-01'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://ainpcengine.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: AINPCEngine provides AI‑powered non‑player characters (NPCs) for game studios, offering persistent memory, dynamic personalities, and multi‑agent intelligence via a REST and WebSocket API. The platform supports Unity, Unreal, and Godot, delivering drop‑in integration, scalable pricing, and tools such as demos, documentation, and a developer portal. It aims to enhance game immersion with smarter, evolving characters while reducing development costs.
image: https://prodmedia.tyga.host/public/tyga.cloud/landing/ainpcengine.com/ainpcengine-og-image.jpg
layout: provider
modified: '2026-11-01'
name: AINPCEngine
nav: Providers
network: true
overview: 'AINPCEngine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Gaming, and NPC.


  AINPCEngine''s developer surface includes documentation, API reference, getting-started guide, pricing, and 16 more developer resources.'
plans:
- name: AINPCEngine Plans Pricing
  plan_count: 6
  slug: ainpcengine-com-plans-pricing
random_paper: 37
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 31.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.3
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ainpcengine-com/ainpcengine-com-2026-12-08T092220.png
security:
- kind: domain-security
  name: AINPCEngine Domain Security
  slug: ainpcengine-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ainpcengine-com
tags:
- Company
- Artificial Intelligence
- Gaming
- NPC
website: https://ainpcengine.com/
---

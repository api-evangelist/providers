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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/natlex-it/llms/natlex-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/natlex-it-llms.txt
- group: other
  href: https://artifacts.apis.io/natlex-it/hosts/natlex-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/natlex-it-hosts.yml
- group: other
  href: https://artifacts.apis.io/natlex-it/vendors/natlex-it-vendors.yml
  title: ''
  type: Vendors
  url: vendors/natlex-it-vendors.yml
- group: auth
  href: https://artifacts.apis.io/natlex-it/security/natlex-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/natlex-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://natlex.it/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://natlex.ai/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://natlex.ai/terms.html
coverage:
  checked: '2026-11-19'
  detail: No public API documentation or machine‑readable contract was found; attempts to fetch common OpenAPI endpoints returned 403.
  evidence:
  - status: 403
    url: https://natlex.it/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: Natlex IT is an independent AI product studio that designs and develops AI‑powered applications such as PlateIQ, Noda, Stellara, and EduShooter. It combines cutting‑edge machine learning with user‑focused design to solve real‑world problems in nutrition, safety, education, and more. The company operates globally (excluding Russia) and offers its services via mobile apps on iOS and Android, emphasizing data privacy and compliance with its published privacy policy.
image: https://natlex.ai/og-image.png
layout: provider
modified: '2026-11-19'
name: Natlex IT
nav: Providers
network: true
overview: Natlex IT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Applications, Nutrition App, Voice recorder, Astrology app, and Educational game.
random_paper: 38
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.95
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Natlex IT Domain Security
  slug: natlex-it-domain-security
  summary_line: TLSv1.3
slug: natlex-it
tags:
- AI Applications
- Nutrition App
- Voice recorder
- Astrology app
- Educational game
- Product Studio
- Mobile App
- B2B AI services
website: https://natlex.it/
---

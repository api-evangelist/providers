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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/lootmogul/llms/lootmogul-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lootmogul-llms.txt
- group: other
  href: https://artifacts.apis.io/lootmogul/hosts/lootmogul-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lootmogul-hosts.yml
- group: other
  href: https://artifacts.apis.io/lootmogul/vendors/lootmogul-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lootmogul-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lootmogul.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lootmogul.com/privacy-policy.html
- group: company
  title: ''
  type: Newsroom
  url: https://lootmogul.com/newsroom
- group: auth
  href: https://artifacts.apis.io/lootmogul/security/lootmogul-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lootmogul-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lootmogul.com/
coverage:
  checked: '2026-12-06'
  detail: LootMogul provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://lootmogul.com/
  reason: no-developer-program
  state: none
created: '2026-12-06'
description: LootMogul is a B2B sports partnership platform that connects agencies, brands, teams, leagues, and athletes to create sponsorship briefs and licensed athlete campaigns. It offers a white‑label fan‑club solution, commercial opportunities, and AI‑enhanced content moderation, with human representatives approving all uses. Operated by NextGenTM, Inc., LootMogul manages athlete relationships, ensures rights clearance, and provides a marketplace for sports marketing collaborations.
image: https://lootmogul.com/__l5e/assets-v1/5aecd8b5-05eb-43b2-89c3-3746190d3dcf/lootmogul-home-share-20261206.jpg
layout: provider
modified: '2026-12-06'
name: LootMogul
nav: Providers
network: true
overview: LootMogul is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Sponsorship, B2B, and Artificial Intelligence.
random_paper: 34
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.03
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
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lootmogul/lootmogul-2026-12-08T225321.png
security:
- kind: domain-security
  name: LootMogul Domain Security
  slug: lootmogul-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lootmogul
tags:
- Company
- Sports
- Sponsorship
- B2B
- Artificial Intelligence
website: https://lootmogul.com/
---

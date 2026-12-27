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
- description: Quizlar provides an AI‑powered, voice‑first study platform with endpoints for creating study plans, decks, and voice grading.
  name: Quizlar API
  slug: quizlar-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/quizlar-app/plans/quizlar-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quizlar-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/quizlar-app/llms/quizlar-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quizlar-app-llms.txt
- group: other
  href: https://artifacts.apis.io/quizlar-app/hosts/quizlar-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quizlar-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/quizlar-app/vendors/quizlar-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quizlar-app-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://quizlar.app/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://quizlar.app/changelog
- group: auth
  href: https://artifacts.apis.io/quizlar-app/security/quizlar-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quizlar-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quizlar.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quizlar.app/privacy
created: '2026-11-22'
description: Quizlar is an AI‑powered, voice‑first study platform that lets users create personalized quiz cards from YouTube videos, TikTok clips, PDFs, and other study materials. The service uses the FSRS spaced‑repetition algorithm and hands‑free voice interaction to help learners retain information across 60+ languages. Users can study while commuting, exercising, or multitasking, with AI‑generated explanations and real‑time grading. Quizlar emphasizes data security with encryption in transit and at rest, and offers features like SSO/SAML for teams and compliance‑training modules.
image: https://quizlar.app/og-image.png
layout: provider
modified: '2026-11-22'
name: Quizlar
nav: Providers
network: true
overview: 'Quizlar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Artificial Intelligence, Voice, Study, and Productivity.


  Quizlar''s developer surface includes pricing, changelog, and 7 more developer resources.'
plans:
- name: Quizlar Plans Pricing
  plan_count: 8
  slug: quizlar-app-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.44
      facet: regulatory
      mean: 18.4
      score: 2.1
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quizlar Domain Security
  slug: quizlar-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quizlar-app
tags:
- Education
- Artificial Intelligence
- Voice
- Study
- Productivity
website: https://quizlar.app/
---

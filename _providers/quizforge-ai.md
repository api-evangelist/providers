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
api_count: 1
apis:
- description: QuizForge AI provides a certification preparation platform but does not expose a public developer API.
  name: QuizForge AI
  slug: quizforge-ai
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/quizforge-ai/llms/quizforge-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quizforge-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/quizforge-ai/hosts/quizforge-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quizforge-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/quizforge-ai/vendors/quizforge-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quizforge-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quizforge-ai/security/quizforge-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quizforge-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quizforge.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quizforge.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quizforge.ai/terms
created: '2026-11-22'
description: QuizForge provides an online platform offering certification practice tests and exam preparation resources. It delivers AI‑generated questions, detailed explanations, and customizable study tools to help learners build confidence and mastery across a wide range of professional certifications. The service emphasizes accuracy, transparency, and continuous improvement through reviewer‑verified content.
layout: provider
modified: '2026-11-22'
name: QuizForge
nav: Providers
network: true
overview: QuizForge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Certification, Artificial Intelligence, Practice Tests, and Learning.
random_paper: 35
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 18.4
      score: 10.0
      weight: 0.15
    base: 9.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.21
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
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
  name: QuizForge Domain Security
  slug: quizforge-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quizforge-ai
tags:
- Education
- Certification
- Artificial Intelligence
- Practice Tests
- Learning
website: https://quizforge.ai/
---

---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is forthcoming; the provider currently offers no public machine‑readable contract.
  name: NoBrainner API
  slug: nobrainner-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/nobrainner-xyz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/nobrainner-xyz/plans/nobrainner-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nobrainner-xyz-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nobrainner-xyz/llms/nobrainner-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nobrainner-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/nobrainner-xyz/well-known/nobrainner-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nobrainner-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/nobrainner-xyz/hosts/nobrainner-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nobrainner-xyz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/nobrainner-xyz/security/nobrainner-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nobrainner-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nobrainner.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://nobrainner.xyz/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://nobrainner.xyz/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://nobrainner.xyz/help
- group: operate
  title: ''
  type: Contact
  url: https://nobrainner.xyz/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nobrainner.xyz/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nobrainner.xyz/terms
- group: agent
  title: ''
  type: MCP
  url: https://nobrainner.xyz/mcp
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://nobrainner.xyz/api/mcp
  - status: 401
    url: https://app.nobrainner.xyz/api/mcp
  - status: 200
    url: https://nobrainner.xyz/
  reason: partner-login
  state: gated
created: '2026-11-19'
description: NoBrainner provides an AI‑powered flashcard platform that combines video practice, spaced repetition, and automatic import from popular tools like Anki and Quizlet. Users can study with real‑world YouTube clips, leverage the FSRS‑5 algorithm for optimal review scheduling, and track detailed learning statistics. The service offers free courses, league competitions, and integrates with AI assistants such as Claude and Gemini to generate flashcards. NoBrainner aims to make learning efficient and enjoyable for students, language learners, and lifelong educators.
layout: provider
modified: '2026-11-19'
name: NoBrainner
nav: Providers
network: true
overview: 'NoBrainner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Artificial Intelligence, Flashcards, Spaced Repetition, and Video Practice.


  NoBrainner''s developer surface includes documentation, pricing, and 12 more developer resources.'
plans:
- name: NoBrainner Plans Pricing
  plan_count: 2
  slug: nobrainner-xyz-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 18.4
      score: 13.1
      weight: 0.15
    base: 18.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NoBrainner Domain Security
  slug: nobrainner-xyz-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nobrainner-xyz
tags:
- Education
- Artificial Intelligence
- Flashcards
- Spaced Repetition
- Video Practice
- Language Learning
website: https://nobrainner.xyz/
---

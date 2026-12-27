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
- description: Create Anki-compatible flashcard decks programmatically.
  name: Flipnem Agent API
  slug: flipnem-agent-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/flipnem-com/plans/flipnem-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flipnem-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/flipnem-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/flipnem-com/changelog/flipnem-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flipnem-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/flipnem-com/conformance/flipnem-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flipnem-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flipnem-com/llms/flipnem-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flipnem-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/flipnem-com/well-known/flipnem-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flipnem-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/flipnem-com/hosts/flipnem-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flipnem-com-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://flipnem.com/help/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://flipnem.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://flipnem.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/flipnem-com/security/flipnem-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flipnem-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flipnem.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://flipnem.com/#pricing
- group: company
  title: ''
  type: Blog
  url: https://flipnem.com/#blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@flipnem.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flipnem.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flipnem.com/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://flipnem.com/api/mcp
  - status: 200
    url: https://flipnem.com/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: Flipnem is a hosted, Anki‑compatible flashcard platform that uses the FSRS spaced‑repetition algorithm. Users can import and share decks, study on any device, and export their collections without installing any software. The service offers a free tier and paid plans, providing secure, isolated storage for each user’s data.
image: https://flipnem.com/og-image.png
layout: provider
modified: '2026-11-08'
name: Flipnem
nav: Providers
network: true
overview: 'Flipnem is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Flashcards, Spaced Repetition, Anki Compatible, and Software-as-a-Service.


  Flipnem''s developer surface includes changelog, getting-started guide, API reference, pricing, engineering blog, support, and 11 more developer resources.'
plans:
- name: Flipnem Plans Pricing
  plan_count: 2
  slug: flipnem-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 18.4
      score: 18.7
      weight: 0.15
    base: 22.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.16
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 23.7
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.2
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flipnem-com/flipnem-com-2026-12-08T205931.png
security:
- kind: domain-security
  name: Flipnem Domain Security
  slug: flipnem-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flipnem-com
tags:
- Education
- Flashcards
- Spaced Repetition
- Anki Compatible
- Software-as-a-Service
website: https://flipnem.com/
---

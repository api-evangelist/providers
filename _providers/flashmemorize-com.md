---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Flash is a spaced‑repetition flashcard platform powered by AI, allowing users to create, study, and import decks with images, audio, LaTeX, and cloze deletions. It offers a free tier with unlimited ca
  name: Flash
  slug: flash
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/flashmemorize-com/plans/flashmemorize-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flashmemorize-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/flashmemorize-com/security/flashmemorize-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/flashmemorize-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flashmemorize-com/authentication/flashmemorize-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flashmemorize-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/flashmemorize-com/llms/flashmemorize-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flashmemorize-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/flashmemorize-com/well-known/flashmemorize-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flashmemorize-com-security.txt
- group: agent
  href: https://artifacts.apis.io/flashmemorize-com/well-known/flashmemorize-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flashmemorize-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/flashmemorize-com/hosts/flashmemorize-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flashmemorize-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flashmemorize-com/vendors/flashmemorize-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flashmemorize-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://flashmemorize.com/login
- group: auth
  href: https://artifacts.apis.io/flashmemorize-com/security/flashmemorize-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flashmemorize-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flashmemorize-com/security/flashmemorize-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flashmemorize-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flashmemorize.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://flashmemorize.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flashmemorize.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flashmemorize.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://flashmemorize.com/support
coverage:
  checked: '2026-11-08'
  detail: Docs are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 404
    url: https://flashmemorize.com/openapi.json
  - status: 0
    url: https://api.flashmemorize.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Flash is a spaced‑repetition flashcard platform powered by AI, allowing users to create, study, and import decks with images, audio, LaTeX, and cloze deletions. It offers a free tier with unlimited cards and a Pro subscription for AI‑enhanced study, plus a self‑hosted open‑source option under AGPL‑3.0. The service integrates with Claude, ChatGPT, Grok, Mistral, and Gemini, targeting students, professionals, and niche fields like nursing.
image: https://flashmemorize.com/static/og.png?v=2
layout: provider
modified: '2026-11-08'
name: Flash
nav: Providers
network: true
overview: 'Flash is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Artificial Intelligence, Flashcards, Productivity, and Open Source.


  Flash''s developer surface includes authentication, pricing, support, and 13 more developer resources.'
plans:
- name: Flash Plans Pricing
  plan_count: 2
  slug: flashmemorize-com-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 18.4
      score: 25.5
      weight: 0.15
    base: 22.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.7
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Flash Authentication
  slug: flashmemorize-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Flash Domain Security
  slug: flashmemorize-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flash Vulnerability Disclosure
  slug: flashmemorize-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: flashmemorize-com
tags:
- Education
- Artificial Intelligence
- Flashcards
- Productivity
- Open Source
website: https://flashmemorize.com/
---

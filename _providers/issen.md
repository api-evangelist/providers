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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/issen/plans/issen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/issen-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/issen/llms/issen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/issen-llms.txt
- group: agent
  href: https://artifacts.apis.io/issen/well-known/issen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/issen-well-known.yml
- group: other
  href: https://artifacts.apis.io/issen/hosts/issen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/issen-hosts.yml
- group: other
  href: https://artifacts.apis.io/issen/vendors/issen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/issen-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.issen.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.issen.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.issen.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.issen.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.issen.com/
- group: auth
  href: https://artifacts.apis.io/issen/security/issen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/issen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://issen.com
coverage:
  checked: '2026-12-17'
  detail: Developer portal at https://dev.issen.com/ serves HTML rendered via JavaScript with no machine‑readable OpenAPI or other contract discovered.
  evidence:
  - status: 200
    url: https://dev.issen.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: ISSEN is an AI voice tutor for speaking practice in 59 languages, offering real‑time conversational practice with memory, instant corrections, and personalized curricula. Backed by Y Combinator, it serves over 1.6 million downloads across web, iOS and Android, helping users build confidence and fluency through immersive voice interactions and spaced‑repetition flashcards.
image: https://www.issen.com/assets/og/issen-og-1200x630.png
layout: provider
modified: '2026-12-17'
name: ISSEN
nav: Providers
network: true
overview: 'ISSEN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Language Learning, Voice Tutor, Education, and Mobile.


  ISSEN''s developer surface includes pricing, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: ISSEN Plans Pricing
  plan_count: 4
  slug: issen-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 18.4
      score: 9.5
      weight: 0.15
    base: 18.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ISSEN Domain Security
  slug: issen-domain-security
  summary_line: TLSv1.3 · DMARC
slug: issen
tags:
- Artificial Intelligence
- Language Learning
- Voice Tutor
- Education
- Mobile
website: https://issen.com
---

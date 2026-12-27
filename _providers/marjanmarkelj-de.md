---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Marjan Markelj Agentic Access
  operation_count: 1
  slug: marjanmarkelj-de-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public read‑only API providing company information without an API key. No pricing, bookings or private data. Rate‑limited to 240 requests per minute.
  name: SAXSOC öffentliche Auskunft
  slug: saxsoc-ffentliche-auskunft
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/marjanmarkelj-de/agentic-access/marjanmarkelj-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marjanmarkelj-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/marjanmarkelj-de/rules/marjanmarkelj-de-rules.yml
  title: ''
  type: Spectral
  url: rules/marjanmarkelj-de-rules.yml
- group: design
  href: https://artifacts.apis.io/marjanmarkelj-de/conformance/marjanmarkelj-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marjanmarkelj-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marjanmarkelj-de/llms/marjanmarkelj-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marjanmarkelj-de-llms.txt
- group: other
  href: https://artifacts.apis.io/marjanmarkelj-de/a2a/marjanmarkelj-de-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/marjanmarkelj-de-a2a.yml
- group: agent
  href: https://artifacts.apis.io/marjanmarkelj-de/well-known/marjanmarkelj-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marjanmarkelj-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/marjanmarkelj-de/hosts/marjanmarkelj-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marjanmarkelj-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/marjanmarkelj-de/vendors/marjanmarkelj-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marjanmarkelj-de-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://marjanmarkelj.de/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://marjanmarkelj.de/ki-dokumentation/
- group: auth
  href: https://artifacts.apis.io/marjanmarkelj-de/security/marjanmarkelj-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marjanmarkelj-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marjanmarkelj.de/
- group: docs
  title: ''
  type: Documentation
  url: https://marjanmarkelj.de/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://marjanmarkelj.de/pricing.md
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marjanmarkelj.de/datenschutz/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marjanmarkelj.de/impressum/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://marjanmarkelj.de/.well-known/agent-skills/index.json
created: '2026-11-17'
description: Marjan Markelj offers online saxophone coaching for adults, providing structured programs, live group sessions, and personalized feedback. With over 20 years of saxophone experience and more than a decade of coaching, the service helps beginners and advanced players achieve their musical goals through a clear system and supportive community.
image: https://marjanmarkelj.de/wp-content/uploads/2026/03/lp-coach-marjan-markelj-saxophon-portrait-683x1024.webp
layout: provider
modified: '2026-11-17'
name: Marjan Markelj
nav: Providers
network: true
overview: 'Marjan Markelj is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Coaching, Saxophone, Online Education, and Adult Learning.


  The Marjan Markelj catalog on APIs.io includes 1 Spectral governance ruleset.


  Marjan Markelj''s developer surface includes engineering blog, API reference, documentation, pricing, and 13 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 65
  extends:
  - spectral:oas
  name: Marjan Markelj API Rules
  rule_count: 24
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 1
  slug: marjanmarkelj-de-rules
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 18.4
      score: 19.8
      weight: 0.15
    base: 20.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.86
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marjanmarkelj-de/marjanmarkelj-de-2026-12-08T230121.png
security:
- kind: authentication
  name: Marjan Markelj Authentication
  slug: marjanmarkelj-de-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Marjan Markelj Domain Security
  slug: marjanmarkelj-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marjanmarkelj-de
tags:
- Music
- Coaching
- Saxophone
- Online Education
- Adult Learning
website: https://marjanmarkelj.de/
---

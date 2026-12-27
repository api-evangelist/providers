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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Talkfirst provides AI‑powered language practice APIs as documented in the Guides section. No machine‑readable contract was found.
  name: Talkfirst API
  slug: talkfirst-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/talkfirst-io/llms/talkfirst-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talkfirst-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/talkfirst-io/well-known/talkfirst-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/talkfirst-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/talkfirst-io/hosts/talkfirst-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/talkfirst-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/talkfirst-io/vendors/talkfirst-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/talkfirst-io-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.talkfirst.io/privacy?lang=en
- group: docs
  title: ''
  type: Documentation
  url: https://talkfirst.io/guides/
- group: auth
  href: https://artifacts.apis.io/talkfirst-io/security/talkfirst-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talkfirst-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talkfirst.io/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be discovered despite public documentation pages.
  evidence:
  - status: 200
    url: https://talkfirst.io/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Talkfirst provides AI‑powered spoken‑language practice for English, Polish, Lithuanian, Czech, German and Spanish. Users converse with an AI partner in the browser, Telegram bot, Android app or MCP connector, receiving real‑time feedback on pronunciation, pauses and mistakes, plus flashcards and spaced‑repetition. The service also offers mock oral exams for residency permits, supporting multiple languages and translation of explanations.
image: https://talkfirst.io/img/og-en.png
layout: provider
modified: '2026-11-26'
name: Talkfirst
nav: Providers
network: true
overview: 'Talkfirst is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Language Learning, Artificial Intelligence, Voice Practice, Education, and Speech Recognition.


  Talkfirst''s developer surface includes documentation and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 9.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Talkfirst Domain Security
  slug: talkfirst-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: talkfirst-io
tags:
- Language Learning
- Artificial Intelligence
- Voice Practice
- Education
- Speech Recognition
website: https://talkfirst.io/
---

---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Manage voice agents, calls, transcripts, tests and chat via the EvaSay platform.
  name: EvaSay Voice API
  slug: evasay-voice-api
artifact_total: 5
asyncapis:
- description: ''
  name: Evasay Com Webhooks
  slug: evasay-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/evasay-com/plans/evasay-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evasay-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/evasay-com/asyncapi/evasay-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/evasay-com-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/evasay-com/changelog/evasay-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/evasay-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/evasay-com/authentication/evasay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evasay-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/evasay-com/conformance/evasay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evasay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/evasay-com/llms/evasay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evasay-com-llms.txt
- group: other
  href: https://artifacts.apis.io/evasay-com/hosts/evasay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evasay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/evasay-com/vendors/evasay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evasay-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evasay.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://evasay.com/status
- group: start
  title: ''
  type: SignUp
  url: https://evasay.com/sign-up?callbackUrl=%2Fdashboard
- group: auth
  title: ''
  type: Security
  url: https://evasay.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evasay.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://evasay.com/docs/call-forwarding
- group: docs
  title: ''
  type: APIReference
  url: https://evasay.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/evasay-com/security/evasay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evasay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evasay.com
- group: docs
  title: ''
  type: Documentation
  url: https://evasay.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://evasay.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://evasay.com/blog
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://evasay.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: EvaSay provides AI voice agents, phone call handling, transcription, testing, and chat capabilities via its Voice API. The platform enables developers to integrate multimodal AI sales and support agents across text, voice in 32 languages, and live video avatars, with usage‑based credits and subscription pricing. It is built on the same agents and credit system as the EvaSay web dashboard, offering robust APIs for managing agents, calls, transcripts, and tests.
image: https://evasay.com/og-image.png
layout: provider
modified: '2026-12-06'
name: EvaSay
nav: Providers
network: true
overview: 'EvaSay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Voice, Communications, Multi-Modal, and Software-as-a-Service.


  The EvaSay catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  EvaSay''s developer surface includes changelog, authentication, signup flow, getting-started guide, API reference, documentation, pricing, and 13 more developer resources.'
plans:
- name: EvaSay Plans Pricing
  plan_count: 5
  slug: evasay-com-plans-pricing
random_paper: 13
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.86
      facet: regulatory
      mean: 17.9
      score: 23.6
      weight: 0.15
    base: 44.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.06
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 41.9
    discoverability: 73.2
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EvaSay Authentication
  slug: evasay-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EvaSay Domain Security
  slug: evasay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evasay-com
tags:
- Artificial Intelligence
- Voice
- Communications
- Multi-Modal
- Software-as-a-Service
website: https://evasay.com
---

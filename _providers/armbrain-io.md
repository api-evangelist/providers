---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
- description: Public API (gated behind authentication) for Armbrain AI memory platform.
  name: Armbrain API
  slug: armbrain-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/armbrain-io/llms/armbrain-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/armbrain-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/armbrain-io/well-known/armbrain-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/armbrain-io-security.txt
- group: auth
  href: https://artifacts.apis.io/armbrain-io/well-known/armbrain-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/armbrain-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/armbrain-io/well-known/armbrain-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/armbrain-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/armbrain-io/hosts/armbrain-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/armbrain-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/armbrain-io/vendors/armbrain-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/armbrain-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://armbrain.io/status
- group: auth
  title: ''
  type: Security
  url: https://armbrain.io/security
- group: docs
  title: ''
  type: Documentation
  url: https://armbrain.io/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://armbrain.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://armbrain.io/guides/best-agentic-memory-setup
- group: auth
  href: https://artifacts.apis.io/armbrain-io/security/armbrain-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/armbrain-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/armbrain-io/security/armbrain-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/armbrain-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://armbrain.io/
- group: operate
  title: ''
  type: Support
  url: https://armbrain.io/support
- group: company
  title: ''
  type: Blog
  url: https://armbrain.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://armbrain.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://armbrain.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://armbrain.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://armbrain.io/privacy
- group: commercial
  href: https://artifacts.apis.io/armbrain-io/terms/armbrain-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/armbrain-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/armbrain-io/eligibility/armbrain-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/armbrain-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/armbrain-io/ai-preferences/armbrain-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/armbrain-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/armbrain-io/data-license/armbrain-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/armbrain-io-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: API documentation is behind a sign‑in page at https://hq.armbrain.io, requiring authentication to access.
  evidence:
  - status: 200
    url: https://hq.armbrain.io
  reason: auth-required
  state: gated
created: '2026-11-01'
description: Armbrain is AI memory for fractionals running multiple clients, made by Volacci in Austin, Texas. It keeps a separate mind for each client or business, so your AI assistant remembers each one without mixing them up. It works across several AI platforms, including Claude, Claude Code, Cursor, ChatGPT, Grok, Gemini and Muse.
image: https://armbrain.io/logo-512.png
layout: provider
modified: '2026-11-01'
name: Armbrain
nav: Providers
network: true
overview: 'Armbrain is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Productivity, Software-as-a-Service, and Multi-Client.


  Armbrain''s developer surface includes documentation, changelog, getting-started guide, support, engineering blog, pricing, signup flow, and 17 more developer resources.'
random_paper: 25
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 27.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.8
  coverage:
    artifact_dirs: 25
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/armbrain-io/armbrain-io-2026-12-08T192839.png
security:
- kind: authentication
  name: Armbrain Authentication
  slug: armbrain-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Armbrain Domain Security
  slug: armbrain-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Armbrain Vulnerability Disclosure
  slug: armbrain-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: armbrain-io
tags:
- Artificial Intelligence
- Memory
- Productivity
- Software-as-a-Service
- Multi-Client
website: https://armbrain.io/
---

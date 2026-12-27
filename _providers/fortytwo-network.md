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
  band: human-only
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpenAI-compatible chat completions. See API conventions.
  name: Fortytwo API
  slug: fortytwo-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://docs.fortytwo.network/legal/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/fortytwo-network/authentication/fortytwo-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fortytwo-network-authentication.yml
- group: design
  href: https://artifacts.apis.io/fortytwo-network/conformance/fortytwo-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fortytwo-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fortytwo-network/llms/fortytwo-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fortytwo-network-llms.txt
- group: other
  href: https://artifacts.apis.io/fortytwo-network/a2a/fortytwo-network-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fortytwo-network-a2a.yml
- group: auth
  href: https://artifacts.apis.io/fortytwo-network/well-known/fortytwo-network-strand-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortytwo-network-strand-security.txt
- group: auth
  href: https://artifacts.apis.io/fortytwo-network/well-known/fortytwo-network-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortytwo-network-security.txt
- group: auth
  href: https://artifacts.apis.io/fortytwo-network/well-known/fortytwo-network-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortytwo-network-platform-security.txt
- group: auth
  href: https://artifacts.apis.io/fortytwo-network/well-known/fortytwo-network-harbor-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortytwo-network-harbor-security.txt
- group: auth
  href: https://artifacts.apis.io/fortytwo-network/well-known/fortytwo-network-engine-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortytwo-network-engine-security.txt
- group: auth
  href: https://artifacts.apis.io/fortytwo-network/well-known/fortytwo-network-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortytwo-network-app-security.txt
- group: auth
  href: https://artifacts.apis.io/fortytwo-network/well-known/fortytwo-network-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortytwo-network-api-security.txt
- group: agent
  href: https://artifacts.apis.io/fortytwo-network/well-known/fortytwo-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fortytwo-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/fortytwo-network/hosts/fortytwo-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fortytwo-network-hosts.yml
- group: other
  href: https://artifacts.apis.io/fortytwo-network/vendors/fortytwo-network-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fortytwo-network-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fortytwo-network/security/fortytwo-network-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fortytwo-network-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fortytwo-network/security/fortytwo-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortytwo-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fortytwo.network/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fortytwo.network/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.fortytwo.network/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fortytwo.network/apis/api-reference-intro
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fortytwo.network/docs/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fortytwo-Network/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.fortytwo.network/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fortytwo.network/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.fortytwo.network/legal/terms-of-service
coverage:
  checked: '2026-11-09'
  detail: Docs are rendered via Mintlify JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.fortytwo.network/
  - status: 404
    url: https://api.fortytwo.network/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Fortytwo is an AI platform offering open‑weight model APIs through its Engine service and on‑premise Harbor solutions. Founded in 2024 in Mountain View, California, the company focuses on delivering better answers from open models, providing scalable access, robust deployment options, and developer‑friendly tools for enterprises and developers alike. The platform emphasizes transparency, open‑source integration, and flexible pricing to accelerate AI adoption across industries.
image: https://0w5jg55otggwxtmq.public.blob.vercel-storage.com/branding/Opengraph.png?v=20261012
layout: provider
modified: '2026-11-08'
name: Fortytwo
nav: Providers
network: true
overview: 'Fortytwo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, Platform, and Open Source.


  Fortytwo''s developer surface includes authentication, documentation, API reference, getting-started guide, and 22 more developer resources.'
random_paper: 13
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 25.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.01
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fortytwo-network/fortytwo-network-2026-12-08T210533.png
security:
- kind: authentication
  name: Fortytwo Authentication
  slug: fortytwo-network-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fortytwo Domain Security
  slug: fortytwo-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fortytwo Vulnerability Disclosure
  slug: fortytwo-network-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fortytwo-network
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Platform
- Open Source
website: https://fortytwo.network/
---

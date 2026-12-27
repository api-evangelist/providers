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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Noddle Board service
  name: Noddle Board API
  slug: noddle-board-api
- description: API for Noddle Draw service
  name: Noddle Draw API
  slug: noddle-draw-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/noddle-dev/mcp/noddle-dev-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/noddle-dev-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/noddle-dev/conformance/noddle-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/noddle-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/noddle-dev/llms/noddle-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/noddle-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/noddle-dev/hosts/noddle-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/noddle-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noddle.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noddle.dev/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://board.noddle.dev/api/v1/docs
- group: auth
  href: https://artifacts.apis.io/noddle-dev/security/noddle-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noddle-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noddle.dev/
- group: commercial
  href: https://artifacts.apis.io/noddle-dev/terms/noddle-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/noddle-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/noddle-dev/privacy/noddle-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/noddle-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/noddle-dev/eligibility/noddle-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/noddle-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/noddle-dev/ai-preferences/noddle-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/noddle-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/noddle-dev/data-license/noddle-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/noddle-dev-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://board.noddle.dev/openapi.json
  - status: null
    url: https://draw.noddle.dev/openapi.json
  - status: 401
    url: https://board.noddle.dev/mcp
  - status: 200
    url: https://noddle.dev/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: Noddle.dev is a developer-focused platform that provides tools and APIs for building, testing, and deploying modern web applications. It offers a suite of services including API management, real-time data synchronization, and comprehensive documentation to streamline the development workflow. The company emphasizes ease of integration, robust security, and scalable infrastructure, catering to startups and enterprises alike. Through its developer portal, Noddle.dev delivers interactive tutorials, SDKs, and community support, fostering rapid innovation and efficient product delivery.
image: https://noddle.dev/og-board-v2.jpg
layout: provider
modified: '2026-10-30'
name: noddle-dev
nav: Providers
network: true
overview: 'noddle-dev is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Platform, API Management, Web Development, and Cloud Services.


  noddle-dev''s developer surface includes API reference and 13 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 15.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.36
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/noddle-dev/noddle-dev-2026-11-03T140242.png
security:
- kind: domain-security
  name: noddle-dev Domain Security
  slug: noddle-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: noddle-dev
tags:
- Company
- Developer Platform
- API Management
- Web Development
- Cloud Services
website: https://noddle.dev/
---

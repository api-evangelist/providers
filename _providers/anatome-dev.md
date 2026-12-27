---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Anatome — Muscle Group Image Generator API providing SVG rendering of muscle groups and exercise data.
  name: Anatome Muscle Group Image Generator API
  slug: anatome-muscle-group-image-generator-api
- description: Unified human-body API platform offering exercise, anatomy, food, recipes, workouts, nutrition, AI, and more.
  name: Anatome Unified Human-Body Platform API
  slug: anatome-unified-human-body-platform-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/anatome-dev/rate-limits/anatome-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/anatome-dev-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/anatome-dev/vocabulary/anatome-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/anatome-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/anatome-dev/errors/anatome-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/anatome-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/anatome-dev/conformance/anatome-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anatome-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/anatome-dev/llms/anatome-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/anatome-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/anatome-dev/mcp/anatome-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anatome-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/anatome-dev/well-known/anatome-dev-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/anatome-dev-platform-security.txt
- group: agent
  href: https://artifacts.apis.io/anatome-dev/well-known/anatome-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anatome-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/anatome-dev/hosts/anatome-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anatome-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/anatome-dev/vendors/anatome-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anatome-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anatome.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://anatome.dev/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anatome.dev/privacy
- group: auth
  href: https://artifacts.apis.io/anatome-dev/security/anatome-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anatome-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anatome.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://wiki.anatome.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://wiki.anatome.dev/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://wiki.anatome.dev/docs/getting-started
- group: commercial
  href: https://artifacts.apis.io/anatome-dev/terms/anatome-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anatome-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anatome-dev/privacy/anatome-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anatome-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anatome-dev/eligibility/anatome-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anatome-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/anatome-dev/ai-preferences/anatome-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/anatome-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/anatome-dev/data-license/anatome-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anatome-dev-data-license.yml
created: '2026-11-01'
description: Anatome provides a free AI agent for workout and nutrition tracking without registration. Users can log exercises, meals, and view muscle diagrams and barcode food search. The service integrates with ChatGPT and Claude via a simple URL endpoint, allowing AI assistants to record health data. It offers over 800 exercises, an extensive nutrition database, and visual aids, all hosted at anatome.dev. This platform emphasizes privacy, keyless access, and AI‑enhanced health logging.
image: https://anatome.dev/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at anatome.dev.
  name: Anatome MCP Server
  slug: anatome-dev-mcp-yml
modified: '2026-11-01'
name: Anatome
nav: Providers
network: true
overview: 'Anatome is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Nutrition, Artificial Intelligence, Health, and Workout Tracking.


  Anatome''s developer surface includes support, documentation, API reference, getting-started guide, and 19 more developer resources.'
plans:
- name: Anatome Plans Pricing
  plan_count: 0
  slug: anatome-dev-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Anatome Rate Limits
  slug: anatome-dev-rate-limits
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 12.1
      score: 19.3
      weight: 0.15
    base: 22.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.26
  coverage:
    artifact_dirs: 25
    catalog_earned: 46.3
    catalog_earned_first_party: 8.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/anatome-dev/anatome-dev-2026-12-08T192211.png
security:
- kind: authentication
  name: Anatome Authentication
  slug: anatome-dev-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Anatome Domain Security
  slug: anatome-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: anatome-dev
tags:
- Fitness
- Nutrition
- Artificial Intelligence
- Health
- Workout Tracking
website: https://anatome.dev/
---

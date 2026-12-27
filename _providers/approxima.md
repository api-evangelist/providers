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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/approxima/security/approxima-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/approxima-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://approxima.ai
- group: start
  title: ''
  type: Login
  url: https://approxima.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://approxima.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://approxima.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/approxima/terms/approxima-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/approxima-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/approxima/privacy/approxima-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/approxima-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/approxima/eligibility/approxima-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/approxima-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/approxima/ai-preferences/approxima-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/approxima-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/approxima/data-license/approxima-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/approxima-data-license.yml
created: '2026-07-17'
description: 'Approxima is a Y Combinator (Winter 2026) startup building AI agents that test every pull request. Approxima plugs into your CI/CD pipeline and runs autonomous agents on each PR: the agents build your application in an isolated sandbox, exercise it in a real browser, and report exactly what is broken, with screenshots. The company positions itself as a trust layer for AI-assisted software development, letting engineering teams catch regressions and validate fixes end to end before code merges to production. As of this profile Approxima operates a marketing site and private login at approxima.ai and does not yet publish a public API, developer documentation, or an OpenAPI definition; this repo captures its identity and domain-security posture pending a public API surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/approxima.png
layout: provider
modified: '2026-07-17'
name: Approxima
nav: Providers
network: true
overview: Approxima is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software Development, AI Agents, Testing, and QA.
random_paper: 17
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/approxima/approxima-2026-07-25T200845.png
security:
- kind: domain-security
  name: Approxima Domain Security
  slug: approxima-domain-security
  summary_line: TLSv1.3 · DMARC
slug: approxima
tags:
- Company
- Software Development
- AI Agents
- Testing
- QA
- CI/CD
- Pull Request
- Developer Tools
- Y Combinator
website: https://approxima.ai
---

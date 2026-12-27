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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public REST API providing job feed data, statistics and company information. Open endpoints are unauthenticated; authenticated endpoints require a Pro Publisher API key.
  name: YubHub API
  slug: yubhub-api-2
- baseURL: https://api.yubhub.co
  baseurl_source: declared
  description: 'YubHub API as documented publicly: 57 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: YubHub API
  slug: yubhub-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/yubhub/rules/yubhub-rules.yml
  title: ''
  type: Spectral
  url: rules/yubhub-rules.yml
- group: design
  href: https://artifacts.apis.io/yubhub/vocabulary/yubhub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yubhub-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/yubhub/conformance/yubhub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yubhub-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/yubhub/plans/yubhub-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yubhub-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/yubhub/authentication/yubhub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yubhub-authentication.yml
- group: agent
  href: https://artifacts.apis.io/yubhub/llms/yubhub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yubhub-llms.txt
- group: agent
  href: https://artifacts.apis.io/yubhub/well-known/yubhub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yubhub-well-known.yml
- group: other
  href: https://artifacts.apis.io/yubhub/hosts/yubhub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yubhub-hosts.yml
- group: other
  href: https://artifacts.apis.io/yubhub/vendors/yubhub-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yubhub-vendors.yml
- group: build
  href: https://artifacts.apis.io/yubhub/packages/yubhub-packages.yml
  title: ''
  type: SDKs
  url: packages/yubhub-packages.yml
- group: build
  href: https://artifacts.apis.io/yubhub/packages/yubhub-packages.yml
  title: ''
  type: Packages
  url: packages/yubhub-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://yubhub.co/jobs/graduate/security/
- group: start
  title: ''
  type: Login
  url: https://yubhub.co/sign-in/
- group: other
  title: ''
  type: Leadership
  url: https://yubhub.co/jobs/skill/leadership/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.yubhub.co.…
- group: auth
  href: https://artifacts.apis.io/yubhub/security/yubhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yubhub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yubhub.co
- group: docs
  title: ''
  type: Documentation
  url: https://yubhub.co/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://yubhub.co/developers/api-reference/
- group: commercial
  title: ''
  type: Pricing
  url: https://yubhub.co/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yubhub.co/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yubhub.co/privacy/
- group: commercial
  href: https://artifacts.apis.io/yubhub/terms/yubhub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yubhub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yubhub/privacy/yubhub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yubhub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yubhub/eligibility/yubhub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yubhub-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/yubhub/ai-preferences/yubhub-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/yubhub-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/yubhub/data-license/yubhub-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yubhub-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://yubhub.co/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-27'
  detail: API reference pages return 404 for OpenAPI spec URLs and no machine‑readable contract is available.
  evidence:
  - status: 404
    url: https://api.yubhub.co/openapi.json
  - status: 404
    url: https://api.yubhub.co/swagger.json
  - status: 404
    url: https://yubhub.co/developers/api-reference/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: YubHub is a UK‑based job feed platform operated by Houtini Ltd. It aggregates live job listings from employer career pages, enriches them with salary, location and skill data, and provides access via a public REST API (open endpoints) and a paid MCP API for advanced feeds. The service supports XML and JSON formats and offers developer tools for integration into hiring pipelines and AI assistants.
image: https://yubhub.co/images/yubhub-solution.png
layout: provider
modified: '2026-10-27'
name: YubHub
nav: Providers
network: true
overview: 'YubHub is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Job Feed, Recruiting, United Kingdom, and Data Enrichment.


  The YubHub catalog on APIs.io includes 1 Spectral governance ruleset.


  YubHub''s developer surface includes authentication, documentation, API reference, pricing, and 24 more developer resources.'
plans:
- name: YubHub Plans Pricing
  plan_count: 4
  slug: yubhub-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: YubHub API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: yubhub-rules
score:
  band: developing
  composite: 40.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 39.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.79
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 45.8
    discoverability: 76.8
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yubhub/yubhub-2026-11-03T150400.png
security:
- kind: authentication
  name: YubHub Authentication
  slug: yubhub-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: YubHub Domain Security
  slug: yubhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yubhub
tags:
- Job Feed
- Recruiting
- United Kingdom
- Data Enrichment
website: https://yubhub.co
---

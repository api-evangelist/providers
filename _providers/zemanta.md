---
access_model:
  confidence: high
  label: Sales-gated
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://dev.zemanta.com/one/api/
  - https://intercom.help/outbrain_dsp/en/articles/8225692-zemanta-api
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Teads DSP REST Campaign Management API, formerly the Zemanta One API. It lets Teads DSP clients programmatically create and manage accounts, campaigns, budgets, campaign goals, ad groups, ad group
  name: Teads DSP API (Zemanta One)
  slug: teads-dsp-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/zemanta/security/zemanta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zemanta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zemanta.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vault.pactsafe.io/s/9ac72792-c7df-4d0d-832d-0ca873f73a64/legal.html#terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.outbrain.com/privacy/privacy-policy-outbrain-dsp/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zemanta.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.zemanta.com/one/api/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.zemanta.com/one/api/
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/outbrain_dsp/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zemanta
- group: start
  title: ''
  type: Login
  url: https://one.zemanta.com/
- group: auth
  href: https://artifacts.apis.io/zemanta/authentication/zemanta-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zemanta-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zemanta/scopes/zemanta-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zemanta-scopes.yml
- group: operate
  href: https://artifacts.apis.io/zemanta/rate-limits/zemanta-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zemanta-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/zemanta/errors/zemanta-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zemanta-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zemanta/conventions/zemanta-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zemanta-conventions.yml
- group: design
  href: https://artifacts.apis.io/zemanta/data-model/zemanta-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zemanta-data-model.yml
- group: design
  href: https://artifacts.apis.io/zemanta/lifecycle/zemanta-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zemanta-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zemanta/conformance/zemanta-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zemanta-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/zemanta/plans/zemanta-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zemanta-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/zemanta/packages/zemanta-packages.yml
  title: ''
  type: Packages
  url: packages/zemanta-packages.yml
- group: agent
  href: https://artifacts.apis.io/zemanta/llms/zemanta-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zemanta-llms.txt
- group: auth
  href: https://artifacts.apis.io/zemanta/well-known/zemanta-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zemanta-security.txt
- group: auth
  href: https://artifacts.apis.io/zemanta/security/zemanta-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zemanta-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zemanta/security/zemanta-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zemanta-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/zemanta/terms/zemanta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zemanta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zemanta/eligibility/zemanta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zemanta-eligibility.yml
created: '2026-07-17'
description: Zemanta is a native advertising and content-recommendation technology company founded in 2007 (Ljubljana, Slovenia and New York), best known for Zemanta One, a self-serve programmatic demand-side platform (DSP) for native advertising. Outbrain acquired Zemanta in 2017 and the DSP now trades as Teads DSP. The product line survived both the acquisition and the rebrand, and its API is live — the Teads DSP REST Campaign Management API, the former Zemanta One API, is still served from Zemanta-owned hosts, with the API endpoint at https://oneapi.zemanta.com/rest/v1 and a complete public reference at https://dev.zemanta.com/one/api/. The API covers accounts, credits, campaigns, budgets, goals, ad groups, ads, creatives, video assets, bid modifiers, measurement services, conversion definitions, audiences, publisher groups, deals, keyword lists, reporting and real-time statistics. Authentication is two-legged OAuth 2.0 client credentials; access is granted through a sales relationship
  rather than self-service sign-up. The console host one.zemanta.com 301-redirects every path to the matching path on dsp.outbrain.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zemanta.png
layout: provider
modified: '2026-08-12'
name: Zemanta
nav: Providers
network: true
overview: 'Zemanta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Native Advertising, Programmatic, and DSP.


  Zemanta''s developer surface includes documentation, API reference, support, authentication, and 22 more developer resources.'
plans:
- name: Zemanta Plans Pricing
  plan_count: 0
  slug: zemanta-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Zemanta Rate Limits
  slug: zemanta-rate-limits
scopes:
- name: Zemanta Scopes
  scope_count: 2
  slug: zemanta-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 25.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.65
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 29.6
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zemanta/zemanta-2026-09-02T171553.png
security:
- kind: authentication
  name: Zemanta Authentication
  slug: zemanta-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zemanta Domain Security
  slug: zemanta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zemanta Vulnerability Disclosure
  slug: zemanta-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: zemanta
tags:
- Company
- Advertising
- Native Advertising
- Programmatic
- DSP
- AdTech
- Content Recommendation
- Marketing
- Campaign Management
- Media Buying
website: https://zemanta.com
---

---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
api_count: 2
apis:
- description: The PebblePost JavaScript tag is the provider's public client-side integration surface. Brands drop a script on their site that populates a window._pp array with a Brand ID (brid) and Brand Customer I
  name: PebblePost JavaScript Tag
  slug: pebblepost-javascript-tag
- description: 'A live but publicly undocumented platform API surface behind the PebblePost PDM Manager application. Two hosts respond: api.pebblepost.com (an Express service that answers GET /health with {"status":"'
  name: PebblePost Platform API
  slug: pebblepost-platform-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/pebblepost/security/pebblepost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pebblepost-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pebblepost.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pebblepost.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pebblepost.com/collection/1-getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.pebblepost.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pebblepost.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.pebblepost.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PebblePost
- group: start
  title: ''
  type: Login
  url: https://pdm.pebblepost.com/#/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pebblepost.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pebblepost.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/pebblepost/llms/pebblepost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pebblepost-llms.txt
- group: design
  href: https://artifacts.apis.io/pebblepost/components/pebblepost-components.yml
  title: ''
  type: Components
  url: components/pebblepost-components.yml
- group: auth
  href: https://artifacts.apis.io/pebblepost/authentication/pebblepost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pebblepost-authentication.yml
- group: design
  href: https://artifacts.apis.io/pebblepost/errors/pebblepost-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pebblepost-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pebblepost/conformance/pebblepost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pebblepost-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.pebblepost.com/
- group: auth
  href: https://artifacts.apis.io/pebblepost/security/pebblepost-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pebblepost-trust-center.yml
- group: build
  href: https://artifacts.apis.io/pebblepost/packages/pebblepost-packages.yml
  title: ''
  type: Packages
  url: packages/pebblepost-packages.yml
- group: commercial
  href: https://artifacts.apis.io/pebblepost/plans/pebblepost-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pebblepost-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pebblepost/rate-limits/pebblepost-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pebblepost-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/pebblepost/lifecycle/pebblepost-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pebblepost-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pebblepost/conventions/pebblepost-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pebblepost-conventions.yml
- group: design
  href: https://artifacts.apis.io/pebblepost/vocabulary/pebblepost-metrics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pebblepost-metrics-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/pebblepost/terms/pebblepost-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pebblepost-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pebblepost/privacy/pebblepost-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pebblepost-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pebblepost/compliance/pebblepost-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pebblepost-compliance.yml
- group: other
  href: https://artifacts.apis.io/pebblepost/eligibility/pebblepost-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pebblepost-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pebblepost/data-license/pebblepost-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pebblepost-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: PebblePost runs live API hosts but publishes no developer program at all — api.pbbl.co is an AWS API Gateway that answers every path, including /openapi.json, with HTTP 403 "Missing Authentication Token", and the only public docs site (docs.pebblepost.com, a Help Scout help center) covers dashboard reporting and creative specs, still telling integrators in 2026 to email a Shopify API key and password to "your PebblePost Account Manager" — three years after PebblePost announced a Shopify public app that was supposed to end exactly that practice.
  evidence:
  - status: 403
    url: https://api.pbbl.co/openapi.json
  - status: 404
    url: https://api.pebblepost.com/openapi.json
  - status: 200
    url: https://api.pebblepost.com/health
  - status: 404
    url: https://api.pebblepost.com/graphql
  - status: 200
    url: https://docs.pebblepost.com/article/36-connect-pebblepost-to-shopify
  - status: 404
    url: https://www.pebblepost.com/.well-known/agent-card.json
  - status: 404
    url: https://www.pebblepost.com/pricing/
  - status: 404
    url: https://apps.shopify.com/pebblepost
  reason: sales-gate
  state: gated
created: '2026-08-04'
description: PebblePost is a New York-based commerce marketing platform that pioneered Programmatic Direct Mail (PDM) and now also operates a Performance CTV product. Its Performance Marketing Engine turns first-party website intent signals, household identity and transaction data — surfaced through the PebblePost Graph — into targeted physical mail and connected-TV campaigns for retail and direct-to-consumer brands, with conversion measurement reported through a Performance Dashboard. Brands integrate by installing the PebblePost JavaScript tag (a window._pp client-side collector served from cdn.pbbl.co) and by syncing commerce data through connectors such as Shopify. Live API hosts run at api.pebblepost.com and api.pbbl.co, but PebblePost publishes no public developer portal, API reference, OpenAPI definition or self-serve API keys — API access is arranged through a PebblePost account team.
image: https://www.pebblepost.com/wp-content/themes/pebblepost/assets/static/img/logo.svg
layout: provider
modified: '2026-08-12'
name: PebblePost
nav: Providers
network: true
overview: 'PebblePost is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Advertising, Direct Mail, and Connected TV.


  PebblePost''s developer surface includes documentation, getting-started guide, support, engineering blog, authentication, and 24 more developer resources.'
plans:
- name: PebblePost Plans Pricing
  plan_count: 0
  slug: pebblepost-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: PebblePost Rate Limits
  slug: pebblepost-rate-limits
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 30.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.84
  coverage:
    artifact_dirs: 23
    catalog_earned: 42.0
    catalog_earned_first_party: 5.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 52.1
    contract_governance: 33.3
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 31.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa-cpra
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pebblepost/pebblepost-2026-09-02T150929.png
security:
- kind: authentication
  name: PebblePost Authentication
  slug: pebblepost-authentication
  summary_line: account-issued-identifier/out-of-band-credential-exchange/interactive-login · 5 schemes
- kind: domain-security
  name: PebblePost Domain Security
  slug: pebblepost-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: PebblePost Trust Center
  slug: pebblepost-trust-center
  summary_line: SOC 2
slug: pebblepost
tags:
- Company
- Marketing
- Advertising
- Direct Mail
- Connected TV
- Retail
- Commerce
- Identity
- Analytics
website: https://www.pebblepost.com/
---

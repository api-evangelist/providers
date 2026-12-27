---
access_model:
  confidence: high
  label: Partner Only
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.tapad.com
  - https://tapestry.tapad.com/tapestry/1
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
- description: The Tapestry Web API is Tapad's cross-device identity and audience endpoint. A client sends a GET request carrying a Tapad-issued partner id plus one or more device or user identifiers, and Tapad reso
  name: Tapad Tapestry Web API
  slug: tapad-tapestry-web-api
- description: Tapad's app install and in-app event tracking beacon, documented in the company's own open-source mobile SDKs as the RESOURCE_URL for the event-tracking module. A client sends a GET request with a Tap
  name: Tapad Event Tracking API
  slug: tapad-event-tracking-api
artifact_total: 6
common:
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Tapad/tapestry-android-sdk/blob/master/LICENSE
- group: company
  title: ''
  type: Website
  url: https://www.tapad.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tapad.com/global-privacy-notice
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tapad
- group: auth
  href: https://artifacts.apis.io/tapad/security/tapad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tapad-domain-security.yml
- group: build
  href: https://artifacts.apis.io/tapad/packages/tapad-packages.yml
  title: ''
  type: Packages
  url: packages/tapad-packages.yml
- group: build
  href: https://artifacts.apis.io/tapad/packages/tapad-packages.yml
  title: ''
  type: SDKs
  url: packages/tapad-packages.yml
- group: auth
  href: https://artifacts.apis.io/tapad/authentication/tapad-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tapad-authentication.yml
- group: design
  href: https://artifacts.apis.io/tapad/conventions/tapad-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tapad-conventions.yml
- group: design
  href: https://artifacts.apis.io/tapad/errors/tapad-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tapad-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tapad/lifecycle/tapad-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tapad-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tapad/conformance/tapad-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tapad-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/tapad/plans/tapad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tapad-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tapad/rate-limits/tapad-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tapad-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/tapad/llms/tapad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tapad-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tapad/terms/tapad-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tapad-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tapad/privacy/tapad-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tapad-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/tapad/data-license/tapad-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tapad-data-license.yml
created: '2026-07-17'
description: Tapad is a digital identity and cross-device graph technology company, founded in 2010 and headquartered in New York City. Its flagship product, the Tapad Graph, is a probabilistic device graph that lets marketers, agencies, and platforms recognize a brand's customer or related household across the many devices they use, powering programmatic targeting, media measurement, attribution, and personalization. Tapad was acquired by the Norwegian telecom Telenor in 2016 and then by the credit-and-data company Experian in 2020, and by 2026 its product and company pages redirect into Experian's Consumer Sync marketing suite while docs.tapad.com redirects to Experian's client-only Marketing Knowledge Base. Tapad runs no public developer program — no portal, no OpenAPI, no pricing and no self-service signup — but it does still operate two live first-party HTTP endpoints, the Tapestry Web API and an event tracking beacon, both requiring a partner id that only Tapad can issue, and it published
  four open-source mobile SDKs that it has since archived as unmaintained. It was added to the API Evangelist network as a portfolio company of Battery Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tapad.png
layout: provider
modified: '2026-08-12'
name: TapAd
nav: Providers
network: true
overview: 'TapAd is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Identity, and Cross-Device.


  TapAd''s developer surface includes authentication and 17 more developer resources.'
plans:
- name: TapAd Plans Pricing
  plan_count: 0
  slug: tapad-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: TapAd Rate Limits
  slug: tapad-rate-limits
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 15.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.46
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.5
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tapad/tapad-2026-09-02T162528.png
security:
- kind: authentication
  name: TapAd Authentication
  slug: tapad-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: TapAd Domain Security
  slug: tapad-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tapad
tags:
- Company
- Advertising
- AdTech
- Identity
- Cross-Device
- Device Graph
- Marketing
- Data
- Attribution
- Audiences
- Identity Resolution
website: https://www.tapad.com
---

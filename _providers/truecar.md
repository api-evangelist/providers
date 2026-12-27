---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/truecar/security/truecar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truecar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.truecar.com/
- group: company
  title: ''
  type: Blog
  url: https://www.truecar.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.truecar.com/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TrueCar
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truecar.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truecar.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.truecar.com/contact-us/
- group: agent
  href: https://artifacts.apis.io/truecar/llms/truecar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truecar-llms.txt
- group: build
  href: https://artifacts.apis.io/truecar/packages/truecar-packages.yml
  title: ''
  type: Packages
  url: packages/truecar-packages.yml
- group: commercial
  href: https://artifacts.apis.io/truecar/plans/truecar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/truecar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/truecar/rate-limits/truecar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truecar-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/truecar/lifecycle/truecar-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/truecar-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/truecar/terms/truecar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/truecar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/truecar/privacy/truecar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/truecar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/truecar/eligibility/truecar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/truecar-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/truecar/data-license/truecar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/truecar-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: developer.truecar.com and docs.truecar.com resolve only to TrueCar's wildcard CloudFront origin and answer a bare 404, and no TrueCar host serves an OpenAPI, GraphQL SDL, WSDL, MCP manifest or any /.well-known document - TrueCar ships an end-user car-buying marketplace, and its only integration surface is bespoke dealer/DMS wiring arranged privately through dealerportal.truecar.com.
  evidence:
  - status: 404
    url: https://developer.truecar.com/
  - status: 404
    url: https://api.truecar.com/openapi.json
  - status: 404
    url: https://www.truecar.com/.well-known/api-catalog
  - status: 0
    url: https://status.truecar.com/
  reason: no-developer-program
  state: none
created: '2026-08-30'
description: TrueCar is a Santa Monica, California based online automotive marketplace that connects car buyers with a nationwide network of certified dealers, publishing upfront, transparent pricing on new and used vehicles alongside what other buyers in the same area actually paid. The company operates truecar.com, the TrueCar+ end-to-end digital retail experience, a sell-your-car / instant cash offer service, and white-label car-buying programs for affinity partners such as credit unions, insurers and large employers. Founded in 2005 by Scott Painter, TrueCar traded on NASDAQ as TRUE until January 2026, when Fair Holdings, Inc. - led by Painter, with PenFed Credit Union, Zurich North America, AutoNation and Atlantic Coast Automotive - completed a $227 million take-private acquisition. TrueCar publishes no public developer program, API reference, or machine-readable contract; its dealer, DMS and OEM integrations are arranged privately through the dealer portal under commercial agreement.
image: https://tcblogprod.wpengine.com/wp-content/themes/truecar/img/TrueCar-black.png
layout: provider
modified: '2026-08-30'
name: TrueCar
nav: Providers
network: true
overview: 'TrueCar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Marketplace, Car Buying, and Vehicle Pricing.


  TrueCar''s developer surface includes engineering blog, support, and 15 more developer resources.'
plans:
- name: TrueCar Plans Pricing
  plan_count: 0
  slug: truecar-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: TrueCar Rate Limits
  slug: truecar-rate-limits
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.86
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TrueCar Domain Security
  slug: truecar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: truecar
tags:
- Company
- Automotive
- Marketplace
- Car Buying
- Vehicle Pricing
- Dealers
- Consumer
- E-Commerce
website: https://www.truecar.com/
---

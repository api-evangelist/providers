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
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/afficiency/security/afficiency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/afficiency-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.afficiency.com/
- group: build
  title: ''
  type: Integration
  url: https://www.afficiency.com/how-afficiency-can-work-for-you/
- group: operate
  title: ''
  type: Support
  url: https://www.afficiency.com/customer-support/
- group: operate
  title: ''
  type: FAQ
  url: https://www.afficiency.com/frequently-asked-questions/
- group: company
  title: ''
  type: News
  url: https://www.afficiency.com/press-room/
- group: company
  title: ''
  type: About
  url: https://www.afficiency.com/meet-the-team/
- group: company
  title: ''
  type: Careers
  url: https://www.afficiency.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.afficiency.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.afficiency.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.afficiency.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/afficiency
- group: design
  href: https://artifacts.apis.io/afficiency/conformance/afficiency-conformance.yml
  title: ''
  type: Conformance
  url: conformance/afficiency-conformance.yml
- group: auth
  href: https://artifacts.apis.io/afficiency/conformance/afficiency-conformance.yml
  title: ''
  type: Compliance
  url: conformance/afficiency-conformance.yml
- group: other
  href: https://artifacts.apis.io/afficiency/well-known/afficiency-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/afficiency-robots.txt
- group: agent
  href: https://artifacts.apis.io/afficiency/llms/afficiency-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/afficiency-llms.txt
- group: commercial
  href: https://artifacts.apis.io/afficiency/plans/afficiency-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/afficiency-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/afficiency/rate-limits/afficiency-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/afficiency-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/afficiency/packages/afficiency-packages.yml
  title: ''
  type: Packages
  url: packages/afficiency-packages.yml
- group: commercial
  href: https://artifacts.apis.io/afficiency/terms/afficiency-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/afficiency-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/afficiency/privacy/afficiency-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/afficiency-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/afficiency/data-license/afficiency-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/afficiency-data-license.yml
coverage:
  checked: '2026-09-12'
  detail: Afficiency markets a "robust RESTful API suite" for quote-to-policy-issue but points every documentation request at support.afficiency.com, a HubSpot customer portal that returns HTTP 404 to anonymous clients on its own root, while api.afficiency.com sits behind Cloudflare with an origin that never answers (HTTP 522) — so the contract exists only for signed customers and the only public route to it is the Book a Demo form.
  evidence:
  - status: 404
    url: https://support.afficiency.com/
  - status: 522
    url: https://api.afficiency.com/openapi.json
  - status: 200
    url: https://www.afficiency.com/embedded-insurance/
  - status: 404
    url: https://www.afficiency.com/.well-known/api-catalog
  - status: 404
    url: https://www.afficiency.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-09-12'
description: Afficiency is a New York-based insurtech that designs, digitally underwrites and issues life insurance products on behalf of carrier and reinsurance partners, and distributes them through a 100% digital, API-first platform. Its product suite spans level term, final expense whole life, participating whole life, indexed universal life and annual renewable term, all issued without a medical exam and with instant underwriting decisions in a single session. Partners integrate through one of three models — a hosted white-label storefront, a direct REST API integration covering the full quote-to-policy-issue journey, or a hybrid of the two — which lets agencies, P&C agents, financial advisors, worksite and affinity channels and embedded fintech partners offer life insurance inside their own customer journeys. Afficiency states it is SOC 2 Type II certified. Its REST API suite is marketed publicly, but the reference and any machine-readable contract are reachable only through the customer
  support portal or a sales conversation.
image: https://www.afficiency.com/images/logos/globalLogo.svg
layout: provider
modified: '2026-09-12'
name: Afficiency
nav: Providers
network: true
overview: 'Afficiency is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurance, Life Insurance, Insurtech, and Embedded Insurance.


  Afficiency''s developer surface includes support, FAQ, product news, and 19 more developer resources.'
plans:
- name: Afficiency Plans Pricing
  plan_count: 0
  slug: afficiency-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Afficiency Rate Limits
  slug: afficiency-rate-limits
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 16.6
      score: 16.0
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.83
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: glba
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/afficiency/afficiency-2026-10-11T093020.png
security:
- kind: domain-security
  name: Afficiency Domain Security
  slug: afficiency-domain-security
  summary_line: TLSv1.3 · DMARC
slug: afficiency
tags:
- Company
- Insurance
- Life Insurance
- Insurtech
- Embedded Insurance
- Underwriting
- Financial Services
- Policy Administration
website: https://www.afficiency.com/
---

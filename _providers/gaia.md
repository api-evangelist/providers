---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/gaia/security/gaia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gaia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gaiafamily.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gaiafamily.com/en-us/get-ivf
- group: start
  title: ''
  type: SignUp
  url: https://www.gaiafamily.com/en-us/sign-up
- group: operate
  title: ''
  type: Support
  url: https://www.gaiafamily.com/en-us/about/contact
- group: company
  title: ''
  type: Blog
  url: https://www.gaiafamily.com/en-us/learn
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gaiafamily.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gaiafamily.com/en-us/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/gaia/terms/gaia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gaia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gaia/privacy/gaia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gaia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gaia/eligibility/gaia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gaia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gaia/ai-preferences/gaia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gaia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/gaia/data-license/gaia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/gaia-data-license.yml
created: '2026-07-17'
description: Gaia (Gaia Family) is a value-based family-building company that makes fertility treatment financially accessible. Founded by Nader AlSalim after his own multi-year IVF journey, Gaia replaces unpredictable cycle-by-cycle IVF billing with fixed-price, all-inclusive plans and monthly payments, backed by a protection model that offers more tries — or money back — if treatment does not succeed. It partners with 180+ fertility clinics across the US and UK, covering IVF, egg freezing, embryo transfer, hormone and lab testing, and fertility navigation, and also offers fertility benefits to employers. This profile is a company lead (no public API surface) maintained in the API Evangelist network.
image: https://cdn.prod.website-files.com/632597fb56727572e9051b36/63559d7763bfed4c25518e48_Gaia_Logo_Dark-grey_RGB.svg
layout: provider
modified: '2026-07-19'
name: Gaia
nav: Providers
network: true
overview: 'Gaia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Fertility, IVF, and Fintech.


  Gaia''s developer surface includes pricing, signup flow, support, engineering blog, and 9 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gaia/gaia-2026-07-25T215352.png
security:
- kind: domain-security
  name: Gaia Domain Security
  slug: gaia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gaia
tags:
- Company
- Health Tech
- Fertility
- IVF
- Fintech
- Family Planning
- Reproductive Health
- Femtech
- Insurance
website: https://www.gaiafamily.com/
---

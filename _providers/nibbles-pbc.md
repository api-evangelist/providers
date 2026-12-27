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
api_count: 1
apis:
- description: API reference for Nibbles PBC (no machine‑readable spec discovered).
  name: Nibbles API
  slug: nibbles-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://nibbles.com/blog/
- group: auth
  href: https://artifacts.apis.io/nibbles-pbc/security/nibbles-pbc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nibbles-pbc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nibbles.com
- group: company
  title: ''
  type: About
  url: https://nibbles.com/about-us/
- group: start
  title: ''
  type: SignUp
  url: https://nibbles.com/q/signup
- group: start
  title: ''
  type: Login
  url: https://nibbles.com/q/signin
- group: operate
  title: ''
  type: Support
  url: https://support.nibbles.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nibbles.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nibbles.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/nibbles-pbc/terms/nibbles-pbc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nibbles-pbc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nibbles-pbc/privacy/nibbles-pbc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nibbles-pbc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nibbles-pbc/eligibility/nibbles-pbc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nibbles-pbc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nibbles-pbc/ai-preferences/nibbles-pbc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nibbles-pbc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nibbles-pbc/data-license/nibbles-pbc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nibbles-pbc-data-license.yml
created: '2026-07-17'
description: Nibbles PBC is a public benefit company building consumer financial and insurance products that make pet ownership easier. Its flagship product is the Nibbles credit card, a Mastercard that bundles built-in pet insurance and pet- focused rewards for cardholders. The company operates a consumer web application and account portal at nibbles.com (formerly reached via the nibbl.es short domain) covering sign-up, sign-in, card management, insurance policies, and rewards. Nibbles PBC was surfaced as a portfolio company of 500 Global and added to the API Evangelist network. As of this enrichment pass the company publishes no developer API, SDK, OpenAPI specification, or developer portal; its public surface is a consumer product site, help center, and legal agreements. This profile therefore captures verified company identity and domain-security posture only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nibbles-pbc.png
layout: provider
modified: '2026-10-06'
name: Nibbles PBC
nav: Providers
network: true
overview: 'Nibbles PBC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pets, Insurance, Financial Services, and Credit Cards.


  Nibbles PBC''s developer surface includes engineering blog, signup flow, support, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.31
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.3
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
screenshot: https://apis.io/screenshots/nibbles-pbc/nibbles-pbc-2026-08-07T185244.png
security:
- kind: domain-security
  name: Nibbles PBC Domain Security
  slug: nibbles-pbc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nibbles-pbc
tags:
- Company
- Pets
- Insurance
- Financial Services
- Credit Cards
- Consumer
- Public Benefit Company
- Rewards
- Finance
- Pet Care
- PBC
website: https://nibbles.com
---

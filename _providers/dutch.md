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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.dutch.com
- group: company
  title: ''
  type: Blog
  url: https://www.dutch.com/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dutch.com/pages/membership-plans
- group: start
  title: ''
  type: SignUp
  url: https://www.dutch.com/account/register
- group: start
  title: ''
  type: Login
  url: https://www.dutch.com/account/login
- group: operate
  title: ''
  type: Support
  url: https://dutch-pet.zendesk.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dutch.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dutch.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/dutch/well-known/dutch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dutch-well-known.yml
- group: auth
  href: https://artifacts.apis.io/dutch/security/dutch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dutch-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dutch/llms/dutch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dutch-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dutch/terms/dutch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dutch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dutch/privacy/dutch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dutch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dutch/eligibility/dutch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dutch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dutch/ai-preferences/dutch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dutch-ai-preferences.yml
created: '2026-07-17'
description: Dutch (dutch.com) is a United States pet telemedicine service that gives dog and cat owners 24/7 access to licensed online veterinarians through a low-cost membership (from about $11/month), pairing virtual vet visits with free prescription delivery to most states. Founded to bring the direct-to-consumer telehealth model to pet care, Dutch is backed by Forerunner Ventures. The public presence is a consumer telehealth storefront hosted on Shopify; at the time of profiling no first-party public developer API, OpenAPI, or SDK surface was found. This API Evangelist profile captures the company's real, published web surface (identity, policies, account, support) and the live platform-level discovery documents exposed on the domain.
image: https://www.dutch.com/cdn/shop/files/dutch-virtual-care___2x_b1d89941-74c7-4227-8dc4-eb62479aa2d0_2460x1260.jpg
layout: provider
modified: '2026-07-18'
name: Dutch
nav: Providers
network: true
overview: 'Dutch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Veterinary.


  Dutch''s developer surface includes engineering blog, pricing, signup flow, support, and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 16.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dutch/dutch-2026-08-07T164615.png
security:
- kind: domain-security
  name: Dutch Domain Security
  slug: dutch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dutch
tags:
- Company
- Health
- Healthcare
- Telehealth
- Veterinary
- Pets
- Consumer
- Direct to Consumer
- Prescriptions
website: https://www.dutch.com
---

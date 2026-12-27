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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://fastwork.co
- group: company
  title: ''
  type: Blog
  url: https://blog.fastwork.co
- group: operate
  title: ''
  type: Support
  url: https://fastwork4276.zendesk.com/hc/th
- group: start
  title: ''
  type: SignUp
  url: https://fastwork.co/start-selling
- group: commercial
  title: ''
  type: TermsOfService
  url: https://static.fastwork.co/contents/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://static.fastwork.co/contents/privacy
- group: auth
  href: https://artifacts.apis.io/fastwork/security/fastwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastwork-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fastwork/terms/fastwork-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fastwork-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fastwork/privacy/fastwork-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fastwork-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fastwork/eligibility/fastwork-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fastwork-eligibility.yml
created: '2026-07-17'
description: Fastwork is Thailand's leading freelance and services marketplace, connecting businesses and individuals with roughly 200,000 vetted service providers across about 300 categories — including design and graphics, web and app development, AI development and automation, marketing and advertising, writing and translation, photography and video, and lifestyle services. An escrow-based "Fastwork Guarantee" holds payment until work is delivered, protecting both buyers and freelancers. The platform serves individuals, SMEs, and enterprises with a dedicated business portal, and is expanding from Thailand into Indonesia and Vietnam. Fastwork is backed by 500 Global and Partech. No public developer API is currently published; this profile captures the company's public web surface and domain-security posture.
image: https://fastwork.co/static-v4/images/home/og-image-home-th.jpg
layout: provider
modified: '2026-07-19'
name: Fastwork
nav: Providers
network: true
overview: 'Fastwork is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freelance, Marketplace, Services, and Gig Economy.


  Fastwork''s developer surface includes engineering blog, support, signup flow, and 7 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 19.5
      score: 8.8
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - thailand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fastwork/fastwork-2026-07-25T214257.png
security:
- kind: domain-security
  name: Fastwork Domain Security
  slug: fastwork-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fastwork
tags:
- Company
- Freelance
- Marketplace
- Services
- Gig Economy
- Thailand
- Southeast Asia
- Escrow Payments
website: https://fastwork.co
---

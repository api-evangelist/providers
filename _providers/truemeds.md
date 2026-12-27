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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.truemeds.in/
- group: company
  title: ''
  type: Blog
  url: https://www.truemeds.in/blog
- group: operate
  title: ''
  type: Support
  url: https://www.truemeds.in/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truemeds.in/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truemeds.in/legal/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.truemeds.in/security
- group: auth
  href: https://artifacts.apis.io/truemeds/security/truemeds-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/truemeds-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/truemeds/security/truemeds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truemeds-domain-security.yml
created: '2026-07-17'
description: Truemeds is an India-based online pharmacy and digital healthcare platform operated by Intellihealth Solutions that lets consumers order branded and generic prescription and over-the-counter medicines for home delivery across India, typically positioned around savings on genuine medicines, free teleconsultation with doctors, and substitute-medicine recommendations. It runs a consumer web and mobile app experience (order medicines, upload prescriptions, health blog, help center) rather than a public developer API program; no public API documentation, developer portal, OpenAPI, or partner API surface was found during enrichment. Backed by Accel and other investors, it was added to the API Evangelist network as a company profile.
image: https://assets.truemeds.in/Images/website-assets/logo192.png
layout: provider
modified: '2026-07-21'
name: Truemeds
nav: Providers
network: true
overview: 'Truemeds is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Healthcare, Pharmacy, and Medicine.


  Truemeds'' developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 12.1
      score: 16.7
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.55
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/truemeds/truemeds-2026-09-02T164400.png
security:
- kind: domain-security
  name: Truemeds Domain Security
  slug: truemeds-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Truemeds Vulnerability Disclosure
  slug: truemeds-vulnerability-disclosure
  summary_line: no policy recorded
slug: truemeds
tags:
- Company
- Consumer
- Healthcare
- Pharmacy
- Medicine
- E-Commerce
- Telehealth
- India
website: https://www.truemeds.in/
---

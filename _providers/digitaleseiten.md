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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.digitaleseiten.de/blog/feed
- group: company
  title: ''
  type: Website
  url: https://www.digitaleseiten.de
- group: auth
  href: https://artifacts.apis.io/digitaleseiten/security/digitaleseiten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digitaleseiten-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.digitaleseiten.de/blog
- group: operate
  title: ''
  type: Support
  url: https://www.digitaleseiten.de/kontakt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.digitaleseiten.de/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digitaleseiten.de/datenschutz
- group: commercial
  href: https://artifacts.apis.io/digitaleseiten/terms/digitaleseiten-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/digitaleseiten-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/digitaleseiten/privacy/digitaleseiten-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digitaleseiten-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/digitaleseiten/eligibility/digitaleseiten-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/digitaleseiten-eligibility.yml
created: '2026-07-17'
description: Digitale Seiten is a German online marketing company that operates a network of 28+ industry-specific business directories for craftspeople and local service providers (for example Elektriker.org, Klempner.org, Maler.org and Dachdecker.org). The platform lets tradespeople create free business listings, distributes regional customer inquiries and job requests to registered companies as leads, improves their search-engine visibility, and provides review-collection tools. According to the company it lists 869,000+ registered businesses and has matched 765,000+ job assignments. It is a B2B directory and lead-generation service and does not publish a public developer API, documentation, or developer portal. Backed by Point Nine.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/digitaleseiten.png
layout: provider
modified: '2026-10-06'
name: digitaleseiten
nav: Providers
network: true
overview: 'digitaleseiten is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Directory, Lead Generation, Local Services, and Marketplace.


  digitaleseiten''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.77
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/digitaleseiten/digitaleseiten-2026-07-25T212022.png
security:
- kind: domain-security
  name: digitaleseiten Domain Security
  slug: digitaleseiten-domain-security
  summary_line: TLSv1.3 · DMARC
slug: digitaleseiten
tags:
- Company
- Business Directory
- Lead Generation
- Local Services
- Marketplace
- Home Services
- SEO
- Germany
website: https://www.digitaleseiten.de
---

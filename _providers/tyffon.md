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
- group: auth
  href: https://artifacts.apis.io/tyffon/security/tyffon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tyffon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tyffon.com/
- group: company
  title: ''
  type: Blog
  url: https://tyffon.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tyffon.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tyffon.com/privacy/
- group: agent
  href: https://artifacts.apis.io/tyffon/llms/tyffon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tyffon-llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Tyffon
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/tyffon
- group: commercial
  href: https://artifacts.apis.io/tyffon/terms/tyffon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tyffon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tyffon/privacy/tyffon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tyffon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tyffon/eligibility/tyffon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tyffon-eligibility.yml
created: '2026-07-17'
description: Tyffon Inc. is a Japanese immersive entertainment company that combines creativity and technology to deliver memorable XR experiences. The studio builds VR, AR, and mixed-reality attractions - including Corridor, Kaiju Haven VR, Floria, and Island Mirrorge MR - operates the Tyffonium attraction brand, licenses its XR content to entertainment venues across Japan, and released the GARA AR platform app. A Techstars portfolio company, Tyffon publishes no public developer portal or API surface as of July 2026.
image: https://tyffon.com/wp-content/themes/CorporateSite2021/wp-theme/images/favicon.png
layout: provider
modified: '2026-07-21'
name: Tyffon
nav: Providers
network: true
overview: 'Tyffon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Entertainment, Virtual Reality, Augmented Reality, and Mixed Reality.


  Tyffon''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.55
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 10.5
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
screenshot: https://apis.io/screenshots/tyffon/tyffon-2026-09-02T164651.png
security:
- kind: domain-security
  name: Tyffon Domain Security
  slug: tyffon-domain-security
  summary_line: TLSv1.3
slug: tyffon
tags:
- Company
- Entertainment
- Virtual Reality
- Augmented Reality
- Mixed Reality
- Gaming
- Japan
website: https://tyffon.com/
---

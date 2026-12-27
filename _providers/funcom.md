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
  type: Website
  url: https://www.funcom.com
- group: operate
  title: ''
  type: Support
  url: https://www.funcom.com/contacts/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.funcom.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.funcom.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/funcom/security/funcom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/funcom-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/funcom/terms/funcom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/funcom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/funcom/privacy/funcom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/funcom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/funcom/eligibility/funcom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/funcom-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/funcom/data-license/funcom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/funcom-data-license.yml
created: '2026-07-17'
description: 'Funcom is a Norwegian video-game developer and publisher founded in 1993, headquartered in Oslo with additional studios in Raleigh (North Carolina), Lisbon, and Bucharest. It is best known for online, open-world, and survival titles including Dune: Awakening, Conan Exiles, Age of Conan, and The Secret World / Secret World Legends, alongside published titles such as Metal: Hellsinger, Aloft, Dune: Spice Wars, and Mutant Year Zero. Funcom is majority-owned by Tencent. It was surfaced as a Northzone portfolio company and added to the API Evangelist network as a company profile; it does not currently publish a public developer API surface, so this profile captures company identity, legal/support links, and domain-security posture rather than API artifacts.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/funcom.png
layout: provider
modified: '2026-07-19'
name: Funcom
nav: Providers
network: true
overview: 'Funcom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Video Games, Game Developer, and Gaming.


  Funcom''s developer surface includes support and 8 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.73
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 10.7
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
screenshot: https://apis.io/screenshots/funcom/funcom-2026-07-25T215300.png
security:
- kind: domain-security
  name: Funcom Domain Security
  slug: funcom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: funcom
tags:
- Company
- Consumer
- Video Games
- Game Developer
- Gaming
- Entertainment
- MMO
- Norway
website: https://www.funcom.com
---

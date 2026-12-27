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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.fr.luko.eu
- group: operate
  title: ''
  type: Support
  url: https://www.fr.luko.eu/aide/
- group: company
  title: ''
  type: Blog
  url: https://www.fr.luko.eu/assurance-voyage/blog-voyage/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fr.luko.eu/cgu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fr.luko.eu/confidentialite-donnees/
- group: auth
  href: https://artifacts.apis.io/luko/well-known/luko-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/luko-security.txt
- group: agent
  href: https://artifacts.apis.io/luko/well-known/luko-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/luko-well-known.yml
- group: auth
  href: https://artifacts.apis.io/luko/security/luko-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/luko-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.fr.luko.eu/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/luko/security/luko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luko-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/luko/terms/luko-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/luko-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/luko/privacy/luko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/luko-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/luko/eligibility/luko-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/luko-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/luko/ai-preferences/luko-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/luko-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/luko/data-license/luko-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/luko-data-license.yml
created: '2026-07-17'
description: Luko is an online home, travel, and auto insurance provider founded in France in 2016 and now operating as Luko by Allianz Direct after its acquisition by the Allianz group. It sells rental, owner-occupied, non-occupant-owner (PNO), student, and co-housing home policies from around EUR 5 per month, plus travel and Eurofil-partnered auto cover, with sub-two-minute online subscription, instant attestations, digital claims declaration through a customer account portal, and 24/7 emergency support. Originally a VC-backed insurtech (Accel, Speedinvest), Luko today runs as a consumer insurance brand with no public developer API, SDK, or API documentation surface; this profile captures its verifiable security and identity footprint.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/luko.png
layout: provider
modified: '2026-07-20'
name: Luko
nav: Providers
network: true
overview: 'Luko is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Insurance, Insurtech, and Home Insurance.


  Luko''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 16.6
      score: 19.7
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.3
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/luko/luko-2026-07-25T225651.png
security:
- kind: domain-security
  name: Luko Domain Security
  slug: luko-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Luko Vulnerability Disclosure
  slug: luko-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: luko
tags:
- Company
- Consumer
- Insurance
- Insurtech
- Home Insurance
- Travel Insurance
- Auto Insurance
- France
- Allianz
website: https://www.fr.luko.eu
---

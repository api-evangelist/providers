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
  url: https://popsa.com
- group: operate
  title: ''
  type: Support
  url: https://support.popsa.com
- group: company
  title: ''
  type: Blog
  url: https://popsa.com/perspectives/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://popsa.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://popsa.com/terms/
- group: agent
  href: https://artifacts.apis.io/popsa/llms/popsa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/popsa-llms.txt
- group: agent
  href: https://artifacts.apis.io/popsa/well-known/popsa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/popsa-well-known.yml
- group: auth
  href: https://artifacts.apis.io/popsa/well-known/popsa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/popsa-security.txt
- group: auth
  href: https://artifacts.apis.io/popsa/security/popsa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/popsa-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/popsa/security/popsa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/popsa-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://popsa.com/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/popsa/terms/popsa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/popsa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/popsa/privacy/popsa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/popsa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/popsa/eligibility/popsa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/popsa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/popsa/ai-preferences/popsa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/popsa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/popsa/data-license/popsa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/popsa-data-license.yml
created: '2026-07-17'
description: Popsa is a UK-based, mobile-first photo printing company that uses AI to help customers create photo books, calendars, prints, tiles, boxes and ornaments in minutes. Founded in the UK and a certified B Corporation that offsets 100% of production and shipping carbon emissions, Popsa serves over 10 million customers and ships to more than 50 countries with localised storefronts across Europe, North America and Australia. Its differentiators are AI-powered automatic layouts, generative captions, facial recognition, print-quality scoring and dynamic colour themes, delivering an average five-minute creation time. Popsa was surfaced as a 500 Global portfolio company and added to the API Evangelist network. It publishes no public developer API, SDK or developer portal; this profile captures its public discovery surface (llms.txt, security.txt) and domain security posture instead.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/popsa.png
layout: provider
modified: '2026-07-20'
name: Popsa
nav: Providers
network: true
overview: 'Popsa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photo Printing, Consumer, Photo Books, and E-Commerce.


  Popsa''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.34
  coverage:
    artifact_dirs: 13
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
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/popsa/popsa-2026-09-02T151757.png
security:
- kind: domain-security
  name: Popsa Domain Security
  slug: popsa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Popsa Vulnerability Disclosure
  slug: popsa-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: popsa
tags:
- Company
- Photo Printing
- Consumer
- Photo Books
- E-Commerce
- Artificial Intelligence
- Mobile
- B Corporation
website: https://popsa.com
---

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
  url: https://9gag.com
- group: company
  title: ''
  type: Blog
  url: https://about.9gag.com/9gag-blog
- group: operate
  title: ''
  type: Support
  url: https://about.9gag.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.9gag.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.9gag.com/privacy
- group: auth
  href: https://artifacts.apis.io/9gag/well-known/9gag-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/9gag-security.txt
- group: agent
  href: https://artifacts.apis.io/9gag/well-known/9gag-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/9gag-well-known.yml
- group: auth
  href: https://artifacts.apis.io/9gag/security/9gag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/9gag-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/9gag/security/9gag-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/9gag-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://9gag.com/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/9gag/terms/9gag-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/9gag-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/9gag/privacy/9gag-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/9gag-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/9gag/eligibility/9gag-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/9gag-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/9gag/data-license/9gag-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/9gag-data-license.yml
created: '2026-07-17'
description: 9GAG is a Hong Kong-based global entertainment platform founded in 2008 with the mission to "make the world happier." It is one of the largest meme and user-generated humor communities on the internet, distributing funny images, GIFs, and videos across its website and iOS/Android apps to an audience of 150-200 million people and billions of monthly video views. 9GAG operates consumer-facing products (the 9GAG feed, 9GAG Pro subscription, and related community features) rather than a public developer API program; it was surfaced in the API Evangelist network as a venture-backed company (500 Global, Y Combinator, Freestyle Capital, True Ventures, First Round Capital, Greycroft) and has been enriched with its real public web, policy, and security surfaces. No official public API or developer portal is published as of this enrichment; the community libraries that exist are unofficial and reverse-engineered.
image: https://images-cdn.9gag.com/img/9gag-og.png
layout: provider
modified: '2026-07-17'
name: 9GAG
nav: Providers
network: true
overview: '9GAG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Entertainment, Social Media, Memes, and Content.


  9GAG''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/9gag/9gag-2026-07-25T181315.png
security:
- kind: domain-security
  name: 9GAG Domain Security
  slug: 9gag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: 9GAG Vulnerability Disclosure
  slug: 9gag-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: 9gag
tags:
- Company
- Entertainment
- Social Media
- Memes
- Content
- Media
- Community
- Mobile
website: https://9gag.com
---

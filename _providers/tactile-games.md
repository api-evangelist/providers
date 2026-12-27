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
  url: http://tactilegames.com
- group: company
  title: ''
  type: Blog
  url: https://tactilegames.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://tactilegames.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tactilegames.com/legal/tos.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tactilegames.com/legal/privacy.html
- group: auth
  href: https://artifacts.apis.io/tactile-games/security/tactile-games-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tactile-games-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tactile-games/terms/tactile-games-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tactile-games-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tactile-games/privacy/tactile-games-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tactile-games-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tactile-games/eligibility/tactile-games-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tactile-games-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tactile-games/ai-preferences/tactile-games-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tactile-games-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tactile-games/data-license/tactile-games-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tactile-games-data-license.yml
created: '2026-07-17'
description: 'Tactile Games is a Danish mobile game studio headquartered in Copenhagen, founded in 2014, that builds and publishes casual free-to-play puzzle titles for iOS and Android. Its portfolio includes Lily''s Garden, Penny & Flo, Makeover Match, the Cookie Cats series (Cookie Cats, Cookie Cats Pop, Cookie Cats Blast), and the Simon''s Cat games. Tactile is a portfolio company of Index Ventures. It is a consumer game publisher rather than an API producer: it exposes no public developer API, SDK, or developer portal, so this profile captures the company identity, public web properties, and domain-security posture surfaced by the enrichment pipeline.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tactile-games.png
layout: provider
modified: '2026-07-21'
name: Tactile Games
nav: Providers
network: true
overview: 'Tactile Games is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Entertainment, Games, Mobile, and Gaming.


  Tactile Games'' developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 11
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tactile-games/tactile-games-2026-10-11T130557.png
security:
- kind: domain-security
  name: Tactile Games Domain Security
  slug: tactile-games-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: tactile-games
tags:
- Company
- Entertainment
- Games
- Mobile
- Gaming
- Publishing
- Denmark
website: http://tactilegames.com
---

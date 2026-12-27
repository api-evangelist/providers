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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://88rising.com/blog/
- group: auth
  href: https://artifacts.apis.io/88rising/security/88rising-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/88rising-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://88rising.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://88rising.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://88rising.com/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/88rising
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/88rising/
- group: learn
  title: ''
  type: Youtube
  url: https://www.youtube.com/@88rising
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/88rising/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/88rising/
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/88rising
- group: commercial
  href: https://artifacts.apis.io/88rising/terms/88rising-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/88rising-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/88rising/privacy/88rising-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/88rising-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/88rising/eligibility/88rising-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/88rising-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/88rising/ai-preferences/88rising-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/88rising-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/88rising/data-license/88rising-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/88rising-data-license.yml
coverage:
  checked: '2026-08-06'
  detail: '88rising is a record label and mass media company, not a software vendor — the only publicly reachable API on any of its hosts is the undocumented Strapi v4 CMS backend at api.88rising.com/api that renders its own Angular website (five anonymous read endpoints: /cards, /footer, /privacy-policy, /terms-of-service, /findOneShopify), and every /openapi.json, /swagger.json, /documentation and /.well-known/ probe against that host returned a genuine JSON 404.'
  evidence:
  - status: 404
    url: https://api.88rising.com/openapi.json
  - status: 404
    url: https://api.88rising.com/documentation/v1.0.0/swagger.json
  - status: 404
    url: https://api.88rising.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/88rising
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: '88rising (stylized 88 with a rising arrow) is an American mass media company and record label founded in 2015 by Sean Miyashiro, headquartered in Los Angeles and New York with a division in Shanghai. It describes itself as a hybrid management, record label, video production and marketing company, and is known for building a global platform for Asian and Asian American artists including Rich Brian, NIKI, Joji and Keith Ape. Beyond recorded music it operates the Head in the Clouds festival franchise and the 88 Night Market live and commerce brand. It is a media and entertainment company rather than a software company: it publishes no developer program, no public API documentation and no machine-readable specifications.'
image: https://upload.wikimedia.org/wikipedia/commons/thumb/4/41/88rising_logo.svg/1200px-88rising_logo.svg.png
layout: provider
modified: '2026-10-06'
name: 88rising
nav: Providers
network: true
overview: '88rising is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Entertainment, Music, and Record Label.


  88rising''s developer surface includes engineering blog, YouTube channel, and 14 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/88rising/88rising-2026-10-11T134518.png
security:
- kind: domain-security
  name: 88rising Domain Security
  slug: 88rising-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 88rising
tags:
- Company
- Media
- Entertainment
- Music
- Record Label
- Live Events
- Content
- Marketing
website: https://88rising.com/
---

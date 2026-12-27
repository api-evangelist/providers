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
  url: https://webcomicsapp.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webcomicsapp.com/en/server/service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webcomicsapp.com/en/server/privacy
- group: operate
  title: ''
  type: Support
  url: https://webcomicsapp.com/en/contact
- group: auth
  href: https://artifacts.apis.io/webcomicsapp/security/webcomicsapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webcomicsapp-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/webcomicsapp/terms/webcomicsapp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/webcomicsapp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/webcomicsapp/privacy/webcomicsapp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/webcomicsapp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/webcomicsapp/eligibility/webcomicsapp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/webcomicsapp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/webcomicsapp/ai-preferences/webcomicsapp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/webcomicsapp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/webcomicsapp/data-license/webcomicsapp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/webcomicsapp-data-license.yml
created: '2026-07-17'
description: WebComics (webcomicsapp.com) is a digital comics reading platform for Asian serialized comics, offering a large free library of manhua, manhwa, and manga across genres such as fantasy, romance, action, drama, horror, and slice-of-life. Readers browse trending titles, daily picks, new arrivals, and recent updates on the web and through native iOS and Android apps, while creators publish work through a separate Contribution Studio. The company was surfaced as a portfolio company of the venture firm Qiming and added to the API Evangelist network for enrichment. As of this pass WebComics exposes no public developer API, OpenAPI specification, SDK, or webhook surface; it operates as a consumer content application, so this profile captures its public identity and domain-security posture rather than an API integration surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/webcomicsapp.png
layout: provider
modified: '2026-07-21'
name: WebComics
nav: Providers
network: true
overview: 'WebComics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Comics, Manga, Manhwa, and Manhua.


  WebComics'' developer surface includes support and 9 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.2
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
screenshot: https://apis.io/screenshots/webcomicsapp/webcomicsapp-2026-09-02T170528.png
security:
- kind: domain-security
  name: WebComics Domain Security
  slug: webcomicsapp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: webcomicsapp
tags:
- Company
- Comics
- Manga
- Manhwa
- Manhua
- Entertainment
- Reading
- Mobile App
website: https://webcomicsapp.com
---

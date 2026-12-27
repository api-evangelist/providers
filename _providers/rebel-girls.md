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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.rebelgirls.com
- group: company
  title: ''
  type: Blog
  url: https://www.rebelgirls.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.rebelgirls.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.rebelgirls.com/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rebelgirls.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/rebel-girls/security/rebel-girls-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rebel-girls-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/rebel-girls/well-known/rebel-girls-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rebel-girls-well-known.yml
- group: other
  href: https://artifacts.apis.io/rebel-girls/privacy/rebel-girls-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rebel-girls-privacy-policy.yml
created: '2026-07-17'
description: 'Rebel Girls is a global media and publishing brand that celebrates inspiring stories about girls and women, empowering young audiences through books, a podcast, a YouTube channel, apparel and accessories, activities, and the Rebel Girls Sport program. Surfaced as a portfolio company of 500 Global and added to the API Evangelist network for enrichment. As of this pass Rebel Girls publishes no developer, API, or well-known discovery surface: rebelgirls.com redirects to www.rebelgirls.com and every standard well-known endpoint returns 404, and there are no developer/api subdomains. This profile captures the company''s public identity and a live domain-security posture probe; it carries no API artifacts because there is no public API to describe.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rebel-girls.png
layout: provider
modified: '2026-07-21'
name: Rebel Girls
nav: Providers
network: true
overview: 'Rebel Girls is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Publishing, Consumer, and Children.


  Rebel Girls'' developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.87
      facet: regulatory
      mean: 18.4
      score: 5.9
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rebel-girls/rebel-girls-2026-09-02T153028.png
security:
- kind: domain-security
  name: Rebel Girls Domain Security
  slug: rebel-girls-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rebel-girls
tags:
- Company
- Media
- Publishing
- Consumer
- Children
- Education
- Entertainment
- Content
website: https://www.rebelgirls.com
---

---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Next Web provides an RSS 2.0 feed updated hourly with the latest technology news, analysis, and articles published on thenextweb.com. The feed covers topics including artificial intelligence, star
  name: TNW RSS Feed
  slug: the-next-web-rss-feed
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/the-next-web/plans/the-next-web-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-next-web-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-next-web/rate-limits/the-next-web-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-next-web-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/the-next-web/finops/the-next-web-finops.yml
  title: ''
  type: FinOps
  url: finops/the-next-web-finops.yml
- group: auth
  href: https://artifacts.apis.io/the-next-web/security/the-next-web-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-next-web-domain-security.yml
- group: company
  title: TNW Website
  type: Website
  url: https://thenextweb.com/
- group: other
  title: RSS Feed
  type: RSS
  url: https://thenextweb.com/feed/
- group: company
  title: Latest News
  type: News
  url: https://thenextweb.com/latest
- group: company
  title: TNW Newsletters
  type: Newsletter
  url: https://thenextweb.com/newsletters
- group: other
  title: TNW Events
  type: Events
  url: https://thenextweb.com/events
- group: other
  title: TNW Conference
  type: Events
  url: https://thenextweb.com/conference
- group: company
  title: About TNW
  type: About
  url: https://thenextweb.com/about
- group: other
  title: Advertise with TNW
  type: Advertising
  url: https://thenextweb.com/advertise
- group: other
  title: TNW Deals
  type: Marketplace
  url: https://deals.thenextweb.com/
- group: commercial
  title: Privacy Statement
  type: PrivacyPolicy
  url: https://thenextweb.com/privacy-statement
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://thenextweb.com/terms-of-service
- group: operate
  title: Contact TNW
  type: Contact
  url: https://thenextweb.com/contact
- group: other
  title: TNW on X (Twitter)
  type: X
  url: https://x.com/thenextweb
- group: company
  title: TNW on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/the-next-web
- group: company
  title: TNW on Facebook
  type: Facebook
  url: https://www.facebook.com/thenextweb/
- group: build
  title: TNW on GitHub
  type: GitHub
  url: https://github.com/thenextweb
- group: docs
  href: https://artifacts.apis.io/the-next-web/json-schema/the-next-web-article-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/the-next-web-article-schema.json
- group: design
  href: https://artifacts.apis.io/the-next-web/json-ld/the-next-web-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/the-next-web-context.jsonld
- group: design
  href: https://artifacts.apis.io/the-next-web/vocabulary/the-next-web-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/the-next-web-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/the-next-web/privacy/the-next-web-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-next-web-privacy-policy.yml
created: '2026-03-24'
description: The Next Web is a leading online media organization covering technology news, business, and culture. Founded in 2006, TNW reports on startups, innovation, artificial intelligence, digital culture, and the future of work. The primary programmatic access to TNW content is through its RSS 2.0 feed, which is updated hourly with the latest articles across all topic areas. Category-specific feeds are also available for Deep Tech, Plugged (consumer tech), and Sustainability. TNW also organizes the annual TNW Conference and operates a technology events business.
finops:
- has_sources: false
  method: generated
  name: The Next Web Finops
  primary_unit: request
  service_category: API
  slug: the-next-web-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-next-web.png
json_schemas:
- name: TNW RSS Article
  property_count: 8
  slug: the-next-web-article
json_structures:
- name: The Next Web Article Structure
  property_count: 0
  slug: the-next-web-article-structure
jsonld:
- class_count: 12
  name: The Next Web Context
  property_count: 4
  slug: the-next-web-context
layout: provider
modified: '2026-05-03'
name: The Next Web
nav: Providers
network: true
overview: 'The Next Web is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Technology News, Innovation, Media, Event, and Startups.


  The The Next Web catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Next Web''s developer surface includes product news, GitHub presence, and 22 more developer resources.'
plans:
- name: The Next Web Plans Pricing
  plan_count: 3
  slug: the-next-web-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: The Next Web Rate Limits
  slug: the-next-web-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: The Next Web — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: the-next-web-jsonschema-spectral-rules
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 18.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.85
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 11.9
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-next-web/the-next-web-2026-06-20T195230.png
security:
- kind: domain-security
  name: The Next Web Domain Security
  slug: the-next-web-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: the-next-web
tags:
- Technology News
- Innovation
- Media
- Event
- Startups
- Artificial Intelligence
website: https://thenextweb.com/
---

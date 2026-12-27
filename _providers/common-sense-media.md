---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Common Sense Media Agentic Access
  operation_count: 4
  slug: common-sense-media-agentic-access
  summary_line: 4 operations
api_count: 2
apis:
- baseURL: https://api.commonsense.org/api/v3
  baseurl_source: declared
  description: 'JSON REST API exposing Common Sense Media''s reviews and ratings catalog. Each review includes recommended age, age-rating group (littleKids/kids/tweens/teens), star rating, content grid (educational, '
  name: Common Sense Media Reviews API
  slug: common-sense-media-reviews-api
- baseURL: https://api.commonsense.org/api/v3
  baseurl_source: declared
  description: System and health endpoints.
  name: Common Sense Media System API
  slug: common-sense-media-system-api
artifact_total: 13
collections:
- collection_type: open
  name: Common Sense Media reviews system API
  slug: open-common-sense-media-system-api
common:
- group: commercial
  href: https://artifacts.apis.io/common-sense-media/plans/common-sense-media-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/common-sense-media-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/common-sense-media/rate-limits/common-sense-media-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/common-sense-media-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/common-sense-media/finops/common-sense-media-finops.yml
  title: ''
  type: FinOps
  url: finops/common-sense-media-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.commonsensemedia.org/articles
- group: other
  href: https://artifacts.apis.io/common-sense-media/capabilities/common-sense-media-capability-edges.yml
  title: Common Sense Media Business Capability Map
  type: CapabilityMap
  url: capabilities/common-sense-media-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/common-sense-media/agentic-access/common-sense-media-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/common-sense-media-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/common-sense-media/security/common-sense-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/common-sense-media-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/common-sense-media/authentication/common-sense-media-authentication.yml
  title: ''
  type: Authentication
  url: authentication/common-sense-media-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/commonsense-org
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/common-sense-media
- group: company
  title: ''
  type: Website
  url: https://www.commonsensemedia.org/
- group: other
  title: ''
  type: DeveloperCenter
  url: https://www.commonsensemedia.org/developers
- group: other
  title: ''
  type: APIOverview
  url: https://www.commonsensemedia.org/developers/api-overview
- group: other
  title: ''
  type: APIv3
  url: https://www.commonsensemedia.org/developers/api/v3
- group: docs
  title: ''
  type: SwaggerUI
  url: https://api.commonsense.org/docs/v3/
- group: docs
  title: ''
  type: ImplementationGuide
  url: https://www.commonsensemedia.org/developers/api/implementation
- group: operate
  title: ''
  type: PartnerProgramContact
  url: https://commonsense.my.site.com/membersupport/s/contactsupport
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.commonsensemedia.org/privacy-policy
- group: design
  href: https://artifacts.apis.io/common-sense-media/json-ld/common-sense-media-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/common-sense-media-context.jsonld
- group: docs
  href: https://artifacts.apis.io/common-sense-media/json-schema/common-sense-media-review-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/common-sense-media-review-schema.json
- group: design
  href: https://artifacts.apis.io/common-sense-media/rules/common-sense-media-rules.yml
  title: ''
  type: Spectral
  url: rules/common-sense-media-rules.yml
created: '2025-03-01'
description: Common Sense Media is a nonprofit organization providing independent, age-rated reviews and ratings of movies, TV shows, books, video games, apps, podcasts, websites, and YouTube channels. The Common Sense Media Reviews API (v3) exposes this catalog via a partner-keyed REST surface hosted at api.commonsense.org/api/v3, with the partnership granted through Common Sense's Business Partner Program. The API is used by parenting apps, smart-TV guides, education platforms, and family- discovery products to surface age-appropriate guidance and the Common Sense Selection award.
finops:
- has_sources: false
  method: generated
  name: Common Sense Media Finops
  primary_unit: request
  service_category: API
  slug: common-sense-media-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/common-sense-media.png
json_schemas:
- name: Common Sense Media Review
  property_count: 15
  slug: common-sense-media-review
jsonld:
- class_count: 0
  name: Common Sense Media Context
  property_count: 8
  slug: common-sense-media-context
layout: provider
modified: '2026-10-06'
name: Common Sense Media
nav: Providers
network: true
overview: 'Common Sense Media is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Reviews API and System API. Tagged areas include Application, Books, Media, Movies, and Non-Profit.


  The Common Sense Media catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Common Sense Media''s developer surface includes engineering blog, authentication, and 19 more developer resources.'
plans:
- name: Common Sense Media Plans Pricing
  plan_count: 3
  slug: common-sense-media-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Common Sense Media Rate Limits
  slug: common-sense-media-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Common Sense Media — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: common-sense-media-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Common Sense Media API Rules
  rule_count: 9
  severity_counts:
    error: 4
    hint: 0
    info: 2
    warn: 3
  slug: common-sense-media-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 31.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.66
  coverage:
    artifact_dirs: 18
    catalog_earned: 52.5
    catalog_earned_first_party: 0.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 64.7
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/common-sense-media/common-sense-media-2026-06-20T174819.png
security:
- kind: authentication
  name: Common Sense Media Authentication
  slug: common-sense-media-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Common Sense Media Domain Security
  slug: common-sense-media-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: common-sense-media
tags:
- Application
- Books
- Media
- Movies
- Non-Profit
- Ratings
- Reviews
- Television
- Video Games
- YouTube
website: https://www.commonsensemedia.org/
---

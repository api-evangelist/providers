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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Guardian Agentic Access
  operation_count: 5
  slug: guardian-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: 'Search and retrieve articles, news content, and multimedia from The Guardian''s archive of 2 million+ pieces of content published since 1999. Supports keyword search, section filtering, tag filtering, '
  name: The Guardian Content API
  slug: the-guardian-content-api
- baseURL: https://content.guardianapis.com/
  baseurl_source: declared
  description: Search and retrieve Guardian content items
  name: The Guardian Content API
  slug: guardian-content-api
- baseURL: https://content.guardianapis.com/
  baseurl_source: declared
  description: Browse Guardian editions (UK, US, AU, International, Europe)
  name: The Guardian Editions API
  slug: guardian-editions-api
- baseURL: https://content.guardianapis.com/
  baseurl_source: declared
  description: Browse Guardian sections
  name: The Guardian Sections API
  slug: guardian-sections-api
- baseURL: https://content.guardianapis.com/
  baseurl_source: declared
  description: Browse and search Guardian tags (keywords, series, contributors, etc.)
  name: The Guardian Tags API
  slug: guardian-tags-api
- description: Access all the content the Guardian creates, categorised by tags and section
  name: The Guardian
  slug: the-guardian
artifact_total: 33
collections:
- collection_type: open
  name: The Guardian Content API
  slug: open-guardian-content-api
- collection_type: open
  name: The Guardian Content Editions API
  slug: open-guardian-editions-api
- collection_type: open
  name: The Guardian Content Sections API
  slug: open-guardian-sections-api
- collection_type: open
  name: The Guardian Content Tags API
  slug: open-guardian-tags-api
common:
- group: commercial
  href: https://artifacts.apis.io/guardian/plans/guardian-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guardian-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/guardian/rate-limits/guardian-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/guardian-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/guardian/finops/guardian-finops.yml
  title: ''
  type: FinOps
  url: finops/guardian-finops.yml
- group: agent
  href: https://artifacts.apis.io/guardian/agentic-access/guardian-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/guardian-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/guardian/security/guardian-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/guardian-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/guardian/security/guardian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guardian-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/guardian/authentication/guardian-authentication.yml
  title: ''
  type: Authentication
  url: authentication/guardian-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://open-platform.theguardian.com/
- group: docs
  title: ''
  type: Documentation
  url: https://open-platform.theguardian.com/documentation/
- group: other
  title: ''
  type: RegistrationForm
  url: https://open-platform.theguardian.com/access/
- group: operate
  title: ''
  type: Support
  url: https://groups.google.com/g/guardian-api-talk
- group: commercial
  title: ''
  type: TermsOfService
  url: https://open-platform.theguardian.com/legal/terms/
- group: company
  title: ''
  type: Blog
  url: https://www.theguardian.com/info/series/digital-blog/rss
created: '2026-06-13'
description: The Guardian newspaper REST API providing access to 2M+ articles, news content, sections, tags, editions, and real-time breaking news from Guardian journalists worldwide. The API covers all articles published since 1999 and supports advanced search, filtering by section, tag, date range, and edition (UK, US, Australia).
examples:
- key_count: 1
  name: Content Item
  slug: content-item
- key_count: 1
  name: Search Response
  slug: search-response
- key_count: 1
  name: Sections Response
  slug: sections-response
- key_count: 1
  name: Tags Response
  slug: tags-response
finops:
- has_sources: true
  method: generated
  name: The Guardian Finops
  primary_unit: ''
  service_category: News & Media Content
  slug: guardian-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/guardian.png
json_schemas:
- name: ContentItem
  property_count: 13
  slug: contentitem
- name: Edition
  property_count: 6
  slug: edition
- name: EditionsResponse
  property_count: 1
  slug: editionsresponse
- name: ErrorResponse
  property_count: 1
  slug: errorresponse
- name: ItemResponse
  property_count: 1
  slug: itemresponse
- name: SearchResponse
  property_count: 1
  slug: searchresponse
- name: Section
  property_count: 5
  slug: section
- name: SectionsResponse
  property_count: 1
  slug: sectionsresponse
- name: Tag
  property_count: 8
  slug: tag
- name: TagsResponse
  property_count: 1
  slug: tagsresponse
jsonld:
- class_count: 7
  name: Guardian Context
  property_count: 29
  slug: guardian-context
layout: provider
modified: '2026-06-13'
name: The Guardian
nav: Providers
network: true
overview: 'The Guardian publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Content API, Editions API, Sections API, and 3 more. Tagged areas include News, Media, Content, Articles, and Journalism.


  The The Guardian catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  The Guardian''s developer surface includes authentication, documentation, support, engineering blog, and 9 more developer resources.'
plans:
- name: The Guardian Plans Pricing
  plan_count: 2
  slug: guardian-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: The Guardian Rate Limits
  slug: guardian-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: The Guardian — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: guardian-jsonschema-spectral-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 15.1
      score: 22.5
      weight: 0.15
    base: 30.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.57
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 59.3
    developer_ergonomics: 28.6
    discoverability: 57.1
    operational_transparency: 16.7
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/guardian/guardian-2026-06-20T182423.png
security:
- kind: authentication
  name: The Guardian Authentication
  slug: guardian-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: The Guardian Domain Security
  slug: guardian-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: The Guardian Vulnerability Disclosure
  slug: guardian-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: guardian
tags:
- News
- Media
- Content
- Articles
- Journalism
website: https://open-platform.theguardian.com/
---

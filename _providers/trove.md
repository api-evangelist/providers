---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Trove Agentic Access
  operation_count: 14
  slug: trove-agentic-access
  summary_line: 14 operations
api_count: 2
apis:
- baseURL: https://api.trove.nla.gov.au/v3
  baseurl_source: declared
  description: Contributors
  name: Trove Contributor API
  phrasing_intents:
  - id: findContributors
    intent: Search contributors
    question: How do I find contributors by keyword?
  - id: getContributor
    intent: Get a contributor
    question: How do I look up one contributor's profile?
  phrasing_ops: 2
  slug: trove-contributor-api
- baseURL: https://api.trove.nla.gov.au/v3
  baseurl_source: declared
  description: Lists
  name: Trove List API
  phrasing_intents:
  - id: getList
    intent: Get a Trove list
    question: How do I fetch one list by its ID?
  phrasing_ops: 1
  slug: trove-list-api
- baseURL: https://api.trove.nla.gov.au/v3
  baseurl_source: declared
  description: Newspapers and Gazettes
  name: Trove Newspaper API
  phrasing_intents:
  - id: getNewspaperArticle
    intent: Get a newspaper article
    question: Can I fetch a single newspaper article by its ID?
  - id: findNewspaperTitles
    intent: Search newspaper titles
    question: Which newspaper titles were published in a particular state?
  - id: getNewspaperTitle
    intent: Get a newspaper title
    question: Can I look up the full details of a newspaper title?
  - id: getGazetteArticle
    intent: Get a gazette article
    question: Can I fetch a single gazette article by its ID?
  - id: findGazetteTitles
    intent: Search gazette titles
    question: Which gazette titles were published in a particular state?
  - id: getGazetteTitle
    intent: Get a gazette title
    question: Can I look up the full details of a gazette title?
  phrasing_ops: 6
  slug: trove-newspaper-api
- baseURL: https://api.trove.nla.gov.au/v3
  baseurl_source: declared
  description: People and Organisations
  name: Trove People API
  phrasing_intents:
  - id: getPersonOrOrg
    intent: Get a person or organisation
    question: How do I look up a person or organisation by ID?
  phrasing_ops: 1
  slug: trove-people-api
- baseURL: https://api.trove.nla.gov.au/v3
  baseurl_source: declared
  description: Search
  name: Trove Search API
  phrasing_intents:
  - id: search
    intent: Search newspaper, gazette and magazine articles
    question: How do I find 19th-century Australian newspaper articles about Aboriginal people?
  phrasing_ops: 1
  slug: trove-search-api
- baseURL: https://api.trove.nla.gov.au/v3
  baseurl_source: declared
  description: Works
  name: Trove Work API
  phrasing_intents:
  - id: getWork
    intent: Get a Trove Work record
    question: How do I look up a specific work by its ID?
  - id: findMagazineTitles
    intent: Search magazine and newsletter titles
    question: Which magazines and newsletters cover a particular place?
  - id: getMagazineTitle
    intent: Get a magazine or newsletter title
    question: How do I look up a magazine title by its ID?
  phrasing_ops: 3
  slug: trove-work-api
artifact_total: 23
common:
- group: auth
  href: https://artifacts.apis.io/trove/well-known/trove-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trove-www-security.txt
- group: agent
  href: https://artifacts.apis.io/trove/agentic-access/trove-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trove-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/trove/rate-limits/trove-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trove-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/trove/rules/trove-rules.yml
  title: ''
  type: Spectral
  url: rules/trove-rules.yml
- group: design
  href: https://artifacts.apis.io/trove/json-ld/trove-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trove-context.jsonld
- group: design
  href: https://artifacts.apis.io/trove/vocabulary/trove-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trove-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trove/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trove/data-model/trove-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trove-data-model.yml
- group: operate
  href: https://artifacts.apis.io/trove/changelog/trove-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trove-changelog.yml
- group: design
  href: https://artifacts.apis.io/trove/conventions/trove-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trove-conventions.yml
- group: operate
  href: https://artifacts.apis.io/trove/lifecycle/trove-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/trove-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trove/lifecycle/trove-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trove-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trove/errors/trove-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trove-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trove/conformance/trove-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trove-conformance.yml
- group: other
  href: https://artifacts.apis.io/trove/overlays/trove-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trove-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/trove/well-known/trove-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trove-well-known.yml
- group: other
  href: https://artifacts.apis.io/trove/hosts/trove-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trove-hosts.yml
- group: other
  href: https://artifacts.apis.io/trove/vendors/trove-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trove-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trove/authentication/trove-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trove-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trove/security/trove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trove-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trove.nla.gov.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://trove.nla.gov.au/about/create-something
- group: operate
  title: ''
  type: Support
  url: https://trove.nla.gov.au/help
- group: operate
  title: ''
  type: Contact
  url: https://trove.nla.gov.au/about/contact-us
- group: company
  title: ''
  type: Blog
  url: https://trove.nla.gov.au/news?type=trove_blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://trove.nla.gov.au/about/what-trove/technical-ecosystem/trove-system-updates
- group: start
  title: ''
  type: Login
  url: https://login.nla.gov.au/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trove.nla.gov.au/about/policies/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trove.nla.gov.au/about/policies/privacy
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: Trove is the National Library of Australia's discovery service. It gives a single point of entry to more than 14 billion digital items from hundreds of Australian libraries, museums, galleries, media, government and community partners. Its public API (version 3) returns machine-readable search results and metadata records for digitised newspaper and gazette articles, magazines and newsletters, lists, works (books, images, maps, music, sound, video, archives, journal articles), people and organisations, newspaper titles and contributors. A free Trove account and an API key are required.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trove.png
json_schemas:
- name: article
  property_count: 31
  slug: trove-article
- name: articleTitle
  property_count: 11
  slug: trove-article-title
- name: contributor
  property_count: 11
  slug: trove-contributor
- name: list
  property_count: 18
  slug: trove-list
- name: people
  property_count: 25
  slug: trove-people
- name: work
  property_count: 36
  slug: trove-work
jsonld:
- class_count: 18
  name: Trove Context
  property_count: 95
  slug: trove-context
layout: provider
modified: '2026-10-21'
name: Trove
nav: Providers
network: true
overview: 'Trove publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Contributor API, List API, Newspaper API, and 3 more. Tagged areas include News, Public APIs, Library, Cultural Heritage, and Digitised Newspapers.


  The Trove catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trove''s developer surface includes changelog, authentication, support, engineering blog, and 26 more developer resources.'
plans:
- name: Trove Plans Pricing
  plan_count: 0
  slug: trove-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Trove Rate Limits
  slug: trove-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Trove API Rules
  rule_count: 58
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 3
  slug: trove-rules
score:
  band: developing
  composite: 50.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 18.4
      score: 25.4
      weight: 0.15
    base: 49.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.72
  coverage:
    artifact_dirs: 33
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 65.1
    developer_ergonomics: 55.2
    discoverability: 76.8
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/trove/trove-2026-06-20T195747.png
security:
- kind: authentication
  name: Trove Authentication
  slug: trove-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Trove Domain Security
  slug: trove-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: trove-browse-magazines
  slug: trove-browse-magazines
  url: https://artifacts.apis.io/trove/skills/trove-browse-magazines.md
- name: trove-browse-newspaper-titles
  slug: trove-browse-newspaper-titles
  url: https://artifacts.apis.io/trove/skills/trove-browse-newspaper-titles.md
- name: trove-find-contributors
  slug: trove-find-contributors
  url: https://artifacts.apis.io/trove/skills/trove-find-contributors.md
- name: trove-search-collection
  slug: trove-search-collection
  url: https://artifacts.apis.io/trove/skills/trove-search-collection.md
slug: trove
tags:
- News
- Public APIs
- Library
- Cultural Heritage
- Digitised Newspapers
- Archives
- Open Data
- Australia
- Search
website: https://trove.nla.gov.au/
---

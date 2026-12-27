---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Fathom Analytics Agentic Access
  operation_count: 23
  slug: fathom-agentic-access
  summary_line: 23 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.usefathom.com/v1
  baseurl_source: declared
  description: Account information
  name: Fathom Analytics Account API
  phrasing_intents:
  - id: getAccount
    intent: Get the account behind an API key
    question: Which account does this API key belong to?
  - id: getToken
    intent: Get details of the API token used
    question: What permissions does my current API token grant?
  phrasing_ops: 2
  slug: fathom-account-api
- baseURL: https://api.usefathom.com/v1
  baseurl_source: declared
  description: Event management per site
  name: Fathom Analytics Events API
  phrasing_intents:
  - id: listEvents
    intent: List events tracked on a site
    question: Which events has my site been tracking?
  - id: deleteEventByName
    intent: Remove an event's currency
    question: How do I stop tracking a specific event in a currency?
  - id: createEvent
    intent: Create a new event
    question: How do I add a new event to track on my site?
  - id: setEventCurrency
    intent: Set an event's currency
    question: How do I track a specific event in a currency other than my site's default?
  - id: getEvent
    intent: Get an event by its goal code
    question: Can I look up a single event by its goal code?
  - id: updateEvent
    intent: Update an event by its goal code
    question: Can I rename an event or change its currency using its goal code?
  - id: deleteEvent
    intent: Delete an event by its goal code
    question: Can I delete an event using its goal code?
  - id: wipeEvent
    intent: Wipe an event's completion data
    question: Can I clear all completion data for an event?
  phrasing_ops: 8
  slug: fathom-events-api
- baseURL: https://api.usefathom.com/v1
  baseurl_source: declared
  description: Milestone management per site
  name: Fathom Analytics Milestones API
  phrasing_intents:
  - id: listMilestones
    intent: List a site's milestones
    question: What milestones have I set on a site?
  - id: createMilestone
    intent: Create a milestone
    question: How do I record a launch date as a milestone?
  - id: getMilestone
    intent: Get a milestone
    question: What date is a particular milestone set for?
  - id: updateMilestone
    intent: Update a milestone
    question: Can I change the date of a milestone I already set?
  - id: deleteMilestone
    intent: Delete a milestone
    question: Can I delete a milestone I set by mistake?
  phrasing_ops: 5
  slug: fathom-milestones-api
- baseURL: https://api.usefathom.com/v1
  baseurl_source: declared
  description: Aggregation reports and current visitor counts
  name: Fathom Analytics Reports API
  phrasing_intents:
  - id: aggregation
    intent: Build a custom report over pageviews or events
    question: How do I report on the top pages and referrers on a site?
  - id: currentVisitors
    intent: Count current visitors on a site
    question: How many people are on my site right now?
  phrasing_ops: 2
  slug: fathom-reports-api
- baseURL: https://api.usefathom.com/v1
  baseurl_source: declared
  description: Site management
  name: Fathom Analytics Sites API
  phrasing_intents:
  - id: listSites
    intent: List sites
    question: Which websites am I tracking in Fathom?
  - id: createSite
    intent: Create a site
    question: How do I add a new website to track?
  - id: getSite
    intent: Get a site
    question: What timezone and sharing settings does a site have?
  - id: updateSite
    intent: Update a site
    question: How do I change a site's timezone?
  - id: deleteSite
    intent: Delete a site
    question: Can I permanently delete a website from Fathom?
  - id: wipeSite
    intent: Wipe a site's data (deprecated)
    question: Is there still an endpoint to wipe all pageviews from a site?
  phrasing_ops: 6
  slug: fathom-sites-api
artifact_total: 34
collections:
- collection_type: postman
  name: Fathom Analytics REST Account API
  slug: postman-fathom-account-api
- collection_type: postman
  name: Fathom Analytics REST Account Events API
  slug: postman-fathom-events-api
- collection_type: postman
  name: Fathom Analytics REST Account Milestones API
  slug: postman-fathom-milestones-api
- collection_type: postman
  name: Fathom Analytics REST Account Reports API
  slug: postman-fathom-reports-api
- collection_type: postman
  name: Fathom Analytics REST Account Sites API
  slug: postman-fathom-sites-api
- collection_type: open
  name: Fathom Analytics REST Account API
  slug: open-fathom-account-api
- collection_type: open
  name: Fathom Analytics REST Account Events API
  slug: open-fathom-events-api
- collection_type: open
  name: Fathom Analytics REST Account Milestones API
  slug: open-fathom-milestones-api
- collection_type: open
  name: Fathom Analytics REST Account Reports API
  slug: open-fathom-reports-api
- collection_type: open
  name: Fathom Analytics REST Account Sites API
  slug: open-fathom-sites-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/fathom-analytics/overview
- group: agent
  href: https://artifacts.apis.io/fathom/agentic-access/fathom-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fathom-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fathom/security/fathom-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fathom-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fathom/security/fathom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fathom-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fathom/authentication/fathom-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fathom-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://usefathom.com/
- group: docs
  title: ''
  type: Documentation
  url: https://usefathom.com/docs
- group: docs
  title: ''
  type: APIDocumentation
  url: https://usefathom.com/api
- group: company
  title: ''
  type: Blog
  url: https://usefathom.com/blog
- group: company
  title: ''
  type: BlogFeed
  url: https://usefathom.com/blog/feed.xml
- group: operate
  title: ''
  type: ChangeLog
  url: https://usefathom.com/changelog
- group: operate
  title: ''
  type: ChangelogFeed
  url: https://usefathom.com/changelog/feed.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://usefathom.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.usefathom.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usefathom
- group: other
  title: ''
  type: X
  url: https://twitter.com/usefathom
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fathom-analytics
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/fathom/refs/heads/main/plans/fathom-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/fathom/refs/heads/main/rate-limits/fathom-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/fathom/refs/heads/main/finops/fathom-finops.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/fathom/refs/heads/main/vocabulary/fathom-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/fathom/refs/heads/main/json-ld/fathom-context.jsonld
- group: company
  title: ''
  type: BlogFeedJSON
  url: https://raw.githubusercontent.com/api-evangelist/fathom/refs/heads/main/blogs/blogs.json
created: '2026-06-12'
description: Fathom Analytics is a privacy-first website analytics platform that provides GDPR-compliant, cookie-free analytics as an alternative to Google Analytics. The platform serves thousands of companies, including Fortune 100 enterprises and government agencies, offering simple and accurate traffic metrics without tracking personally identifiable information. Fathom exposes a REST API with base URL https://api.usefathom.com/v1, enabling developers to manage sites, events, and milestones, generate aggregated custom reports, and retrieve real-time visitor counts. Authentication is via Bearer token API keys, which are generated in the account settings area and support configurable permissions scoped to admin, all sites, or individual sites.
examples:
- key_count: 4
  name: Fathom Analytics Get Account Example
  slug: fathom-get-account-example
- key_count: 1
  name: Fathom Analytics Get Aggregations Example
  slug: fathom-get-aggregations-example
- key_count: 3
  name: Fathom Analytics Get Current Visitors Example
  slug: fathom-get-current-visitors-example
- key_count: 5
  name: Fathom Analytics Get Site Example
  slug: fathom-get-site-example
- key_count: 3
  name: Fathom Analytics List Sites Example
  slug: fathom-list-sites-example
finops:
- has_sources: true
  method: derived
  name: Fathom Analytics Finops
  primary_unit: monthly pageviews
  service_category: ''
  slug: fathom-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fathom.png
json_schemas:
- name: Fathom Account
  property_count: 4
  slug: fathom-account
- name: Fathom Event
  property_count: 5
  slug: fathom-event
- name: Fathom Milestone
  property_count: 6
  slug: fathom-milestone
- name: Fathom Site
  property_count: 5
  slug: fathom-site
jsonld:
- class_count: 6
  name: Fathom Context
  property_count: 24
  slug: fathom-context
layout: provider
modified: '2026-06-12'
name: Fathom Analytics
nav: Providers
network: true
overview: 'Fathom Analytics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Events API, Milestones API, and 2 more. Tagged areas include Analytics, Privacy, GDPR, Website Analytics, and Cookieless.


  The Fathom Analytics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fathom Analytics'' developer surface includes authentication, documentation, engineering blog, changelog, pricing, and 18 more developer resources.'
plans:
- name: Fathom Analytics Plans Pricing
  plan_count: 12
  slug: fathom-plans-pricing
- name: Fathom Analytics Price Estimates
  plan_count: 0
  slug: fathom-price-estimates
random_paper: 39
rate_limits:
- limit_count: 3
  name: Fathom Analytics Rate Limits
  slug: fathom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Fathom Analytics — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: fathom-jsonschema-spectral-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.04
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.3
    catalog_earned_first_party: 12.0
    catalog_gap: 45.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 9.8
    contract_quality: 77.8
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fathom/fathom-2026-06-20T181055.png
security:
- kind: authentication
  name: Fathom Analytics Authentication
  slug: fathom-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Fathom Analytics Domain Security
  slug: fathom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Fathom Analytics Trust Center
  slug: fathom-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: fathom
tags:
- Analytics
- Privacy
- GDPR
- Website Analytics
- Cookieless
- Page Views
- Event
- Reporting
website: https://usefathom.com/
---

---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Simpplr Agentic Access
  operation_count: 74
  slug: simpplr-agentic-access
  summary_line: 74 operations · 28 acting
api_count: 8
apis:
- description: Simpplr's REST API for managing intranet content and community — sites, pages, blogs, events, alerts, notifications, people and audiences, content approval/engagement, search, media uploads, and adopt
  name: Simpplr Extensibility Center API
  slug: simpplr-extensibility-center-api
- baseURL: https://api.ec.simpplr.com/api
  baseurl_source: declared
  description: The Alerts API from Simpplr — 3 operation(s) for alerts.
  name: Simpplr Alerts API
  phrasing_intents:
  - id: create-a-new-alert
    intent: Post a site-wide alert
    question: How do I post a banner alert that everyone sees?
  - id: search-for-alerts
    intent: Search the site-wide alert feed
    question: How do I find the company-wide alert that went out last week?
  - id: update-an-alert
    intent: Edit an existing alert
    question: How do I change the message or link on an alert I already posted?
  - id: delete-an-alert
    intent: Delete an alert
    question: How do I remove an alert I posted by mistake?
  - id: expire-an-alert
    intent: Expire an active alert early
    question: How do I make an active alert stop showing before its end time?
  phrasing_ops: 5
  slug: simpplr-alerts-api
- baseURL: https://api.ec.simpplr.com/api
  baseurl_source: declared
  description: The Analytics API from Simpplr — 25 operation(s) for analytics.
  name: Simpplr Analytics API
  phrasing_intents:
  - id: app-adoption
    intent: Get adoption data for an app
    question: How many users adopted our app last month?
  - id: app-adoption-average
    intent: Get the average app adoption rate
    question: What is the average adoption rate of our apps?
  - id: app-adoption-1
    intent: Get app adoption by page
    question: How many people adopted our app on each page?
  - id: app-page-views
    intent: Get page views for an app
    question: How many times were pages in our app viewed?
  - id: campaigns
    intent: Get social campaign analytics
    question: How do I pull analytics for social campaigns in a date range?
  - id: content-engagement
    intent: Get content engagement analytics
    question: How engaged are users with the company's content?
  - id: content-publications
    intent: Get content publication stats
    question: Which content was published and how many times?
  - id: content-referral-sources
    intent: Get content referral sources
    question: Which channels are driving traffic to our content?
  phrasing_ops: 25
  slug: simpplr-analytics-api
- baseURL: https://api.ec.simpplr.com/api
  baseurl_source: declared
  description: The Audience API from Simpplr — 2 operation(s) for audience.
  name: Simpplr Audience API
  phrasing_intents:
  - id: add-audience
    intent: Create a new audience
    question: How do I create a new audience from a list of people?
  - id: update-audience
    intent: Update an existing audience
    question: How do I change the members of an audience I already created?
  - id: delete-audience
    intent: Delete an audience
    question: How do I delete an audience I no longer need?
  phrasing_ops: 3
  slug: simpplr-audience-api
- baseURL: https://api.ec.simpplr.com/api
  baseurl_source: declared
  description: The Blogs API from Simpplr — 2 operation(s) for blogs.
  name: Simpplr Blogs API
  phrasing_intents:
  - id: create-a-blog
    intent: Create a blog post
    question: How do I publish a new blog post on a site?
  - id: get-blog-by-id
    intent: Get a blog post
    question: How do I read a blog post by its ID?
  - id: update-a-blog
    intent: Update a blog post
    question: How do I edit an existing blog post?
  - id: delete-a-blog
    intent: Delete a blog post
    question: How do I delete a blog post?
  phrasing_ops: 4
  slug: simpplr-blogs-api
- baseURL: https://api.ec.simpplr.com/api
  baseurl_source: declared
  description: The Carousels API from Simpplr — 1 operation(s) for carousels.
  name: Simpplr Carousels API
  phrasing_intents:
  - id: get-carousel-data
    intent: Get homepage or site carousels
    question: How do I pull the homepage carousels for my site?
  phrasing_ops: 1
  slug: simpplr-carousels-api
- baseURL: https://api.ec.simpplr.com/api
  baseurl_source: declared
  description: The Contents API from Simpplr — 16 operation(s) for contents.
  name: Simpplr Contents API
  phrasing_intents:
  - id: search-for-contents
    intent: Search the site's content
    question: How do I find all the pages and events on a site?
  - id: get-all-events
    intent: Search all events
    question: How do I find all events on a site?
  - id: search-for-an-event-by-id
    intent: Get an event by ID
    question: How do I fetch a single event by its ID?
  - id: get-must-read-content
    intent: Get active must-read content
    question: What must-read content is active right now?
  - id: search-page-categories
    intent: Search page categories
    question: How do I find the page categories on a site?
  - id: search-for-a-page-by-id
    intent: Get a page by ID
    question: How do I fetch a single page by its ID?
  - id: delete-a-page-by-id
    intent: Delete a page or album
    question: How do I delete a page or album from a site?
  - id: create-an-event
    intent: Create an event
    question: How do I post a new event on my site?
  phrasing_ops: 17
  slug: simpplr-contents-api
- baseURL: https://api.ec.simpplr.com/api
  baseurl_source: declared
  description: The Notifications API from Simpplr — 2 operation(s) for notifications.
  name: Simpplr Notifications API
  phrasing_intents:
  - id: create-a-notification
    intent: Send a notification
    question: How do I send a notification to a colleague?
  - id: search-for-notifications
    intent: Search notifications
    question: Which notifications have I seen and actioned?
  - id: update-a-notification
    intent: Update or delete a notification
    question: How do I mark a notification as actioned?
  phrasing_ops: 3
  slug: simpplr-notifications-api
- baseURL: https://api.ec.simpplr.com/api
  baseurl_source: declared
  description: The People API from Simpplr — 2 operation(s) for people.
  name: Simpplr People API
  phrasing_intents:
  - id: search-for-people
    intent: Search people in the organisation
    question: How do I find people in a particular department or location?
  - id: update-people
    intent: Update a person's profile
    question: How do I change an employee's manager or department?
  phrasing_ops: 2
  slug: simpplr-people-api
- baseURL: https://api.ec.simpplr.com/api
  baseurl_source: declared
  description: The Search API from Simpplr — 3 operation(s) for search.
  name: Simpplr Search API
  phrasing_intents:
  - id: search-within-a-section
    intent: Search a section for content
    question: Can I search Site, Top, File, User and Content sections for a term?
  - id: autocomplete
    intent: Get search term autocomplete suggestions
    question: What suggestions come up when I type a few letters in the search box?
  - id: search-within-feed
    intent: Search the user's feed
    question: Can I search my own feed for posts?
  phrasing_ops: 3
  slug: simpplr-search-api
- baseURL: https://api.ec.simpplr.com/api
  baseurl_source: declared
  description: The Simpplr Api Gw Search People By Id API from Simpplr — 1 operation(s) for simpplr api gw search people by id.
  name: Simpplr Simpplr Api Gw Search People By Id API
  phrasing_intents:
  - id: search-for-people-by-people-id
    intent: Look up a person by ID
    question: How do I find a Simpplr person using their PeopleId?
  phrasing_ops: 1
  slug: simpplr-simpplr-api-gw-search-people-by-id-api
- baseURL: https://api.ec.simpplr.com/api
  baseurl_source: declared
  description: The Sites API from Simpplr — 6 operation(s) for sites.
  name: Simpplr Sites API
  phrasing_intents:
  - id: create-a-site
    intent: Create a Site
    question: How do I create a new Site?
  - id: search-for-sites
    intent: Search Sites
    question: Which Sites exist in a given category?
  - id: update-site-as-active
    intent: Activate Sites
    question: How do I activate several Sites at once?
  - id: get-site-by-id
    intent: Get a Site
    question: What are the details of one Site?
  - id: update-a-site
    intent: Update a Site
    question: How do I rename an existing Site?
  - id: add-a-follower-to-a-site
    intent: Add a Follower to a Site
    question: How do I follow a Site?
  - id: remove-a-follower-from-a-site
    intent: Remove a Follower from a Site
    question: How do I unfollow a Site?
  - id: search-for-site-by-id
    intent: List files in a Site
    question: What files are stored in a Site?
  phrasing_ops: 10
  slug: simpplr-sites-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/simpplr/capabilities/simpplr-capability-edges.yml
  title: Simpplr Business Capability Map
  type: CapabilityMap
  url: capabilities/simpplr-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/simpplr/plans/simpplr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simpplr-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/simpplr/agentic-access/simpplr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simpplr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/simpplr/rules/simpplr-rules.yml
  title: ''
  type: Spectral
  url: rules/simpplr-rules.yml
- group: auth
  href: https://artifacts.apis.io/simpplr/security/simpplr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/simpplr-trust-center.yml
- group: design
  href: https://artifacts.apis.io/simpplr/errors/simpplr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simpplr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simpplr/conformance/simpplr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simpplr-conformance.yml
- group: other
  href: https://artifacts.apis.io/simpplr/hosts/simpplr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simpplr-hosts.yml
- group: other
  href: https://artifacts.apis.io/simpplr/vendors/simpplr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simpplr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.simpplr.com/tos/
- group: company
  title: ''
  type: Newsroom
  url: https://www.simpplr.com/newsroom/
- group: auth
  href: https://artifacts.apis.io/simpplr/scopes/simpplr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/simpplr-scopes.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.simpplr.com/feed/
- group: auth
  href: https://artifacts.apis.io/simpplr/security/simpplr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simpplr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simpplr.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.simpplr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.simpplr.com/reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.simpplr.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.simpplr.com/reference/authenticating-via-an-external-application
- group: build
  title: ''
  type: Integrations
  url: https://www.simpplr.com/integrations-apis/
- group: operate
  title: ''
  type: Support
  url: https://help.simpplr.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.simpplr.com/
- group: company
  title: ''
  type: Blog
  url: https://www.simpplr.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.simpplr.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.simpplr.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.simpplr.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.simpplr.com/security-compliance/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.simpplr.com/security-compliance/
- group: auth
  title: ''
  type: Security
  url: https://simpplr.com/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/simpplr/well-known/simpplr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simpplr-security.txt
- group: agent
  href: https://artifacts.apis.io/simpplr/well-known/simpplr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simpplr-well-known.yml
- group: auth
  href: https://artifacts.apis.io/simpplr/security/simpplr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simpplr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simpplr/authentication/simpplr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simpplr-authentication.yml
- group: agent
  href: https://artifacts.apis.io/simpplr/mcp/simpplr-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/simpplr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/simpplr/llms/simpplr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simpplr-llms.txt
- group: design
  href: https://artifacts.apis.io/simpplr/conventions/simpplr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/simpplr-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/simpplr/terms/simpplr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/simpplr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/simpplr/privacy/simpplr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/simpplr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/simpplr/compliance/simpplr-compliance.yml
  title: ''
  type: Attestations
  url: compliance/simpplr-compliance.yml
- group: other
  href: https://artifacts.apis.io/simpplr/eligibility/simpplr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/simpplr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/simpplr/ai-preferences/simpplr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/simpplr-ai-preferences.yml
created: '2026-07-17'
description: Simpplr is an AI-powered employee experience platform (modern intranet, employee communications, recognition, and virtual assistant) used by enterprises to inform, engage, and connect their workforce. Built on the Salesforce platform, Simpplr publishes a REST "Extensibility Center" API at developer.simpplr.com that lets developers programmatically manage sites, pages, blogs, events, alerts, notifications, people/audiences, content, search, media, and adoption/engagement analytics. Authentication is OAuth 2.0 (bearer token) via a connected app on the Salesforce platform. Simpplr was founded in 2014, is headquartered in Redwood City, California, and is backed by venture investors including Norwest Venture Partners and Sapphire Ventures. This profile was added to the API Evangelist network from the VC portfolio pipeline and enriched from Simpplr's public developer surface.
finops:
- has_sources: true
  method: derived
  name: Simpplr Finops
  primary_unit: ''
  service_category: ''
  slug: simpplr-finops
  template: true
image: https://www.simpplr.com/wp-content/uploads/2023/01/simpplr-logo.png
layout: provider
modified: '2026-10-06'
name: Simpplr
nav: Providers
network: true
overview: 'Simpplr publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Alerts API, Analytics API, Audience API, and 9 more. Tagged areas include Company, Employee Experience, Intranet, Employee Communications, and Digital Workplace.


  The Simpplr catalog on APIs.io includes 1 Spectral governance ruleset.


  Simpplr''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Simpplr Plans Pricing
  plan_count: 1
  slug: simpplr-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Simpplr API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 2
  slug: simpplr-rules
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.23
      facet: regulatory
      mean: 18.8
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.2
  coverage:
    artifact_dirs: 33
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 65.2
    developer_ergonomics: 55.8
    discoverability: 80.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/simpplr/simpplr-2026-09-02T155601.png
security:
- kind: authentication
  name: Simpplr Authentication
  slug: simpplr-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Simpplr Domain Security
  slug: simpplr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Simpplr Vulnerability Disclosure
  slug: simpplr-vulnerability-disclosure
  summary_line: security.txt
- kind: trust-center
  name: Simpplr Trust Center
  slug: simpplr-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR, PCI DSS, CCPA
slug: simpplr
tags:
- Company
- Employee Experience
- Intranet
- Employee Communications
- Digital Workplace
- Internal Communications
- Human Resources
- Collaboration
- Enterprise Software
- Salesforce
website: https://simpplr.com
---

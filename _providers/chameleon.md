---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Chameleon Agentic Access
  operation_count: 33
  slug: chameleon-agentic-access
  summary_line: 33 operations
api_count: 1
apis:
- description: Chameleon REST API for managing user profiles, companies, tours, microsurveys, embeddables, segments, themes, webhooks, and other Experiences.
  name: Chameleon REST API
  slug: chameleon-rest-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Alert Groups API from Chameleon — 2 operation(s) for alert groups.
  name: Chameleon Alert Groups API
  phrasing_intents:
  - id: listAlertGroups
    intent: List alert groups
    question: Which alert groups exist in my account?
  - id: getAlertGroup
    intent: Retrieve an alert group
    question: How do I look up one alert group by ID?
  phrasing_ops: 2
  slug: chameleon-alert-groups-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Companies API from Chameleon — 2 operation(s) for companies.
  name: Chameleon Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies
    question: Which companies have used my product?
  - id: getCompany
    intent: Retrieve a company
    question: How do I look up one company by ID?
  phrasing_ops: 2
  slug: chameleon-companies-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Deliveries API from Chameleon — 2 operation(s) for deliveries.
  name: Chameleon Deliveries API
  phrasing_intents:
  - id: listDeliveries
    intent: List experience deliveries
    question: Which in-app experiences have been delivered to users?
  - id: getDelivery
    intent: Retrieve an experience delivery
    question: How do I look up one delivered experience?
  phrasing_ops: 2
  slug: chameleon-deliveries-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Domains API from Chameleon — 2 operation(s) for domains.
  name: Chameleon Domains API
  phrasing_intents:
  - id: listDomains
    intent: List domains and environments
    question: Which domains and environments are configured for my account?
  - id: getDomain
    intent: Retrieve a domain
    question: How do I look up one domain by its ID?
  phrasing_ops: 2
  slug: chameleon-domains-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Imports API from Chameleon — 2 operation(s) for imports.
  name: Chameleon Imports API
  phrasing_intents:
  - id: listImports
    intent: List data imports
    question: Which data imports have I run in Chameleon?
  - id: getImport
    intent: Get a data import
    question: How do I check the status of one data import?
  phrasing_ops: 2
  slug: chameleon-imports-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Interactions API from Chameleon — 2 operation(s) for interactions.
  name: Chameleon Interactions API
  phrasing_intents:
  - id: listInteractions
    intent: List tour interactions
    question: Which users have interacted with my tours?
  - id: getInteraction
    intent: Retrieve a tour interaction
    question: How do I look up one tour interaction by its ID?
  phrasing_ops: 2
  slug: chameleon-interactions-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Launchers API from Chameleon — 2 operation(s) for launchers.
  name: Chameleon Launchers API
  phrasing_intents:
  - id: listLaunchers
    intent: List in-app launchers
    question: Which in-app launchers are configured for my product?
  - id: getLauncher
    intent: Retrieve an in-app launcher
    question: How do I fetch one in-app launcher by ID?
  phrasing_ops: 2
  slug: chameleon-launchers-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Limit Groups API from Chameleon — 2 operation(s) for limit groups.
  name: Chameleon Limit Groups API
  phrasing_intents:
  - id: listLimitGroups
    intent: List rate limit groups
    question: Which rate limit groups are configured for my account?
  - id: getLimitGroup
    intent: Get a rate limit group
    question: How do I view one rate limit group?
  phrasing_ops: 2
  slug: chameleon-limit-groups-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Microsurveys API from Chameleon — 2 operation(s) for microsurveys.
  name: Chameleon Microsurveys API
  phrasing_intents:
  - id: listSurveys
    intent: List microsurveys
    question: Which microsurveys are set up in my product?
  - id: getSurvey
    intent: Retrieve a microsurvey
    question: What are the settings of one specific survey?
  phrasing_ops: 2
  slug: chameleon-microsurveys-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Profiles API from Chameleon — 2 operation(s) for profiles.
  name: Chameleon Profiles API
  phrasing_intents:
  - id: listProfiles
    intent: List user profiles
    question: Which users have profiles in my Chameleon account?
  - id: getProfile
    intent: Retrieve a user profile
    question: How do I look up one user's profile by ID?
  phrasing_ops: 2
  slug: chameleon-profiles-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Properties API from Chameleon — 2 operation(s) for properties.
  name: Chameleon Properties API
  phrasing_intents:
  - id: listProperties
    intent: List data properties
    question: What data properties are defined in my Chameleon account?
  - id: getProperty
    intent: Get a data property
    question: How do I look up one data property by its ID?
  phrasing_ops: 2
  slug: chameleon-properties-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Responses API from Chameleon — 1 operation(s) for responses.
  name: Chameleon Responses API
  phrasing_intents:
  - id: listResponses
    intent: List microsurvey responses
    question: What responses have users given to my microsurveys?
  phrasing_ops: 1
  slug: chameleon-responses-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Segments API from Chameleon — 2 operation(s) for segments.
  name: Chameleon Segments API
  phrasing_intents:
  - id: listSegments
    intent: List user segments
    question: Which user segments are defined in my Chameleon account?
  - id: getSegment
    intent: Retrieve a user segment
    question: How do I look up one user segment by id?
  phrasing_ops: 2
  slug: chameleon-segments-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Tags API from Chameleon — 2 operation(s) for tags.
  name: Chameleon Tags API
  phrasing_intents:
  - id: listTags
    intent: List tags
    question: What tags are available for my product?
  - id: getTag
    intent: Retrieve a tag
    question: How do I look up one tag by id?
  phrasing_ops: 2
  slug: chameleon-tags-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Tooltips API from Chameleon — 2 operation(s) for tooltips.
  name: Chameleon Tooltips API
  phrasing_intents:
  - id: listTooltips
    intent: List in-app tooltips
    question: Which tooltips are set up in my product?
  - id: getTooltip
    intent: Get one in-app tooltip
    question: How do I view a single tooltip's settings?
  phrasing_ops: 2
  slug: chameleon-tooltips-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Tours API from Chameleon — 2 operation(s) for tours.
  name: Chameleon Tours API
  phrasing_intents:
  - id: listTours
    intent: List in-app tours
    question: Which tours are set up in my product?
  - id: getTour
    intent: Get an in-app tour
    question: What steps and settings does a specific tour have?
  phrasing_ops: 2
  slug: chameleon-tours-api
- baseURL: https://api.chameleon.io/v3
  baseurl_source: declared
  description: The Webhooks API from Chameleon — 2 operation(s) for webhooks.
  name: Chameleon Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my Chameleon account?
  - id: getWebhook
    intent: Retrieve a webhook
    question: How do I look up one webhook by its ID?
  phrasing_ops: 2
  slug: chameleon-webhooks-api
artifact_total: 45
collections:
- collection_type: open
  name: Chameleon REST Alert Groups API
  slug: open-chameleon-alert-groups-api
- collection_type: open
  name: Chameleon REST Alert Groups Companies API
  slug: open-chameleon-companies-api
- collection_type: open
  name: Chameleon REST Alert Groups Deliveries API
  slug: open-chameleon-deliveries-api
- collection_type: open
  name: Chameleon REST Alert Groups Domains API
  slug: open-chameleon-domains-api
- collection_type: open
  name: Chameleon REST Alert Groups Imports API
  slug: open-chameleon-imports-api
- collection_type: open
  name: Chameleon REST Alert Groups Interactions API
  slug: open-chameleon-interactions-api
- collection_type: open
  name: Chameleon REST Alert Groups Launchers API
  slug: open-chameleon-launchers-api
- collection_type: open
  name: Chameleon REST Alert Groups Limit Groups API
  slug: open-chameleon-limit-groups-api
- collection_type: open
  name: Chameleon REST Alert Groups Microsurveys API
  slug: open-chameleon-microsurveys-api
- collection_type: open
  name: Chameleon REST Alert Groups Profiles API
  slug: open-chameleon-profiles-api
- collection_type: open
  name: Chameleon REST Alert Groups Properties API
  slug: open-chameleon-properties-api
- collection_type: open
  name: Chameleon REST Alert Groups Responses API
  slug: open-chameleon-responses-api
- collection_type: open
  name: Chameleon REST Alert Groups Segments API
  slug: open-chameleon-segments-api
- collection_type: open
  name: Chameleon REST Alert Groups Tags API
  slug: open-chameleon-tags-api
- collection_type: open
  name: Chameleon REST Alert Groups Tooltips API
  slug: open-chameleon-tooltips-api
- collection_type: open
  name: Chameleon REST Alert Groups Tours API
  slug: open-chameleon-tours-api
- collection_type: open
  name: Chameleon REST Alert Groups Webhooks API
  slug: open-chameleon-webhooks-api
- collection_type: open
  name: Chameleon REST API
  slug: open-chameleon
common:
- group: other
  href: https://artifacts.apis.io/chameleon/capabilities/chameleon-capability-edges.yml
  title: Chameleon Business Capability Map
  type: CapabilityMap
  url: capabilities/chameleon-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chameleon/agentic-access/chameleon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chameleon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/chameleon/security/chameleon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/chameleon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/chameleon/security/chameleon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chameleon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chameleon/authentication/chameleon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chameleon-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chameleon-io
- group: company
  title: ''
  type: Website
  url: https://www.chameleon.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.chameleon.io/
- group: commercial
  href: https://artifacts.apis.io/chameleon/plans/chameleon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chameleon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chameleon/rate-limits/chameleon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chameleon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chameleon/finops/chameleon-finops.yml
  title: ''
  type: FinOps
  url: finops/chameleon-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.chameleon.io/llms.txt
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/chamaeleonidae
- group: company
  title: ''
  type: Blog
  url: https://www.chameleon.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chameleon.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chameleon.io/
- group: other
  title: ''
  type: X
  url: https://x.com/trychameleon
created: '2026-05-08'
description: Chameleon delivers in-app product tours, microsurveys, tooltips, launchers, and product demos to drive activation and feedback.
finops:
- has_sources: true
  method: generated
  name: Chameleon Finops
  primary_unit: ''
  service_category: Product
  slug: chameleon-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chameleon.png
jsonld:
- class_count: 0
  name: Chameleon Context
  property_count: 29
  slug: chameleon-context
layout: provider
modified: '2026-08-08'
name: Chameleon
nav: Providers
network: true
overview: 'Chameleon publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Alert Groups API, Companies API, Deliveries API, and 15 more. Tagged areas include Product, In-App Guidance, Onboarding, Surveys, and Analytics.


  The Chameleon catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Chameleon''s developer surface includes authentication, documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Chameleon Plans Pricing
  plan_count: 1
  slug: chameleon-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Chameleon Rate Limits
  slug: chameleon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Chameleon API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 2
  slug: chameleon-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 31.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.07
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 57.3
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 23.8
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/chameleon/chameleon-2026-06-20T174211.png
security:
- kind: authentication
  name: Chameleon Authentication
  slug: chameleon-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Chameleon Domain Security
  slug: chameleon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Chameleon Trust Center
  slug: chameleon-trust-center
  summary_line: SOC 2, GDPR
slug: chameleon
tags:
- Product
- In-App Guidance
- Onboarding
- Surveys
- Analytics
website: https://www.chameleon.io/
---

---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
api_count: 6
apis:
- baseURL: https://api.bombora.com/reference/v1
  baseurl_source: contract
  description: 'Streams Bombora''s Company Surge intent signals — account-level scores against 18,000+ B2B intent topics — derived from the Bombora Data Cooperative. Subscribers pull weekly Surge scores for monitored '
  name: Bombora Intent API
  phrasing_intents:
  - id: getTopics
    intent: List intent topics
    question: What topics are available for intent targeting?
  - id: getB2cInterest
    intent: List B2C interest attributes
    question: Which B2C interest attributes can I target?
  - id: getB2bInterestGroups
    intent: List B2B interest group attributes
    question: Which B2B interest group attributes exist?
  - id: getDemographicB2bPersonas
    intent: List B2B persona attributes
    question: Which demographic B2B personas can I use?
  phrasing_ops: 4
  slug: bombora-intent-api
- description: Partner API for orchestrating Company Surge reports — create reports with topic, geography, blacklist, and AutoGen options (POST /v4/Surge/Create), list reports (GET /v4/Surge/GetList), and retrieve r
  name: Bombora Company Surge API (v4)
  slug: bombora-company-surge-api
- baseURL: https://api.bombora.com
  baseurl_source: declared
  description: The Accounts API from Bombora — 4 operation(s) for accounts.
  name: Bombora Accounts API
  phrasing_intents:
  - id: updateAccounts
    intent: Add or update accounts in an account list
    question: How do I add new accounts to an account list?
  - id: deleteAccountListByAccountListIdAccounts
    intent: Clear all accounts from a list
    question: How do I empty every company out of a manual account list?
  - id: getAccountListByAccountListIdAccountsDomains
    intent: List the domains in an account list
    question: Which company domains are in my account list?
  - id: postAccountListByAccountListIdAccountsSearch
    intent: Request account data from a list
    question: How do I fetch account data from an account list?
  - id: getAccountListByAccountListIdAccountsSearch
    intent: Get paginated account data from a list
    question: How do I page through the accounts in an account list?
  - id: postAccountListByAccountListIdDeleteAccounts
    intent: Remove accounts from a list
    question: How do I remove specific companies from a manual account list?
  phrasing_ops: 6
  slug: bombora-accounts-api
- baseURL: https://api.bombora.com
  baseurl_source: declared
  description: The Activate API from Bombora — 1 operation(s) for activate.
  name: Bombora Activate API
  phrasing_intents:
  - id: putByDataexchangeByExternalIdByPartnerIdActivate
    intent: Activate a suspended digital audience
    question: How do I turn a suspended digital audience back on?
  phrasing_ops: 1
  slug: bombora-activate-api
- baseURL: https://api.bombora.com
  baseurl_source: declared
  description: The Data API from Bombora — 1 operation(s) for data.
  name: Bombora Data API
  phrasing_intents:
  - id: getData
    intent: Retrieve paginated intent data
    question: How do I page through the intent data I requested?
  - id: postData
    intent: Request intent data by signal definition or topics
    question: How do I request intent data for a specific signal definition?
  phrasing_ops: 2
  slug: bombora-data-api
- baseURL: https://api.bombora.com
  baseurl_source: declared
  description: The Demographic API from Bombora — 4 operation(s) for demographic.
  name: Bombora Demographic API
  phrasing_intents:
  - id: getDemographicFunctionalArea
    intent: List employee functional areas
    question: What functional areas do employees work in?
  - id: getDemographicSeniority
    intent: List employee seniority levels
    question: What seniority levels do employees hold?
  - id: getDemographicProfessionalGroup
    intent: List employee professional groups
    question: What professional groups do employees belong to?
  - id: getDemographicB2bPersonas
    intent: List B2B personas
    question: Which B2B personas identify employees showing positive intent?
  phrasing_ops: 4
  slug: bombora-demographic-api
- baseURL: https://api.bombora.com
  baseurl_source: declared
  description: The Destinations API from Bombora — 4 operation(s) for destinations.
  name: Bombora Destinations API
  phrasing_intents:
  - id: getDestinations
    intent: List webhook destinations
    question: Which webhook destinations have I set up to receive events?
  - id: postDestination
    intent: Create a webhook destination
    question: How do I create a destination for my webhook events?
  - id: getDestinationByDestinationId
    intent: Get a webhook destination
    question: What address and headers does a specific destination use?
  - id: putDestinationByDestinationId
    intent: Replace a webhook destination's address
    question: How do I change the URL a destination posts to?
  - id: deleteDestinationByDestinationId
    intent: Delete a webhook destination
    question: How do I delete a destination I no longer use?
  - id: putDestinationByDestinationIdAuth
    intent: Set a destination's HMAC secret
    question: How do I secure a destination with a HMAC secret?
  phrasing_ops: 6
  slug: bombora-destinations-api
- baseURL: https://api.bombora.com
  baseurl_source: declared
  description: The Digital Audience Builder (DAB) API API from Bombora — 2 operation(s) for digital audience builder (dab) api.
  name: Bombora Digital Audience Builder (DAB) API
  phrasing_intents:
  - id: postByDataexchange
    intent: Create a digital audience
    question: How do I build a custom audience from company surge data?
  - id: getByDataexchangeByExternalIdByPartnerId
    intent: Get a digital audience
    question: What topics and domains does an existing audience have?
  - id: putByDataexchangeByExternalIdByPartnerId
    intent: Update a digital audience
    question: How do I change the end date of an existing audience?
  - id: deleteByDataexchangeByExternalIdByPartnerId
    intent: Delete a digital audience
    question: How do I delete a custom audience?
  phrasing_ops: 4
  slug: bombora-digital-audience-builder-dab-api-api
- baseURL: https://api.bombora.com
  baseurl_source: declared
  description: The Estimate API from Bombora — 1 operation(s) for estimate.
  name: Bombora Estimate API
  phrasing_intents:
  - id: postByDataexchangeEstimate
    intent: Estimate a digital audience's size
    question: How many people in a digital audience match my topics?
  phrasing_ops: 1
  slug: bombora-estimate-api
- baseURL: https://api.bombora.com
  baseurl_source: declared
  description: The Events API from Bombora — 2 operation(s) for events.
  name: Bombora Events API
  phrasing_intents:
  - id: getDestinationByDestinationIdEvents
    intent: List events a webhook destination subscribes to
    question: Which events is a webhook destination subscribed to?
  - id: getDestinationByDestinationIdEventByEventType
    intent: Get one event type's config on a destination
    question: Is a specific event type enabled on a webhook destination?
  - id: putDestinationByDestinationIdEventByEventType
    intent: Enable or disable an event type on a destination
    question: How do I stop a webhook destination from receiving a certain event type?
  - id: deleteDestinationByDestinationIdEventByEventType
    intent: Remove an event type from a destination
    question: How do I unsubscribe a webhook destination from one event type?
  phrasing_ops: 4
  slug: bombora-events-api
- baseURL: https://api.bombora.com
  baseurl_source: declared
  description: The Firmographic API from Bombora — 3 operation(s) for firmographic.
  name: Bombora Firmographic API
  phrasing_intents:
  - id: getFirmographicCompanySize
    intent: List company size attributes
    question: What company size values can I use for firmographics?
  - id: getFirmographicIndustry
    intent: List industry attributes
    question: What industry values can I use for firmographics?
  - id: getFirmographicRevenue
    intent: List company revenue attributes
    question: What company revenue values can I use for firmographics?
  phrasing_ops: 3
  slug: bombora-firmographic-api
- baseURL: https://api.bombora.com
  baseurl_source: declared
  description: The Geographic API from Bombora — 3 operation(s) for geographic.
  name: Bombora Geographic API
  phrasing_intents:
  - id: getGeographicCountry
    intent: List country attributes
    question: Which countries are available for targeting?
  - id: getGeographicState
    intent: List US and Canadian state attributes
    question: What states are available for targeting in the US and Canada?
  - id: getGeographicMetroArea
    intent: List metropolitan area attributes
    question: Which metropolitan areas are available for targeting?
  phrasing_ops: 3
  slug: bombora-geographic-api
- baseURL: https://api.bombora.com
  baseurl_source: declared
  description: The Install Data API from Bombora — 1 operation(s) for install data.
  name: Bombora Install Data API
  phrasing_intents:
  - id: getInstallDataProducts
    intent: List products with install data
    question: Which technologies do we have install data for?
  phrasing_ops: 1
  slug: bombora-install-data-api
- baseURL: https://api.bombora.com
  baseurl_source: declared
  description: The SignalDefinition API from Bombora — 5 operation(s) for signaldefinition.
  name: Bombora Signal Definition API
  phrasing_intents:
  - id: getSignalDefinitionBySignalDefinitionId
    intent: Get one intent signal definition
    question: What keywords and URLs make up a particular intent signal definition?
  - id: putSignalDefinitionBySignalDefinitionId
    intent: Replace a signal definition
    question: How do I update the topics in an existing signal definition?
  - id: deleteSignalDefinitionBySignalDefinitionId
    intent: Delete an intent signal definition
    question: How do I delete an intent signal definition?
  - id: postSignalDefinition
    intent: Create an intent signal definition
    question: How do I create a new intent signal definition from keywords?
  - id: getSignalDefinitions
    intent: List all intent signal definitions
    question: Which intent signal definitions exist in my account?
  - id: getSignalDefinitionBySignalDefinitionIdMetadata
    intent: Get metadata of a signal definition
    question: What metadata is stored on a signal definition?
  - id: putSignalDefinitionBySignalDefinitionIdMetadata
    intent: Update metadata on a signal definition
    question: How do I rename or redescribe an existing signal definition?
  - id: getSignalDefinitionBySignalDefinitionIdProductDefinition
    intent: Get a signal's product definition
    question: What keywords and URLs are in a signal's product definition?
  phrasing_ops: 9
  slug: bombora-signaldefinition-api
- baseURL: https://api.bombora.com
  baseurl_source: declared
  description: The Suspend API from Bombora — 1 operation(s) for suspend.
  name: Bombora Suspend API
  phrasing_intents:
  - id: putByDataexchangeByExternalIdByPartnerIdSuspend
    intent: Suspend a digital audience
    question: How do I pause a digital audience I built in DAB?
  phrasing_ops: 1
  slug: bombora-suspend-api
- baseURL: https://api.bombora.com
  baseurl_source: contract
  description: The Oauth API from Bombora — 1 operation(s) for oauth.
  name: Bombora OAUTH API
  phrasing_intents:
  - id: postOauthToken
    intent: Get a bearer token for the API
    question: How do I get a bearer token to call Bombora's APIs?
  phrasing_ops: 1
  slug: bombora-oauth-api
- baseURL: https://api.bombora.com/account-list/v1
  baseurl_source: contract
  description: The account lists API from Bombora — 2 operation(s) for account lists.
  name: Bombora account lists API
  phrasing_intents:
  - id: getAccountList
    intent: List account lists
    question: What account lists do I have defined?
  - id: postAccountList
    intent: Create an account list
    question: How do I create a new list of accounts?
  - id: getAccountListByAccountListId
    intent: Get an account list
    question: What accounts are in a particular account list?
  - id: putAccountListByAccountListId
    intent: Update an account list
    question: Can I change the specification of an existing account list?
  - id: deleteAccountListByAccountListId
    intent: Delete an account list
    question: How do I delete an account list?
  phrasing_ops: 5
  slug: bombora-account-lists-api
artifact_total: 37
asyncapis:
- description: ''
  name: Bombora Webhooks
  slug: bombora-webhooks
collections:
- collection_type: open
  name: Account List API
  slug: open-bombora-account-list-api
- collection_type: open
  name: Authentication API
  slug: open-bombora-authentication-api
- collection_type: open
  name: Digital Audience Builder (DAB) API
  slug: open-bombora-digital-audience-api
- collection_type: open
  name: Intent API
  slug: open-bombora-intent-api
- collection_type: open
  name: Reference API
  slug: open-bombora-reference-api
- collection_type: open
  name: Webhooks API
  slug: open-bombora-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/bombora/capabilities/bombora-capability-edges.yml
  title: Bombora Business Capability Map
  type: CapabilityMap
  url: capabilities/bombora-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bombora/overlays/bombora-authentication-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bombora-authentication-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bombora/overlays/bombora-account-list-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bombora-account-list-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bombora/overlays/bombora-reference-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bombora-reference-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bombora/overlays/bombora-digital-audience-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bombora-digital-audience-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bombora/overlays/bombora-webhooks-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bombora-webhooks-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/bombora/authentication/bombora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bombora-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bombora/security/bombora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bombora-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bombora.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bombora.com
- group: other
  title: ''
  type: GetStarted
  url: https://developer.bombora.com/get-started
- group: other
  title: ''
  type: APIs
  url: https://developer.bombora.com/apis
- group: other
  title: ''
  type: APIChangePolicy
  url: https://developer.bombora.com/api-change-policy
- group: docs
  title: ''
  type: PartnerDocs
  url: https://bombora-partners.atlassian.net/wiki/spaces/DOC/overview
- group: other
  title: ''
  type: CustomerResourceCenter
  url: https://customers.bombora.com
- group: other
  title: ''
  type: CompanySurge
  url: https://bombora.com/company-surge-intent-data
- group: build
  title: ''
  type: Integrations
  url: https://bombora.com/integrations
- group: company
  title: ''
  type: AboutUs
  url: https://bombora.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://bombora.com/careers
- group: commercial
  title: ''
  type: Privacy
  url: https://bombora.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bombora.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bombora
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/bomboradata
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@BomboraNYC
- group: company
  title: ''
  type: Blog
  url: https://bombora.com/feed/
- group: build
  href: https://artifacts.apis.io/bombora/packages/bombora-packages.yml
  title: ''
  type: Packages
  url: packages/bombora-packages.yml
- group: agent
  href: https://artifacts.apis.io/bombora/well-known/bombora-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bombora-well-known.yml
- group: agent
  href: https://artifacts.apis.io/bombora/mcp/bombora-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bombora-mcp.yml
- group: build
  href: https://artifacts.apis.io/bombora/mcp/bombora-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bombora-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bombora/llms/bombora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bombora-llms.txt
- group: design
  href: https://artifacts.apis.io/bombora/conformance/bombora-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bombora-conformance.yml
- group: design
  href: https://artifacts.apis.io/bombora/errors/bombora-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bombora-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bombora/lifecycle/bombora-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bombora-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.bombora.com/api-change-policy
- group: design
  href: https://artifacts.apis.io/bombora/conventions/bombora-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bombora-conventions.yml
- group: operate
  href: https://artifacts.apis.io/bombora/changelog/bombora-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bombora-changelog.yml
- group: design
  href: https://artifacts.apis.io/bombora/data-model/bombora-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bombora-data-model.yml
- group: design
  href: https://artifacts.apis.io/bombora/asyncapi/bombora-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bombora-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/bombora/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bombora/plans/bombora-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bombora-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bombora/rate-limits/bombora-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bombora-rate-limits.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bombora.com/docs/intent-api/1/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.bombora.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.bombora.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://bombora.com/customer-support-forms/
- group: start
  title: ''
  type: SignUp
  url: https://developer.bombora.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bomboradata
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bombora.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/bombora/terms/bombora-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bombora-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bombora/privacy/bombora-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bombora-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/bombora/deprecation/bombora-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/bombora-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/bombora/eligibility/bombora-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bombora-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bombora/ai-preferences/bombora-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bombora-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bombora/data-license/bombora-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bombora-data-license.yml
created: '2026-05-25'
description: 'Bombora is a New York-based B2B data company that provides intent data and identity solutions used by marketing, sales, and ad-tech teams to identify in-market accounts and personalize outreach. Its flagship product, Company Surge, aggregates anonymous content-consumption signals from a cooperative of more than 5,000 B2B publishers and scores accounts against 18,000+ B2B intent topics to surface organizations actively researching specific products, services, and categories. Beyond Company Surge, Bombora offers Identity and Enrichment for first-party visitor resolution, Digital Audiences for activation across DSPs and walled gardens, Campaign Measurement for B2B attribution, and an Insights Suite that combines intent, visitor, and engagement signals. Bombora runs an Apigee Integrated Developer Portal at developer.bombora.com that publishes six OpenAPI 3.0 documents anonymously — Intent, Reference, Account List, Digital Audience Builder, Webhooks, and Authentication — covering
  54 operations on api.bombora.com, all secured with OAuth 2.0 client credentials exchanged for a bearer JWT at POST /oauth/token. A separate legacy partner Company Surge API (v4) runs on sentry.bombora.com with HTTP Basic auth and a documented 60 calls-per-minute-per-endpoint limit. Credentials are not self-service: the portal is SAML-only and restricted to existing Bombora customers, the Intent and Digital Audience products require manual per-application approval, and no pricing is published — commercial access is sold via annual contracts. Bombora integrates broadly with the B2B revenue stack, including Salesforce, HubSpot, LinkedIn, 6sense, Demandbase, Apollo, ZoomInfo, Dun and Bradstreet, Snowflake, and Adobe Experience Platform, and is profiled here for its role as the dominant supplier of cooperative-sourced B2B intent data.'
finops:
- has_sources: true
  method: derived
  name: Bombora Finops
  primary_unit: ''
  service_category: ''
  slug: bombora-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bombora.png
layout: provider
mcp_servers:
- description: Remote MCP server at bombora.com over HTTP requiring OAuth.
  name: Bombora MCP Server
  slug: bombora-wp-mcp
modified: '2026-08-13'
name: Bombora
nav: Providers
network: true
overview: 'Bombora publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Intent API, Accounts API, Activate API, and 14 more. Tagged areas include Intent Data, B2B Intent, Company Surge, Account Based Marketing, and Sales Intelligence.


  The Bombora catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Bombora''s developer surface includes authentication, privacy policy, YouTube channel, engineering blog, changelog, documentation, API reference, and 47 more developer resources.'
plans:
- name: Bombora Plans Pricing
  plan_count: 0
  slug: bombora-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Bombora Rate Limits
  slug: bombora-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Bombora API Rules
  rule_count: 55
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 11
  slug: bombora-rules
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 44.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.02
  coverage:
    artifact_dirs: 39
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 60.5
    developer_ergonomics: 29.7
    discoverability: 80.0
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/bombora/bombora-2026-06-20T173557.png
security:
- kind: authentication
  name: Bombora Authentication
  slug: bombora-authentication
  summary_line: http/oauth2-client-credentials · 1 scheme
- kind: domain-security
  name: Bombora Domain Security
  slug: bombora-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 6
skills:
- name: Build and maintain a Bombora account list
  slug: bombora-account-lists
  url: https://artifacts.apis.io/bombora/skills/bombora-account-lists.md
- name: Authenticate against the Bombora APIs
  slug: bombora-authenticate
  url: https://artifacts.apis.io/bombora/skills/bombora-authenticate.md
- name: Build, estimate and activate a Bombora digital audience
  slug: bombora-digital-audience
  url: https://artifacts.apis.io/bombora/skills/bombora-digital-audience.md
- name: Resolve Bombora reference attributes
  slug: bombora-reference-data
  url: https://artifacts.apis.io/bombora/skills/bombora-reference-data.md
- name: Define a Bombora intent signal and pull its data
  slug: bombora-signal-definition-and-intent
  url: https://artifacts.apis.io/bombora/skills/bombora-signal-definition-and-intent.md
- name: Receive Bombora events over webhooks
  slug: bombora-webhook-destinations
  url: https://artifacts.apis.io/bombora/skills/bombora-webhook-destinations.md
slug: bombora
tags:
- Intent Data
- B2B Intent
- Company Surge
- Account Based Marketing
- Sales Intelligence
- Marketing Intelligence
- Identity Resolution
- Audience Activation
- Data Cooperative
- Webhook
- Reference Data
- AdTech
- MarTech
- B2B
- Account Lists
- Digital Audience Builder
- OpenAPI
website: https://bombora.com
---

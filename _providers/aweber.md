---
access_model:
  confidence: high
  label: Self-serve signup, free developer account, paid customer account
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - https://www.aweber.com/pricing.htm
  - https://labs.aweber.com
  - authentication
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 1
  name: AWeber Agentic Access
  operation_count: 57
  slug: aweber-agentic-access
  summary_line: 57 operations · 19 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL: https://api.aweber.com/1.0
  baseurl_source: declared
  description: The Accounts API from AWeber — 2 operations for listing the accounts an access token can reach and reading a single account, the root of the AWeber resource hierarchy.
  name: AWeber Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List the accounts my token can access
    question: Which AWeber accounts does my access token have access to?
  - id: getAccountsByAccountId
    intent: Get details of one account
    question: What details are stored for a single account, like its links to lists and integrations?
  phrasing_ops: 2
  slug: aweber-accounts-api
- baseURL: https://api.aweber.com/1.0
  baseurl_source: declared
  description: The Broadcasts API from AWeber — 10 operations for creating, updating, scheduling, cancelling and deleting broadcast emails on a list, plus reading opens and clicks.
  name: AWeber Broadcasts API
  phrasing_intents:
  - id: getAccountsByAccountIdListsByListIdBroadcasts
    intent: List a list's broadcasts by status
    question: Which broadcast emails are currently scheduled to go out to my list?
  - id: postAccountsByAccountIdListsByListIdBroadcasts
    intent: Create a broadcast draft
    question: How do I create a new broadcast email draft for my AWeber list?
  - id: getAccountsByAccountIdListsByListIdBroadcastsByBroadcastId
    intent: Get one broadcast message
    question: What subject and content does a specific broadcast have?
  - id: putAccountsByAccountIdListsByListIdBroadcastsByBroadcastId
    intent: Replace the content of a broadcast draft
    question: Can I edit a broadcast draft after I've created it through the API?
  - id: deleteAccountsByAccountIdListsByListIdBroadcastsByBroadcastId
    intent: Delete a broadcast draft
    question: How do I delete a broadcast draft I no longer need?
  - id: postAccountsByAccountIdListsByListIdBroadcastsByBroadcastIdCancel
    intent: Cancel a scheduled broadcast
    question: Can I stop a broadcast that's scheduled but hasn't been sent yet?
  - id: getAccountsByAccountIdListsByListIdBroadcastsTotal
    intent: Count broadcasts in a given status
    question: How many sent broadcasts does my list have in total?
  - id: postAccountsByAccountIdListsByListIdBroadcastsByBroadcastIdSchedule
    intent: Schedule a broadcast to send
    question: How do I set a send time for a broadcast draft?
  phrasing_ops: 10
  slug: aweber-broadcasts-api
- baseURL: https://api.aweber.com/1.0
  baseurl_source: declared
  description: The Campaigns API from AWeber — 5 operations for reading follow-up and broadcast campaigns on a list and their aggregate statistics.
  name: AWeber Campaigns API
  phrasing_intents:
  - id: getAccountsByAccountIdListsByListIdCampaigns
    intent: List all campaigns on a list
    question: What followup and broadcast campaigns exist on my list?
  - id: getAccountsByAccountIdListsByListIdCampaignsByCampaignType}{campaignId
    intent: Get one followup or broadcast campaign
    question: Can I pull up a single followup message by its campaign ID?
  - id: getAccountsByAccountIdListsByListIdCampaigns?wsOp=find
    intent: Find campaigns of one type
    question: Can I filter my list's campaigns to only followups or only broadcasts?
  - id: getAccountsByAccountIdListsByListIdCampaignsB{campaignId}Stats
    intent: List statistics for a broadcast campaign
    question: What performance statistics are available for a sent broadcast campaign?
  - id: getAccountsByAccountIdListsByListIdCampaignsB{campaignId}StatsByStatsId
    intent: Get one statistic for a broadcast campaign
    question: Can I read a single named statistic for a broadcast instead of the whole set?
  phrasing_ops: 5
  slug: aweber-campaigns-api
- baseURL: https://api.aweber.com/1.0
  baseurl_source: declared
  description: The Custom Fields API from AWeber — 5 operations for creating, reading, renaming and deleting the custom subscriber fields defined on a list.
  name: AWeber Custom Fields API
  phrasing_intents:
  - id: getAccountsByAccountIdListsByListIdCustomFields
    intent: List a list's custom fields
    question: What custom fields are set up on my subscriber list?
  - id: postAccountsByAccountIdListsByListIdCustomFields
    intent: Add a custom field to a list
    question: How do I add a new custom field, like a birthday, to my list?
  - id: getAccountsByAccountIdListsByListIdCustomFieldsByCustomFieldId
    intent: Get one custom field
    question: What are the settings of one particular custom field?
  - id: patchAccountsByAccountIdListsByListIdCustomFieldsByCustomFieldId
    intent: Rename or update a custom field
    question: Can I rename an existing custom field?
  - id: deleteAccountsByAccountIdListsByListIdCustomFieldsByCustomFieldId
    intent: Delete a custom field
    question: How do I remove a custom field I no longer use?
  phrasing_ops: 5
  slug: aweber-custom-fields-api
- baseURL: https://api.aweber.com/1.0
  baseurl_source: declared
  description: The Landing Pages API from AWeber — 2 operations for reading the landing pages attached to a list.
  name: AWeber Landing Pages API
  phrasing_intents:
  - id: getAccountsByAccountIdListsByListIdLandingPages
    intent: List a list's landing pages
    question: What landing pages are attached to my subscriber list?
  - id: getAccountsByAccountIdListsByListIdLandingPagesByLandingPageId
    intent: Get one landing page
    question: What information is available for a single landing page?
  phrasing_ops: 2
  slug: aweber-landing-pages-api
- baseURL: https://api.aweber.com/1.0
  baseurl_source: declared
  description: The Lists API from AWeber — 4 operations for listing and finding the email lists on an account and reading the tags applied on a list.
  name: AWeber Lists API
  phrasing_intents:
  - id: getAccountsByAccountIdLists
    intent: List all subscriber lists in an account
    question: What subscriber lists do I have in my account?
  - id: getAccountsByAccountIdListsByListId
    intent: Get one subscriber list
    question: What settings and subscriber totals does one list have?
  - id: getAccountsByAccountIdLists?wsOp=find
    intent: Find a list by name
    question: How do I find a list's ID when I only know its name?
  - id: getAccountsByAccountIdListsByListIdTags
    intent: Get the most popular tags on a list
    question: Which tags are used most often on my list's subscribers?
  phrasing_ops: 4
  slug: aweber-lists-api
- baseURL: https://api.aweber.com/1.0
  baseurl_source: declared
  description: The Segments API from AWeber — 2 operations for reading the saved segments defined on a list.
  name: AWeber Segments API
  phrasing_intents:
  - id: getAccountsByAccountIdListsByListIdSegments
    intent: List a list's segments
    question: What saved segments exist on my subscriber list?
  - id: getAccountsByAccountIdListsByListIdSegmentsBySegmentId
    intent: Get one segment
    question: What details are stored for a single segment?
  phrasing_ops: 2
  slug: aweber-segments-api
- baseURL: https://api.aweber.com/1.0
  baseurl_source: declared
  description: The Subscribers API from AWeber — 12 operations for adding, reading, updating, moving, searching and deleting subscribers on a list, reading subscriber activity, and recording tracked purchases.
  name: AWeber Subscribers API
  phrasing_intents:
  - id: getAccountsByAccountIdListsByListIdSubscribers
    intent: List subscribers on a list
    question: Who is subscribed to my list, oldest signups first?
  - id: postAccountsByAccountIdListsByListIdSubscribers
    intent: Add a subscriber to a list
    question: How do I add a new email subscriber to my AWeber list?
  - id: patchAccountsByAccountIdListsByListIdSubscribers
    intent: Update a subscriber found by email address
    question: Can I update a subscriber's details using their email address instead of their ID?
  - id: deleteAccountsByAccountIdListsByListIdSubscribers
    intent: Delete a subscriber by email address
    question: How do I permanently delete a subscriber when I only have their email address?
  - id: patchAccountsByAccountIdListsByListIdSubscribersBySubscriberId
    intent: Update a subscriber by ID
    question: Can I add or remove tags on a subscriber when I know their subscriber ID?
  - id: deleteAccountsByAccountIdListsByListIdSubscribersBySubscriberId
    intent: Delete a subscriber by ID
    question: How do I delete a subscriber and their history using their subscriber ID?
  - id: getAccountsByAccountIdListsByListIdSubscribersBySubscriberId
    intent: Get one subscriber by ID
    question: What details are stored for one subscriber, like tags and custom fields?
  - id: postAccountsByAccountIdListsByListIdSubscribersBySubscriberId
    intent: Move a subscriber to another list
    question: Can I move a subscriber from one list to another without sending a new confirmation email?
  phrasing_ops: 12
  slug: aweber-subscribers-api
- baseURL: https://api.aweber.com/1.0
  baseurl_source: declared
  description: 'The Integrations API from AWeber — 2 operations for reading the third-party integrations (PayPal, Shopify, WordPress, Facebook and the rest of the 750+ app catalog) connected to an AWeber account and '
  name: AWeber Integrations API
  phrasing_intents:
  - id: getAccountsByAccountIdIntegrations
    intent: List connected integrations
    question: Which integrations like Facebook, Twitter, PayPal or Shopify are connected to my account?
  - id: getAccountsByAccountIdIntegrationsByIntegrationId
    intent: Get one connected integration
    question: What details are stored for a single connected integration?
  phrasing_ops: 2
  slug: aweber-integrations-api
- baseURL: https://api.aweber.com/1.0
  baseurl_source: declared
  description: '### What is it? Beta endpoints are early-access versions of the upcoming v2 API that provide developers with a preview of new features and changes before the official v2 release. These endpoints are a'
  name: AWeber Beta Endpoints API
  phrasing_intents:
  - id: getBroadcastLinksAnalytics
    intent: Report link clicks or pageviews for a broadcast
    question: Which links in my AWeber broadcast email got the most clicks?
  phrasing_ops: 1
  slug: aweber-beta-endpoints-api
- baseURL: https://api.aweber.com/1.0
  baseurl_source: declared
  description: The OAuth 1.0a Reference API from AWeber — 2 operation(s) for oauth 1.0a reference.
  name: AWeber OAuth 1.0a Reference API
  phrasing_intents:
  - id: postOauthRequestToken
    intent: Get an OAuth 1.0a request token
    question: What's the first step of the OAuth 1.0a flow for an AWeber integration?
  - id: postOauthAccessToken
    intent: Exchange a request token for an access token
    question: How do I turn an authorized OAuth 1.0a request token into an access token?
  phrasing_ops: 2
  slug: aweber-oauth-1-0a-reference-api
- baseURL: https://api.aweber.com/1.0
  baseurl_source: declared
  description: These endpoints are used to authenticate with the api. The AWeber API uses the OAuth 2.0 model to handle authentication. OAuth is a standardized way for services to grant permission on a user's behalf
  name: AWeber OAuth 2.0 Reference API
  phrasing_intents:
  - id: postOauth2Token
    intent: Get or refresh an OAuth 2.0 access token
    question: How do I exchange an authorization code for an OAuth 2.0 access token?
  - id: postOauth2Revoke
    intent: Revoke an access or refresh token
    question: How do I revoke a token when a user disconnects my integration?
  phrasing_ops: 2
  slug: aweber-oauth-2-0-reference-api
- baseURL: https://api.aweber.com/1.0
  baseurl_source: declared
  description: '### What is it? Represents the collection of sign-up forms associated with the AWeber Customer Account''s lists. Webforms are sets of customized HTML and javascript that are used to put up a sign-up fo'
  name: AWeber Webforms API
  phrasing_intents:
  - id: getAccounts{accountId}?wsOp=getWebForms
    intent: List webforms across all lists in an account
    question: Can I get every signup webform on my account at once, across all lists?
  - id: getAccounts{accountId}?wsOp=getWebFormSplitTests
    intent: List webform split tests across an account
    question: Which webform split tests are running anywhere on my account?
  - id: getAccountsByAccountIdListsByListIdWebForms
    intent: List webforms on one list
    question: Which signup forms feed subscribers into one specific list?
  - id: getAccountsByAccountIdListsByListIdWebFormsByWebformId
    intent: Get one webform on a list
    question: What are the details and stats of one particular signup form?
  - id: getAccountsByAccountIdListsByListIdWebFormSplitTests
    intent: List webform split tests on one list
    question: What form split tests are set up on a single list?
  - id: getAccountsByAccountIdListsByListIdWebFormSplitTestsBySplitTestId
    intent: Get one webform split test
    question: What are the settings of one specific webform split test?
  - id: getAccountsByAccountIdListsByListIdWebFormSplitTestsBySplitTestIdComponents
    intent: List the forms inside a split test
    question: Which webform variants are competing in my split test?
  - id: getAccountsByAccountIdListsByListIdWebFormSplitTestsBySplitTestIdComponentsBySplitTestComponentId
    intent: Get one component of a split test
    question: What are the details of a single variant within a form split test?
  phrasing_ops: 8
  slug: aweber-webforms-api
artifact_total: 43
asyncapis:
- description: ''
  name: Aweber Webhooks
  slug: aweber-webhooks
collections:
- collection_type: open
  name: AWeber Accounts API
  slug: open-aweber-accounts-api
- collection_type: open
  name: AWeber Authentication API
  slug: open-aweber-authentication-api
- collection_type: open
  name: AWeber Beta API
  slug: open-aweber-beta-api
- collection_type: open
  name: AWeber Broadcasts API
  slug: open-aweber-broadcasts-api
- collection_type: open
  name: AWeber Campaigns API
  slug: open-aweber-campaigns-api
- collection_type: open
  name: AWeber Custom Fields API
  slug: open-aweber-custom-fields-api
- collection_type: open
  name: AWeber Integrations API
  slug: open-aweber-integrations-api
- collection_type: open
  name: AWeber Landing Pages API
  slug: open-aweber-landing-pages-api
- collection_type: open
  name: AWeber Lists API
  slug: open-aweber-lists-api
- collection_type: open
  name: AWeber Segments API
  slug: open-aweber-segments-api
- collection_type: open
  name: AWeber Subscribers API
  slug: open-aweber-subscribers-api
- collection_type: open
  name: AWeber Web Forms API
  slug: open-aweber-web-forms-api
- collection_type: open
  name: AWeber REST API
  slug: open-aweber
common:
- group: other
  href: https://artifacts.apis.io/aweber/capabilities/aweber-capability-edges.yml
  title: AWeber Business Capability Map
  type: CapabilityMap
  url: capabilities/aweber-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aweber/agentic-access/aweber-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aweber-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/aweber/security/aweber-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aweber-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aweber/security/aweber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aweber-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/aweber/authentication/aweber-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aweber-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aweber/scopes/aweber-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aweber-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.aweber.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.aweber.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://labs.aweber.com
- group: start
  title: ''
  type: SignUp
  url: https://www.aweber.com/signup.htm
- group: start
  title: ''
  type: Login
  url: https://www.aweber.com/login.htm
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aweber.com/pricing.htm
- group: operate
  title: ''
  type: Support
  url: https://help.aweber.com
- group: company
  title: ''
  type: Blog
  url: https://blog.aweber.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aweber.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aweber.com/service-agreement.htm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aweber.com/privacy.htm
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aweber
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/aweber/AWeber-API-Python-Library
- group: build
  title: ''
  type: PHP SDK
  url: https://github.com/aweber/AWeber-API-PHP-Library
- group: build
  title: ''
  type: Ruby SDK
  url: https://github.com/aweber/AWeber-API-Ruby-Library
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/aweber-api
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/aweber
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/AWeber
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aweber
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/AWeber
- group: agent
  href: https://artifacts.apis.io/aweber/mcp/aweber-mcp.yml
  title: MCP Server (candidate — no server is published)
  type: MCPServer
  url: mcp/aweber-mcp.yml
- group: build
  href: https://artifacts.apis.io/aweber/packages/aweber-packages.yml
  title: ''
  type: Packages
  url: packages/aweber-packages.yml
- group: build
  href: https://artifacts.apis.io/aweber/packages/aweber-packages.yml
  title: ''
  type: SDKs
  url: packages/aweber-packages.yml
- group: agent
  href: https://artifacts.apis.io/aweber/llms/aweber-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aweber-llms.txt
- group: other
  href: https://artifacts.apis.io/aweber/overlays/aweber-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aweber-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/aweber/conformance/aweber-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aweber-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.aweber.com/dpst.htm
- group: design
  href: https://artifacts.apis.io/aweber/errors/aweber-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aweber-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aweber/lifecycle/aweber-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aweber-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aweber/conventions/aweber-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aweber-conventions.yml
- group: operate
  href: https://artifacts.apis.io/aweber/changelog/aweber-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aweber-changelog.yml
- group: design
  href: https://artifacts.apis.io/aweber/data-model/aweber-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aweber-data-model.yml
- group: design
  href: https://artifacts.apis.io/aweber/asyncapi/aweber-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/aweber-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/aweber/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/aweber/plans/aweber-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aweber-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aweber/rate-limits/aweber-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aweber-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/aweber/security/aweber-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aweber-vulnerability-disclosure.yml
- group: commercial
  title: Developer Terms of Service
  type: TermsOfService
  url: https://labs.aweber.com/docs/tos
- group: commercial
  title: Legal
  type: Legal
  url: https://www.aweber.com/legal.htm
- group: other
  title: Anti-Spam Policy
  type: AcceptableUsePolicy
  url: https://www.aweber.com/antispam.htm
- group: operate
  title: Knowledge Base
  type: HelpCenter
  url: https://docs.aweber.com/api
- group: operate
  title: AWeber Community
  type: Community
  url: https://community.aweber.com/
- group: company
  title: Developer Newsletter Archive
  type: Newsletter
  url: https://archive.aweber.com/awlabs
- group: build
  title: Code Samples
  type: Examples
  url: https://github.com/aweber/public-api-examples
- group: commercial
  href: https://artifacts.apis.io/aweber/terms/aweber-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aweber-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aweber/privacy/aweber-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aweber-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aweber/compliance/aweber-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aweber-compliance.yml
- group: other
  href: https://artifacts.apis.io/aweber/eligibility/aweber-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aweber-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aweber/ai-preferences/aweber-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aweber-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aweber/data-license/aweber-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aweber-data-license.yml
created: '2026-05-11'
description: AWeber is an email marketing and automation platform for small businesses, creators, and entrepreneurs providing email broadcasts, drip campaigns, landing pages, sign-up forms, and subscriber management. The AWeber REST API at api.aweber.com offers full programmatic access to lists, subscribers, broadcasts, campaigns, custom fields, segments, and tags using OAuth 2.0 authentication.
finops:
- has_sources: true
  method: derived
  name: AWeber Finops
  primary_unit: account
  service_category: ''
  slug: aweber-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aweber.png
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 35 tools listed. A candidate, not confirmed as published by the provider.
  name: MCP Server (candidate — no server is published)
  slug: aweber
modified: '2026-08-13'
name: AWeber
nav: Providers
network: true
overview: 'AWeber publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Accounts API, Broadcasts API, Campaigns API, and 10 more. Tagged areas include Email Marketing, Marketing Automation, Email, Newsletters, and Subscribers.


  The AWeber catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AWeber''s developer surface includes authentication, documentation, signup flow, pricing, support, engineering blog, YouTube channel, and 49 more developer resources.'
plans:
- name: AWeber Plans Pricing
  plan_count: 3
  slug: aweber-plans-pricing
- name: AWeber Price Estimates
  plan_count: 0
  slug: aweber-price-estimates
random_paper: 30
rate_limits:
- limit_count: 1
  name: AWeber Rate Limits
  slug: aweber-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: AWeber API Rules
  rule_count: 68
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 18
  slug: aweber-rules
scopes:
- name: AWeber Scopes
  scope_count: 9
  slug: aweber-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: exemplar
  composite: 71.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 20.4
      score: 40.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 67.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.14
  coverage:
    artifact_dirs: 41
    catalog_earned: 67.5
    catalog_earned_first_party: 20.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 60.5
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 61.9
  previous_composite: 71.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 40.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/aweber/aweber-2026-06-20T172736.png
security:
- kind: authentication
  name: AWeber Authentication
  slug: aweber-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: AWeber Domain Security
  slug: aweber-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AWeber Vulnerability Disclosure
  slug: aweber-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: AWeber Trust Center
  slug: aweber-trust-center
  summary_line: PCI Security certification, Privacy Shield certification, GDPR
skill_count: 4
skills:
- name: Authorize an AWeber integration
  slug: aweber-authorize-an-integration
  url: https://artifacts.apis.io/aweber/skills/aweber-authorize-an-integration.md
- name: Create and schedule an AWeber broadcast
  slug: aweber-create-and-schedule-broadcast
  url: https://artifacts.apis.io/aweber/skills/aweber-create-and-schedule-broadcast.md
- name: Manage an AWeber subscriber
  slug: aweber-manage-subscriber
  url: https://artifacts.apis.io/aweber/skills/aweber-manage-subscriber.md
- name: Track a purchase in AWeber
  slug: aweber-track-a-purchase
  url: https://artifacts.apis.io/aweber/skills/aweber-track-a-purchase.md
slug: aweber
tags:
- Email Marketing
- Marketing Automation
- Email
- Newsletters
- Subscribers
- Campaigns
- Landing Pages
- Web Forms
- Segments
- Webhook
- OAuth
- Small Business
- Authentication
website: https://www.aweber.com
---

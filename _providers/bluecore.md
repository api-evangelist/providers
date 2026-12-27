---
access_model:
  confidence: high
  label: Contact sales
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.bluecore.com/request-a-demo/
  - plans/bluecore-plans-pricing.yml
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    idempotency: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Bluecore Agentic Access
  operation_count: 11
  slug: bluecore-agentic-access
  summary_line: 11 operations · 7 acting
api_count: 2
apis:
- baseURL: https://a.bluecore.com/api
  baseurl_source: declared
  description: The Authn API from Bluecore — 1 operation(s) for authn.
  name: Bluecore Authn API
  phrasing_intents:
  - id: Authn_GetAccessToken
    intent: Get an access token for the API
    question: How do I get an access token for the Bluecore API?
  phrasing_ops: 1
  slug: bluecore-authn-api
- baseURL: https://a.bluecore.com/api
  baseurl_source: declared
  description: The CampaignsAPIPublic API from Bluecore — 1 operation(s) for campaignsapipublic.
  name: Bluecore CampaignsAPIPublic API
  phrasing_intents:
  - id: CampaignsAPIPublic_CreateDirectSendCampaign
    intent: Create a direct send campaign
    question: How do I create a direct send campaign for a namespace?
  phrasing_ops: 1
  slug: bluecore-campaignsapipublic-api
- baseURL: https://a.bluecore.com/api
  baseurl_source: declared
  description: The Direct send API from Bluecore — 1 operation(s) for direct send.
  name: Bluecore Direct send API
  phrasing_intents:
  - id: DirectSend_Send
    intent: Send direct messages to shoppers
    question: How do I send a direct message to a shopper?
  phrasing_ops: 1
  slug: bluecore-direct-send-api
- baseURL: https://a.bluecore.com/api
  baseurl_source: declared
  description: The Eligibility API from Bluecore — 2 operation(s) for eligibility.
  name: Bluecore Eligibility API
  phrasing_intents:
  - id: Eligibility_Get
    intent: Check a customer's eligibility status
    question: Is a particular shopper eligible to receive marketing messages?
  - id: Eligibility_Update
    intent: Update a shopper's eligibility status
    question: How do I mark a shopper as unsubscribed?
  phrasing_ops: 2
  slug: bluecore-eligibility-api
- baseURL: https://a.bluecore.com/api
  baseurl_source: declared
  description: The Profile API from Bluecore — 1 operation(s) for profile.
  name: Bluecore Profile API
  phrasing_intents:
  - id: Profile_Get
    intent: Look up a shopper's profile
    question: How do I find a shopper's profile by email?
  - id: Profile_CreateOrUpdate
    intent: Create or update a shopper profile
    question: How do I create a shopper profile with attributes?
  phrasing_ops: 2
  slug: bluecore-profile-api
- baseURL: https://a.bluecore.com/api
  baseurl_source: declared
  description: The Transactional API from Bluecore — 1 operation(s) for transactional.
  name: Bluecore Transactional API
  phrasing_intents:
  - id: Transactional_Get
    intent: Check a transactional message's status
    question: Has the transactional message I sent gone through?
  - id: Transactional_Send
    intent: Send a transactional message
    question: How do I send a transactional message to a customer?
  phrasing_ops: 2
  slug: bluecore-transactional-api
- description: Bluecore's event-ingestion API - POST shopper behaviour and identity events (viewed_product, search, add_to_cart, remove_from_cart, wishlist, purchase, customer_patch, identify, optin, unsubscribe, pl
  name: Bluecore Events API
  slug: bluecore-events-api
- baseURL: https://api.bluecore.com/email
  baseurl_source: contract
  description: The GET STATUS API from Bluecore — 1 operation(s) for get status.
  name: Bluecore GET STATUS API
  phrasing_intents:
  - id: getStatusV1ByNamespaceByConversationId
    intent: Check an email delivery attempt
    question: Did the email I sent to a customer actually get delivered?
  phrasing_ops: 1
  slug: bluecore-get-status-api
- baseURL: https://api.bluecore.com/email
  baseurl_source: contract
  description: The SEND EMAIL API from Bluecore — 1 operation(s) for send email.
  name: Bluecore SEND EMAIL API
  phrasing_intents:
  - id: postSendV1ByNamespace
    intent: Send a transactional or real-time welcome email
    question: How do I send a one-off transactional email to a customer?
  phrasing_ops: 1
  slug: bluecore-send-email-api
arazzos:
- description: Authenticate, upsert a Customer Profile, opt them into marketing, send a transactional message with an idempotency key, and read its delivery status.
  name: Onboard a Bluecore customer and send a transactional message
  slug: bluecore-onboard-and-message.arazzo
artifact_total: 46
asyncapis:
- description: ''
  name: Bluecore Events
  slug: bluecore-events
collections:
- collection_type: open
  name: Bluecore Authn API
  slug: open-bluecore-authn-api
- collection_type: open
  name: Bluecore Authn CampaignsAPIPublic API
  slug: open-bluecore-campaignsapipublic-api
- collection_type: open
  name: Bluecore Authn Direct send API
  slug: open-bluecore-direct-send-api
- collection_type: open
  name: Bluecore Authn Eligibility API
  slug: open-bluecore-eligibility-api
- collection_type: open
  name: Bluecore Authn Profile API
  slug: open-bluecore-profile-api
- collection_type: open
  name: Bluecore Authn Transactional API
  slug: open-bluecore-transactional-api
common:
- group: design
  href: https://artifacts.apis.io/bluecore/rules/bluecore-rules.yml
  title: ''
  type: Spectral
  url: rules/bluecore-rules.yml
- group: design
  href: https://artifacts.apis.io/bluecore/json-ld/bluecore-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bluecore-context.jsonld
- group: design
  href: https://artifacts.apis.io/bluecore/vocabulary/bluecore-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bluecore-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/bluecore/lifecycle/bluecore-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bluecore-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/bluecore/hosts/bluecore-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluecore-hosts.yml
- group: build
  href: https://artifacts.apis.io/bluecore/integrations/bluecore-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bluecore-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bluecore/vendors/bluecore-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bluecore-vendors.yml
- group: company
  href: https://www.bluecore.com/press/insider-one-acquires-bluecore/
  title: ''
  type: Newsroom
  url: https://www.bluecore.com/press/insider-one-acquires-bluecore/?utm_source=medium&utm_medium=website&utm_campaign=bluecore-acquisition&utm_content=bluecore-sharing&utm_term=website-announcement
- group: other
  href: https://artifacts.apis.io/bluecore/capabilities/bluecore-capability-edges.yml
  title: Bluecore Business Capability Map
  type: CapabilityMap
  url: capabilities/bluecore-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bluecore/overlays/bluecore-transactional-legacy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bluecore-transactional-legacy-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bluecore/well-known/bluecore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bluecore-well-known.yml
- group: other
  href: https://artifacts.apis.io/bluecore/well-known/bluecore-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/bluecore-openid-configuration.json
- group: commercial
  href: https://artifacts.apis.io/bluecore/plans/bluecore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bluecore-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bluecore/components/bluecore-components.yml
  title: ''
  type: Components
  url: components/bluecore-components.yml
- group: other
  href: https://artifacts.apis.io/bluecore/asyncapi/bluecore-events.yml
  title: ''
  type: EventCatalog
  url: asyncapi/bluecore-events.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TriggerMail
- group: agent
  href: https://artifacts.apis.io/bluecore/llms/bluecore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bluecore-llms.txt
- group: auth
  href: https://artifacts.apis.io/bluecore/security/bluecore-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bluecore-trust-center.yml
- group: other
  href: https://artifacts.apis.io/bluecore/overlays/bluecore-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bluecore-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.bluecore.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.bluecore.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.bluecore.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.bluecore.com/
- group: auth
  href: https://artifacts.apis.io/bluecore/authentication/bluecore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bluecore-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bluecore/scopes/bluecore-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bluecore-scopes.yml
- group: design
  href: https://artifacts.apis.io/bluecore/conventions/bluecore-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bluecore-conventions.yml
- group: design
  href: https://artifacts.apis.io/bluecore/conventions/bluecore-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bluecore-conventions.yml
- group: operate
  href: https://artifacts.apis.io/bluecore/rate-limits/bluecore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bluecore-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bluecore/errors/bluecore-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bluecore-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bluecore/data-model/bluecore-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bluecore-data-model.yml
- group: design
  href: https://artifacts.apis.io/bluecore/conformance/bluecore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bluecore-conformance.yml
- group: design
  href: https://artifacts.apis.io/bluecore/lifecycle/bluecore-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bluecore-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://bluecore.statuspage.io/
- group: operate
  href: https://artifacts.apis.io/bluecore/changelog/bluecore-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bluecore-changelog.yml
- group: agent
  href: https://artifacts.apis.io/bluecore/mcp/bluecore-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bluecore-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bluecore/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bluecore/arazzo/bluecore-onboard-and-message.arazzo.yml
  title: Onboard a Bluecore customer and send a transactional message
  type: Arazzo
  url: arazzo/bluecore-onboard-and-message.arazzo.yml
- group: agent
  href: https://artifacts.apis.io/bluecore/agentic-access/bluecore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bluecore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bluecore/security/bluecore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluecore-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bluecore/security/bluecore-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bluecore-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bluecore/security/bluecore-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bluecore-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.bluecore.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.bluecore.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.bluecore.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@bluecore.com
- group: company
  title: ''
  type: Blog
  url: https://www.bluecore.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.bluecore.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bluecore.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bluecore.com/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://bluecore.com
- group: commercial
  href: https://artifacts.apis.io/bluecore/terms/bluecore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bluecore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bluecore/privacy/bluecore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bluecore-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bluecore/eligibility/bluecore-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bluecore-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bluecore/ai-preferences/bluecore-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bluecore-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bluecore/data-license/bluecore-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bluecore-data-license.yml
created: '2026-07-17'
description: Bluecore is a retail marketing technology platform that unifies shopper identity, behavior, and product data into a customer data platform with 20+ predictive AI models, cross-channel experience orchestration (email, SMS, site, paid media), and AI shopping and marketing agents. Its public developer API (developers.bluecore.com) exposes OAuth 2.0 client-credentials authentication, Customer Profile management, eligibility (consent) management, and Communicate surfaces for transactional and direct-send messaging. Customers include Wayfair, Gap, J.Crew, Lenovo, CVS, and Fender. Backed by Norwest Venture Partners and Techstars. Bluecore's site announces it has been acquired by Insider One (https://www.bluecore.com/press/insider-one-acquires-bluecore/).
finops:
- has_sources: true
  method: derived
  name: Bluecore Finops
  primary_unit: ''
  service_category: ''
  slug: bluecore-finops
  template: true
image: https://www.bluecore.com/wp-content/themes/bluecore/assets/img/favicon.png
json_schemas:
- name: bluecore.api.GetAccessTokenRequest
  property_count: 4
  slug: bluecore-bluecore-api-get-access-token-request
- name: bluecore.api.GetAccessTokenResponse
  property_count: 4
  slug: bluecore-bluecore-api-get-access-token-response
- name: body
  property_count: 6
  slug: bluecore-body
- name: CampaignsAPIPublic_CreateDirectSendCampaign_campaigns.public.CreateDirectSendCampaignRequest
  property_count: 1
  slug: bluecore-campaigns-apipublic-create-direct-send-campaign-campaigns-public-create-direct-send-campaign-request
- name: campaigns.public.DirectSendCampaignResponse
  property_count: 1
  slug: bluecore-campaigns-public-direct-send-campaign-response
- name: ConversationResponse
  property_count: 2
  slug: bluecore-conversation-response
- name: customers.public.CreateOrUpdateResponse
  property_count: 1
  slug: bluecore-customers-public-create-or-update-response
- name: customers.public.GetResponse
  property_count: 1
  slug: bluecore-customers-public-get-response
- name: DirectSend_Send_emailflow.public.SendRequest
  property_count: 2
  slug: bluecore-direct-send-send-emailflow-public-send-request
- name: eligibility.public.GetResponse
  property_count: 1
  slug: bluecore-eligibility-public-get-response
- name: eligibility.public.UpdateResponse
  property_count: 1
  slug: bluecore-eligibility-public-update-response
- name: Eligibility_Update_eligibility.public.UpdateRequest
  property_count: 2
  slug: bluecore-eligibility-update-eligibility-public-update-request
- name: Profile_CreateOrUpdate_customers.public.CreateOrUpdateRequest
  property_count: 3
  slug: bluecore-profile-create-or-update-customers-public-create-or-update-request
- name: transactional_api.public.GetResponse
  property_count: 1
  slug: bluecore-transactional-api-public-get-response
- name: transactional_api.public.SendResponse
  property_count: 1
  slug: bluecore-transactional-api-public-send-response
- name: Transactional_Send_transactional_api.public.SendRequest
  property_count: 1
  slug: bluecore-transactional-send-transactional-api-public-send-request
jsonld:
- class_count: 24
  name: Bluecore Context
  property_count: 41
  slug: bluecore-context
layout: provider
modified: '2026-08-13'
name: Bluecore
nav: Providers
network: true
overview: 'Bluecore publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Authn API, CampaignsAPIPublic API, Direct send API, and 6 more. Tagged areas include Company, Retail, Marketing, Customer Data Platform, and Personalization.


  The Bluecore catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bluecore''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 48 more developer resources.'
plans:
- name: Bluecore Plans Pricing
  plan_count: 0
  slug: bluecore-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Bluecore Rate Limits
  slug: bluecore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Bluecore API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: bluecore-rules
scopes:
- name: Bluecore Scopes
  scope_count: 7
  slug: bluecore-scopes
  summary_line: 7 scopes
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 20.4
      score: 37.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.49
  coverage:
    artifact_dirs: 46
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 70.9
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 25.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 37.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/bluecore/bluecore-2026-07-25T203448.png
security:
- kind: authentication
  name: Bluecore Authentication
  slug: bluecore-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bluecore Domain Security
  slug: bluecore-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bluecore Vulnerability Disclosure
  slug: bluecore-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Bluecore Trust Center
  slug: bluecore-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: bluecore-manage-customer-consent
  slug: bluecore-manage-customer-consent
  url: https://artifacts.apis.io/bluecore/skills/bluecore-manage-customer-consent.md
- name: bluecore-send-transactional-message
  slug: bluecore-send-transactional-message
  url: https://artifacts.apis.io/bluecore/skills/bluecore-send-transactional-message.md
slug: bluecore
tags:
- Company
- Retail
- Marketing
- Customer Data Platform
- Personalization
- Email
- SMS
- Messaging
- E-Commerce
- Consent
website: https://bluecore.com
---

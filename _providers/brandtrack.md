---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Brandtrack Agentic Access
  operation_count: 32
  slug: brandtrack-agentic-access
  summary_line: 32 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.brandtrack.fm/v2/
  baseurl_source: declared
  description: The Accounts API from Brandtrack — 3 operation(s) for accounts.
  name: Brandtrack Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List accounts
    question: Which accounts can the authenticated user see?
  - id: getAnAccountByItsID
    intent: Get an account
    question: How do I look up one account by its ID?
  - id: updateAnAccount
    intent: Rename an account
    question: Can I change the name of an account?
  - id: handleAccountSuspensionStatus
    intent: Suspend or unsuspend an account
    question: How do I suspend an account?
  phrasing_ops: 4
  slug: brandtrack-accounts-api
- baseURL: https://api.brandtrack.fm/v2/
  baseurl_source: declared
  description: The Groups API from Brandtrack — 2 operation(s) for groups.
  name: Brandtrack Groups API
  phrasing_intents:
  - id: listGroups
    intent: List music groups
    question: Which music groups are available to my account?
  - id: createANewGroup
    intent: Create a music group
    question: How do I create a new music group?
  - id: getAGroupByItsID
    intent: Get a music group
    question: What are the details of one music group?
  - id: updateAGroup
    intent: Update a music group
    question: Can I rename an existing music group?
  - id: deleteAGroup
    intent: Delete a music group
    question: How do I delete a music group?
  phrasing_ops: 5
  slug: brandtrack-groups-api
- baseURL: https://api.brandtrack.fm/v2/
  baseurl_source: declared
  description: The Locations API from Brandtrack — 2 operation(s) for locations.
  name: Brandtrack Locations API
  phrasing_intents:
  - id: listLocations
    intent: List locations
    question: Which locations are available to me?
  - id: createALocation
    intent: Create a location
    question: How do I add a new location?
  - id: returnALocationByItsID
    intent: Get a location
    question: Can I look up one location by its ID?
  - id: updateALocation
    intent: Update a location
    question: Can I change a location's address or phone number?
  - id: deleteALocation
    intent: Delete a location
    question: Can I delete a location?
  phrasing_ops: 5
  slug: brandtrack-locations-api
- baseURL: https://api.brandtrack.fm/v2/
  baseurl_source: declared
  description: The Other API from Brandtrack — 1 operation(s) for other.
  name: Brandtrack Other API
  phrasing_intents:
  - id: listAllBusinessCategories
    intent: List all business categories
    question: What business categories can I use for a brand?
  phrasing_ops: 1
  slug: brandtrack-other-api
- baseURL: https://api.brandtrack.fm/v2/
  baseurl_source: declared
  description: The Partner API from Brandtrack — 2 operation(s) for partner.
  name: Brandtrack Partner API
  phrasing_intents:
  - id: createAccount
    intent: Register a new partner account
    question: How do I register a new brand tracking partner account?
  - id: createsANewTokenForRequestedUser
    intent: Issue a one-hour token for a partner user
    question: How do I get a temporary token for a partner user?
  phrasing_ops: 2
  slug: brandtrack-partner-api
- baseURL: https://api.brandtrack.fm/v2/
  baseurl_source: declared
  description: The Roles API from Brandtrack — 1 operation(s) for roles.
  name: Brandtrack Roles API
  phrasing_intents:
  - id: listAllRoles
    intent: List all roles
    question: What roles are available in Brandtrack?
  phrasing_ops: 1
  slug: brandtrack-roles-api
- baseURL: https://api.brandtrack.fm/v2/
  baseurl_source: declared
  description: The Subscriptions API from Brandtrack — 2 operation(s) for subscriptions.
  name: Brandtrack Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List my subscriptions
    question: Which subscriptions do I have access to?
  - id: getASubscriptionByItsID
    intent: Get a subscription by ID
    question: How do I look up one subscription by its ID?
  phrasing_ops: 2
  slug: brandtrack-subscriptions-api
- baseURL: https://api.brandtrack.fm/v2/
  baseurl_source: declared
  description: The Users API from Brandtrack — 4 operation(s) for users.
  name: Brandtrack Users API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: Which users are available to me?
  - id: invitesAUserToThePlatform
    intent: Invite a user to the platform
    question: How do I invite a new person to the platform?
  - id: getAUserByItsID
    intent: Get a user
    question: What details are stored for a specific user?
  - id: createTemporaryAuthToken
    intent: Create a temporary login token
    question: Can I generate a one-time link for a user to log in?
  - id: handleUserSuspensionStatus
    intent: Suspend or unsuspend a user
    question: Can I temporarily suspend a user?
  phrasing_ops: 5
  slug: brandtrack-users-api
- baseURL: https://api.brandtrack.fm/v2/
  baseurl_source: declared
  description: The Zones API from Brandtrack — 3 operation(s) for zones.
  name: Brandtrack Zones API
  phrasing_intents:
  - id: listZones
    intent: List zones
    question: Which zones are available to me?
  - id: createAZone
    intent: Create a zone
    question: How do I create a new zone?
  - id: returnAZoneByItsID
    intent: Get a zone by ID
    question: What are the details of one zone?
  - id: updateAZone
    intent: Rename a zone
    question: Can I rename an existing zone?
  - id: deleteAZone
    intent: Delete a zone
    question: How do I delete a zone?
  - id: handleZoneSuspensionStatus
    intent: Suspend or unsuspend a zone
    question: How do I suspend a zone?
  - id: updateAZoneSmartData
    intent: Update zone smart data
    question: How do I push smart data for several zones at once?
  phrasing_ops: 7
  slug: brandtrack-zones-api
artifact_total: 29
collections:
- collection_type: open
  name: Brandtrack API Documentation Accounts API
  slug: open-brandtrack-accounts-api
- collection_type: open
  name: Brandtrack API Documentation Accounts Groups API
  slug: open-brandtrack-groups-api
- collection_type: open
  name: Brandtrack API Documentation Accounts Locations API
  slug: open-brandtrack-locations-api
- collection_type: open
  name: Brandtrack API Documentation Accounts Other API
  slug: open-brandtrack-other-api
- collection_type: open
  name: Brandtrack API Documentation Accounts Partner API
  slug: open-brandtrack-partner-api
- collection_type: open
  name: Brandtrack API Documentation Accounts Roles API
  slug: open-brandtrack-roles-api
- collection_type: open
  name: Brandtrack API Documentation Accounts Subscriptions API
  slug: open-brandtrack-subscriptions-api
- collection_type: open
  name: Brandtrack API Documentation Accounts Users API
  slug: open-brandtrack-users-api
- collection_type: open
  name: Brandtrack API Documentation Accounts Zones API
  slug: open-brandtrack-zones-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.brandtrack.ai/blog/rss.xml
- group: commercial
  href: https://artifacts.apis.io/brandtrack/plans/brandtrack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brandtrack-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/brandtrack/capabilities/brandtrack-capability-edges.yml
  title: Brandtrack Business Capability Map
  type: CapabilityMap
  url: capabilities/brandtrack-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/brandtrack/overlays/brandtrack-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brandtrack-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.brandtrack.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.brandtrack.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.brandtrack.ai/
- group: build
  href: https://artifacts.apis.io/brandtrack/packages/brandtrack-postman-collection.json
  title: ''
  type: Postman
  url: packages/brandtrack-postman-collection.json
- group: auth
  href: https://artifacts.apis.io/brandtrack/authentication/brandtrack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brandtrack-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brandtrack/scopes/brandtrack-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brandtrack-scopes.yml
- group: agent
  href: https://artifacts.apis.io/brandtrack/mcp/brandtrack-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/brandtrack-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brandtrack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/brandtrack/agentic-access/brandtrack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brandtrack-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/brandtrack/well-known/brandtrack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brandtrack-well-known.yml
- group: design
  href: https://artifacts.apis.io/brandtrack/conventions/brandtrack-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brandtrack-conventions.yml
- group: design
  href: https://artifacts.apis.io/brandtrack/errors/brandtrack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/brandtrack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/brandtrack/conformance/brandtrack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brandtrack-conformance.yml
- group: design
  href: https://artifacts.apis.io/brandtrack/lifecycle/brandtrack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brandtrack-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/brandtrack/data-model/brandtrack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/brandtrack-data-model.yml
- group: auth
  href: https://artifacts.apis.io/brandtrack/security/brandtrack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandtrack-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/brandtrack/llms/brandtrack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brandtrack-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://help.brandtrack.fm/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.brandtrack.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brandtrack.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://new.my.brandtrack.ai/register
- group: start
  title: ''
  type: Login
  url: https://new.my.brandtrack.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brandtrack.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brandtrack.ai/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.brandtrack.ai
- group: commercial
  href: https://artifacts.apis.io/brandtrack/terms/brandtrack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brandtrack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brandtrack/privacy/brandtrack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brandtrack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brandtrack/eligibility/brandtrack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brandtrack-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/brandtrack/data-license/brandtrack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brandtrack-data-license.yml
created: '2026-07-17'
description: Brandtrack is a licensed background-music and in-store audio platform for commercial spaces — retail, hospitality, and food & beverage. It centralizes multi-location music management with smart scheduling, real-time playlist adaptation to signals like foot traffic, weather, and time of day, brand guardrails, AI audio-ad creation, and audit-ready licensing documentation. The Brandtrack v2 REST API manages accounts, subscriptions, users, locations, zones, groups, and roles, authenticated with an x-customer-api-key header, with a partner flow for provisioning customers.
finops:
- has_sources: true
  method: derived
  name: Brandtrack Finops
  primary_unit: subscription
  service_category: ''
  slug: brandtrack-finops
  template: false
image: https://cdn.prod.website-files.com/643faaa7da666b82bfd92bfd/6980cdfb5017b7621777a8eb_The%20right%20song%20at%20the%20right%20time%20(2).png
layout: provider
modified: '2026-10-06'
name: Brandtrack
nav: Providers
network: true
overview: 'Brandtrack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Groups API, Locations API, and 6 more. Tagged areas include Company, Music, Background Music, Audio, and Streaming.


  The Brandtrack catalog on APIs.io includes 1 Spectral governance ruleset.


  Brandtrack''s developer surface includes documentation, API reference, authentication, support, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: Brandtrack Plans Pricing
  plan_count: 5
  slug: brandtrack-plans-pricing
- name: Brandtrack Price Estimates
  plan_count: 0
  slug: brandtrack-price-estimates
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Brandtrack API Rules
  rule_count: 50
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 4
  slug: brandtrack-rules
scopes:
- name: Brandtrack Scopes
  scope_count: 1
  slug: brandtrack-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.05
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 60.1
    developer_ergonomics: 47.1
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/brandtrack/brandtrack-2026-07-25T203725.png
security:
- kind: authentication
  name: Brandtrack Authentication
  slug: brandtrack-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Brandtrack Domain Security
  slug: brandtrack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Invite and manage Brandtrack users
  slug: brandtrack-manage-users
  url: https://artifacts.apis.io/brandtrack/skills/brandtrack-manage-users.md
- name: Onboard a Brandtrack account (partner flow)
  slug: brandtrack-onboard-account
  url: https://artifacts.apis.io/brandtrack/skills/brandtrack-onboard-account.md
- name: Set up a location and its playback zones
  slug: brandtrack-setup-location-zones
  url: https://artifacts.apis.io/brandtrack/skills/brandtrack-setup-location-zones.md
slug: brandtrack
tags:
- Company
- Music
- Background Music
- Audio
- Streaming
- Retail
- Hospitality
- In-Store Experience
- Media
- Sound
website: https://www.brandtrack.ai
---

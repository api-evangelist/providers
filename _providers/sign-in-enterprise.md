---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Sign In Enterprise Agentic Access
  operation_count: 43
  slug: sign-in-enterprise-agentic-access
  summary_line: 43 operations · 18 acting
api_count: 1
apis:
- baseURL: https://us.tractionguest.com/api/v3
  baseurl_source: declared
  description: All endpoints related to Batch-type actions.
  name: Sign In Enterprise Batches API
  phrasing_intents:
  - id: getBatch
    intent: Get a batch job
    question: How do I see the status of a batch job?
  - id: batchDeleteInvites
    intent: Delete multiple invites in a batch
    question: Can I delete several invites at once?
  phrasing_ops: 2
  slug: sign-in-enterprise-batches-api
- baseURL: https://us.tractionguest.com/api/v3
  baseurl_source: declared
  description: All endpoints related to Capacity management.
  name: Sign In Enterprise Capacities API
  phrasing_intents:
  - id: getCapacityForecast
    intent: Get a location's future capacity forecast
    question: How many people can a location hold over the next few hours?
  - id: getCapacity
    intent: Get a location's current capacity
    question: What is the current capacity of a location?
  phrasing_ops: 2
  slug: sign-in-enterprise-capacities-api
- baseURL: https://us.tractionguest.com/api/v3
  baseurl_source: declared
  description: All endpoints related to Group Visits (Appointments).
  name: Sign In Enterprise GroupVisits API
  phrasing_intents:
  - id: getGroupVisits
    intent: List group visits
    question: Which group visits have been scheduled?
  - id: createGroupVisit
    intent: Create a group visit
    question: How do I schedule a group visit?
  - id: getGroupVisit
    intent: Get a group visit
    question: What are the details of one group visit?
  - id: updateGroupVisit
    intent: Update a group visit
    question: How do I reschedule a group visit?
  - id: deleteGroupVisit
    intent: Delete a group visit
    question: How do I cancel a group visit?
  phrasing_ops: 5
  slug: sign-in-enterprise-groupvisits-api
- baseURL: https://us.tractionguest.com/api/v3
  baseurl_source: declared
  description: All endpoints relating to the Host model
  name: Sign In Enterprise Hosts API
  phrasing_intents:
  - id: getHosts
    intent: List hosts
    question: Who are all the hosts in my account?
  - id: createHost
    intent: Create a host
    question: How do I add a new host to my account?
  - id: createHosts
    intent: Create many hosts in a batch
    question: Can I add several hosts at once?
  phrasing_ops: 3
  slug: sign-in-enterprise-hosts-api
- baseURL: https://us.tractionguest.com/api/v3
  baseurl_source: declared
  description: All endpoints relating to the Invite model
  name: Sign In Enterprise Invites API
  phrasing_intents:
  - id: createLocationInvite
    intent: Invite someone to a location
    question: How do I send a visitor invite to a specific location?
  - id: getInvites
    intent: List visitor invites
    question: Which visitor invites have been sent?
  - id: batchDeleteInvites
    intent: Delete several invites at once
    question: Can I delete multiple visitor invites in one request?
  - id: createRegistrationInvite
    intent: Invite someone from a registration
    question: How do I turn a registration into an invite?
  - id: getInvite
    intent: Get one invite
    question: What are the details of a specific visitor invite?
  - id: updateInvite
    intent: Update an invite
    question: How do I change an existing visitor invite?
  - id: deleteInvite
    intent: Delete an invite
    question: How do I delete a single visitor invite?
  phrasing_ops: 7
  slug: sign-in-enterprise-invites-api
- baseURL: https://us.tractionguest.com/api/v3
  baseurl_source: declared
  description: All endpoints relating to the Location model, aka. DeviceConfigurations
  name: Sign In Enterprise Locations API
  phrasing_intents:
  - id: getLocations
    intent: List all locations
    question: Which locations are set up in Sign In Enterprise?
  - id: getLocation
    intent: Get a location's details
    question: What are the details of one location?
  phrasing_ops: 2
  slug: sign-in-enterprise-locations-api
- baseURL: https://us.tractionguest.com/api/v3
  baseurl_source: declared
  description: All endpoints relating to the Packages model
  name: Sign In Enterprise Packages API
  phrasing_intents:
  - id: getPackages
    intent: List packages
    question: Which packages have been delivered to a location?
  - id: createPackage
    intent: Extract a package from an image
    question: How do I create a package by uploading a photo of the recipient and carrier?
  - id: getPackage
    intent: Get a package
    question: What carrier and recipient is a package addressed to?
  - id: updatePackage
    intent: Update a package
    question: Can I mark a package as picked up?
  - id: deletePackage
    intent: Delete a package
    question: Can I delete a package that was delivered by mistake?
  phrasing_ops: 5
  slug: sign-in-enterprise-packages-api
- baseURL: https://us.tractionguest.com/api/v3
  baseurl_source: declared
  description: All endpoint related to the parking feature, including the ParkingLot and ParkingStallRange models
  name: Sign In Enterprise Parking API
  phrasing_intents:
  - id: getParkingLots
    intent: List parking lots
    question: Which parking lots are available for guests to park in?
  - id: getParkingStalls
    intent: List stalls in a parking lot
    question: What parking stalls are in a particular lot?
  - id: getParkingLotAvailableStalls
    intent: Find open stalls in a lot
    question: Which stalls are free in a parking lot during a time window?
  phrasing_ops: 3
  slug: sign-in-enterprise-parking-api
- baseURL: https://us.tractionguest.com/api/v3
  baseurl_source: declared
  description: All endpoints related to Registrations.
  name: Sign In Enterprise Registrations API
  phrasing_intents:
  - id: getRegistration
    intent: Get a registration
    question: What details are stored on one guest registration?
  - id: getRegistrations
    intent: List guest registrations
    question: Which guests have registered at a location?
  phrasing_ops: 2
  slug: sign-in-enterprise-registrations-api
- baseURL: https://us.tractionguest.com/api/v3
  baseurl_source: declared
  description: All endpoints related to the User model
  name: Sign In Enterprise Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the current user's profile
    question: How do I see the profile of the user I'm signed in as?
  phrasing_ops: 1
  slug: sign-in-enterprise-users-api
- baseURL: https://us.tractionguest.com/api/v3
  baseurl_source: declared
  description: All endpoint related to the Watchlist model
  name: Sign In Enterprise Watchlists API
  phrasing_intents:
  - id: getWatchlist
    intent: Get a watchlist
    question: What are the details of one watchlist?
  - id: updateWatchlist
    intent: Update a watchlist
    question: How do I change the name or notes on a watchlist?
  - id: deleteWatchlist
    intent: Delete a watchlist
    question: How do I remove a watchlist?
  - id: getWatchlists
    intent: List watchlists
    question: Which people are on my watchlists?
  - id: createWatchlist
    intent: Create a watchlist
    question: How do I add a new watchlist?
  phrasing_ops: 5
  slug: sign-in-enterprise-watchlists-api
- baseURL: https://us.tractionguest.com/api/v3
  baseurl_source: declared
  description: All endpoints related to the AuditLog model.
  name: Sign In Enterprise Audit Logs API
  phrasing_intents:
  - id: getAuditLogs
    intent: List audit log entries
    question: Who changed a user's profile and when?
  - id: getAuditLog
    intent: Get one audit log entry
    question: What exactly happened in a single audit log entry?
  phrasing_ops: 2
  slug: sign-in-enterprise-audit-logs-api
- baseURL: https://us.tractionguest.com/api/v3
  baseurl_source: declared
  description: All endpoints relating to operations for the EmailTemplate model
  name: Sign In Enterprise Email Templates API
  phrasing_intents:
  - id: getEmailTemplates
    intent: List email templates
    question: What email templates are available for sign-in emails?
  phrasing_ops: 1
  slug: sign-in-enterprise-email-templates-api
- baseURL: https://us.tractionguest.com/api/v3
  baseurl_source: declared
  description: All endpoints related to models that track signing in and out of a location. E.g., Signin, Signout, SigninAcknowledgment models
  name: Sign In Enterprise Sign Ins API
  phrasing_intents:
  - id: getSignin
    intent: Get a visitor check-in
    question: How do I look up one check-in record by its ID?
  - id: updateSignin
    intent: Acknowledge or sign out a check-in
    question: How do I acknowledge a guest's check-in?
  - id: getSignins
    intent: List check-ins
    question: Which guests checked in at a location between two dates?
  - id: createSignin
    intent: Check in a visitor
    question: How do I check a guest into the system?
  phrasing_ops: 4
  slug: sign-in-enterprise-sign-ins-api
artifact_total: 40
asyncapis:
- description: ''
  name: Sign In Enterprise Webhooks
  slug: sign-in-enterprise-webhooks
collections:
- collection_type: open
  name: Sign In Solutions VMS AuditLogs API
  slug: open-sign-in-enterprise-auditlogs-api
- collection_type: open
  name: Sign In Solutions VMS AuditLogs Batches API
  slug: open-sign-in-enterprise-batches-api
- collection_type: open
  name: Sign In Solutions VMS AuditLogs Capacities API
  slug: open-sign-in-enterprise-capacities-api
- collection_type: open
  name: Sign In Solutions VMS AuditLogs EmailTemplates API
  slug: open-sign-in-enterprise-emailtemplates-api
- collection_type: open
  name: Sign In Solutions VMS AuditLogs GroupVisits API
  slug: open-sign-in-enterprise-groupvisits-api
- collection_type: open
  name: Sign In Solutions VMS AuditLogs Hosts API
  slug: open-sign-in-enterprise-hosts-api
- collection_type: open
  name: Sign In Solutions VMS AuditLogs Invites API
  slug: open-sign-in-enterprise-invites-api
- collection_type: open
  name: Sign In Solutions VMS AuditLogs Locations API
  slug: open-sign-in-enterprise-locations-api
- collection_type: open
  name: Sign In Solutions VMS AuditLogs Packages API
  slug: open-sign-in-enterprise-packages-api
- collection_type: open
  name: Sign In Solutions VMS AuditLogs Parking API
  slug: open-sign-in-enterprise-parking-api
- collection_type: open
  name: Sign In Solutions VMS AuditLogs Registrations API
  slug: open-sign-in-enterprise-registrations-api
- collection_type: open
  name: Sign In Solutions VMS AuditLogs Signins API
  slug: open-sign-in-enterprise-signins-api
- collection_type: open
  name: Sign In Solutions VMS AuditLogs Users API
  slug: open-sign-in-enterprise-users-api
- collection_type: open
  name: Sign In Solutions VMS AuditLogs Watchlists API
  slug: open-sign-in-enterprise-watchlists-api
common:
- group: commercial
  href: https://artifacts.apis.io/sign-in-enterprise/plans/sign-in-enterprise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sign-in-enterprise-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://signinsolutions.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/sign-in-enterprise/capabilities/sign-in-enterprise-capability-edges.yml
  title: Sign In Enterprise Business Capability Map
  type: CapabilityMap
  url: capabilities/sign-in-enterprise-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/sign-in-enterprise/overlays/sign-in-enterprise-guest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sign-in-enterprise-guest-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/sign-in-enterprise/security/sign-in-enterprise-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sign-in-enterprise-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://signinsolutions.com/signinenterprise
- group: start
  title: ''
  type: DeveloperPortal
  url: https://signinsolutions.com/developer-api
- group: docs
  title: ''
  type: Documentation
  url: https://developers.signinenterprise.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.signinenterprise.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://signinsolutions.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://signinsolutions.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.signinsolutions.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://signinsolutions.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://signinsolutions.com/terms-and-conditions
- group: start
  title: ''
  type: Login
  url: https://us.tractionguest.com/users/sign_in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tractionguest
- group: auth
  title: ''
  type: Compliance
  url: https://signinsolutions.com/compliance-hub
- group: build
  href: https://artifacts.apis.io/sign-in-enterprise/packages/sign-in-enterprise-packages.yml
  title: ''
  type: Packages
  url: packages/sign-in-enterprise-packages.yml
- group: build
  href: https://artifacts.apis.io/sign-in-enterprise/packages/sign-in-enterprise-packages.yml
  title: ''
  type: SDKs
  url: packages/sign-in-enterprise-packages.yml
- group: agent
  href: https://artifacts.apis.io/sign-in-enterprise/well-known/sign-in-enterprise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sign-in-enterprise-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sign-in-enterprise/authentication/sign-in-enterprise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sign-in-enterprise-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sign-in-enterprise/scopes/sign-in-enterprise-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sign-in-enterprise-scopes.yml
- group: design
  href: https://artifacts.apis.io/sign-in-enterprise/conventions/sign-in-enterprise-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sign-in-enterprise-conventions.yml
- group: design
  href: https://artifacts.apis.io/sign-in-enterprise/conventions/sign-in-enterprise-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sign-in-enterprise-conventions.yml
- group: design
  href: https://artifacts.apis.io/sign-in-enterprise/errors/sign-in-enterprise-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sign-in-enterprise-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sign-in-enterprise/lifecycle/sign-in-enterprise-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sign-in-enterprise-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sign-in-enterprise/conformance/sign-in-enterprise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sign-in-enterprise-conformance.yml
- group: design
  href: https://artifacts.apis.io/sign-in-enterprise/data-model/sign-in-enterprise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sign-in-enterprise-data-model.yml
- group: design
  href: https://artifacts.apis.io/sign-in-enterprise/asyncapi/sign-in-enterprise-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sign-in-enterprise-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sign-in-enterprise/mcp/sign-in-enterprise-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sign-in-enterprise-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sign-in-enterprise/agentic-access/sign-in-enterprise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sign-in-enterprise-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/sign-in-enterprise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sign-in-enterprise/llms/sign-in-enterprise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sign-in-enterprise-llms.txt
- group: auth
  href: https://artifacts.apis.io/sign-in-enterprise/security/sign-in-enterprise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sign-in-enterprise-domain-security.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/tractionguest/guest-api/blob/e5aa94914e31c9386cf318f331a64bc50cbedbf7/.spectral.yml
- group: commercial
  href: https://artifacts.apis.io/sign-in-enterprise/terms/sign-in-enterprise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sign-in-enterprise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sign-in-enterprise/privacy/sign-in-enterprise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sign-in-enterprise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sign-in-enterprise/compliance/sign-in-enterprise-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sign-in-enterprise-compliance.yml
- group: other
  href: https://artifacts.apis.io/sign-in-enterprise/eligibility/sign-in-enterprise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sign-in-enterprise-eligibility.yml
created: '2026-07-17'
description: 'Sign In Enterprise (formerly Traction Guest, now part of Sign In Solutions) is an enterprise visitor management system (VMS) used by security-conscious organizations in aerospace and defense, government, manufacturing, pharmaceuticals, and technology. Its REST API — branded "Guest Connect" and published as the Sign In Solutions VMS API — lets developers retrieve and modify visitor and employee sign-in data to extend workflows: managing hosts, invites, sign-ins, registrations, locations, capacities, parking, group visits, watchlists, email templates, and audit logs. The API is REST over JSON, secured with OAuth 2.0 / OpenID Connect scoped access, and supports idempotent writes via an Idempotency-Key header.'
finops:
- has_sources: true
  method: derived
  name: Sign In Enterprise Finops
  primary_unit: ''
  service_category: ''
  slug: sign-in-enterprise-finops
  template: true
image: https://signinsolutions.com/hubfs/Creatives/Logos/Sign%20In%20Solutions%20Logo.svg
layout: provider
modified: '2026-10-06'
name: Sign In Enterprise
nav: Providers
network: true
overview: 'Sign In Enterprise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Batches API, Capacities API, GroupVisits API, and 11 more. Tagged areas include Company, Vertical Software, Visitor Management, Physical Security, and Workplace Experience.


  The Sign In Enterprise catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sign In Enterprise''s developer surface includes documentation, API reference, pricing, engineering blog, support, authentication, and 33 more developer resources.'
plans:
- name: Sign In Enterprise Plans Pricing
  plan_count: 0
  slug: sign-in-enterprise-plans-pricing
random_paper: 27
rules:
- authorship: provider
  effective_rule_count: 44
  extends:
  - spectral:oas
  name: Sign In Enterprise — guest api rules
  rule_count: 3
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 0
  slug: sign-in-enterprise-guest-api-spectral-rules
scopes:
- name: Sign In Enterprise Scopes
  scope_count: 48
  slug: sign-in-enterprise-scopes
  summary_line: 48 scopes · authorizationCode
score:
  band: strong
  composite: 56.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.98
  coverage:
    artifact_dirs: 35
    catalog_earned: 52.0
    catalog_earned_first_party: 15.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 63.6
    contract_quality: 68.6
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sign-in-enterprise/sign-in-enterprise-2026-08-17T081851.png
security:
- kind: authentication
  name: Sign In Enterprise Authentication
  slug: sign-in-enterprise-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Sign In Enterprise Domain Security
  slug: sign-in-enterprise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sign In Enterprise Trust Center
  slug: sign-in-enterprise-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Invite a visitor and record their sign-in
  slug: sign-in-enterprise-invite-and-signin
  url: https://artifacts.apis.io/sign-in-enterprise/skills/sign-in-enterprise-invite-and-signin.md
- name: Provision and manage hosts
  slug: sign-in-enterprise-manage-hosts
  url: https://artifacts.apis.io/sign-in-enterprise/skills/sign-in-enterprise-manage-hosts.md
- name: Maintain watchlists for visitor screening
  slug: sign-in-enterprise-watchlist-screening
  url: https://artifacts.apis.io/sign-in-enterprise/skills/sign-in-enterprise-watchlist-screening.md
slug: sign-in-enterprise
tags:
- Company
- Vertical Software
- Visitor Management
- Physical Security
- Workplace Experience
- Identity
- Compliance
- Access Control
website: https://signinsolutions.com/signinenterprise
---

---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 44.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://network.roserocket.com/api/v2/platformModel
  baseurl_source: declared
  description: The Boards API from Rose Rocket — 1 operation(s) for boards.
  name: Rose Rocket Boards API
  phrasing_intents:
  - id: getBoardsNav
    intent: List boards
    question: Which boards exist in my Rose Rocket account?
  phrasing_ops: 1
  slug: rose-rocket-boards-api
- baseURL: https://network.roserocket.com/api/v2/platformModel
  baseurl_source: declared
  description: The Events API from Rose Rocket — 1 operation(s) for events.
  name: Rose Rocket Events API
  phrasing_intents:
  - id: getEvents
    intent: List events for a record
    question: What happened on a record in a board, in order?
  - id: postEvents
    intent: Record an event on a record
    question: How do I log an event on a record in a board?
  phrasing_ops: 2
  slug: rose-rocket-events-api
- baseURL: https://network.roserocket.com/api/v2/platformModel
  baseurl_source: declared
  description: The Object Records API from Rose Rocket — 6 operation(s) for object records.
  name: Rose Rocket Object Records API
  phrasing_intents:
  - id: getObjectsByRecordId
    intent: Get an object record by ID
    question: How do I fetch a single object record when I know its record ID?
  - id: putObjectsByRecordId
    intent: Update an object record
    question: How do I change the values of an existing object record?
  - id: deleteObjectsByRecordId
    intent: Delete an object record
    question: How do I delete an object record by its ID?
  - id: patchObjects
    intent: Upsert an object record by external ID
    question: How do I create or update an object record using its external ID?
  - id: postObjects
    intent: Create an object record
    question: How do I create a new object record of a given type?
  - id: patchObjectsByObjectKeyByExternalIdExternal
    intent: Upsert an object record by type and external ID
    question: How do I create or update an object record using both its type and external ID?
  - id: deleteObjectsByObjectKeyByExternalIdExternal
    intent: Delete a record by external ID
    question: How do I delete a record when I know its external ID?
  - id: getObjectsByObjectKeyByExternalIdExternal
    intent: Get an object record by external ID
    question: How do I look up an object record when I only have its external ID?
  phrasing_ops: 11
  slug: rose-rocket-object-records-api
- baseURL: https://network.roserocket.com/api/v2/platformModel
  baseurl_source: declared
  description: The User Groups API from Rose Rocket — 3 operation(s) for user groups.
  name: Rose Rocket User Groups API
  phrasing_intents:
  - id: listUserGroups
    intent: List user groups
    question: Which user groups exist in my org?
  - id: createUserGroup
    intent: Create a user group
    question: How do I create a user group for a team?
  - id: listUserGroupMembers
    intent: List members of a user group
    question: Who belongs to a particular user group?
  - id: addUserGroupMembers
    intent: Add or remove users from a group
    question: How do I add a user to a user group?
  - id: postUserGroupsSearch
    intent: Search user groups
    question: Can I find user groups by name?
  phrasing_ops: 5
  slug: rose-rocket-user-groups-api
artifact_total: 17
asyncapis:
- description: ''
  name: Rose Rocket Webhooks
  slug: rose-rocket-webhooks
common:
- group: other
  href: https://artifacts.apis.io/rose-rocket/overlays/rose-rocket-platform-model-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rose-rocket-platform-model-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.roserocket.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://roserocket.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://roserocket.readme.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://roserocket.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://roserocket.readme.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://help.roserocket.com/
- group: company
  title: ''
  type: Blog
  url: https://www.roserocket.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.roserocket.com/pricing
- group: start
  title: ''
  type: Login
  url: https://roserocket.com/_/#/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.roserocket.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.roserocket.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.roserocket.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://roserocket.readme.io/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RoseRocketSDK
- group: agent
  href: https://artifacts.apis.io/rose-rocket/llms/rose-rocket-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rose-rocket-llms.txt
- group: agent
  href: https://artifacts.apis.io/rose-rocket/well-known/rose-rocket-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rose-rocket-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rose-rocket/authentication/rose-rocket-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rose-rocket-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rose-rocket/scopes/rose-rocket-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rose-rocket-scopes.yml
- group: design
  href: https://artifacts.apis.io/rose-rocket/conventions/rose-rocket-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rose-rocket-conventions.yml
- group: design
  href: https://artifacts.apis.io/rose-rocket/conventions/rose-rocket-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rose-rocket-conventions.yml
- group: design
  href: https://artifacts.apis.io/rose-rocket/data-model/rose-rocket-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rose-rocket-data-model.yml
- group: design
  href: https://artifacts.apis.io/rose-rocket/errors/rose-rocket-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rose-rocket-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rose-rocket/lifecycle/rose-rocket-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rose-rocket-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/rose-rocket/conformance/rose-rocket-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rose-rocket-conformance.yml
- group: auth
  href: https://artifacts.apis.io/rose-rocket/conformance/rose-rocket-conformance.yml
  title: ''
  type: Compliance
  url: conformance/rose-rocket-conformance.yml
- group: auth
  href: https://artifacts.apis.io/rose-rocket/security/rose-rocket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rose-rocket-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rose-rocket/security/rose-rocket-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rose-rocket-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rose-rocket/security/rose-rocket-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rose-rocket-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/rose-rocket/packages/rose-rocket-packages.yml
  title: ''
  type: Packages
  url: packages/rose-rocket-packages.yml
- group: build
  href: https://artifacts.apis.io/rose-rocket/packages/rose-rocket-packages.yml
  title: ''
  type: SDKs
  url: packages/rose-rocket-packages.yml
- group: build
  href: https://artifacts.apis.io/rose-rocket/cli/rose-rocket-cli.yml
  title: ''
  type: CLI
  url: cli/rose-rocket-cli.yml
- group: design
  href: https://artifacts.apis.io/rose-rocket/components/rose-rocket-components.yml
  title: ''
  type: Components
  url: components/rose-rocket-components.yml
- group: operate
  href: https://artifacts.apis.io/rose-rocket/changelog/rose-rocket-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rose-rocket-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/rose-rocket/plans/rose-rocket-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rose-rocket-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rose-rocket/rate-limits/rose-rocket-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rose-rocket-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/rose-rocket/asyncapi/rose-rocket-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rose-rocket-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/rose-rocket/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/rose-rocket/terms/rose-rocket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rose-rocket-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rose-rocket/privacy/rose-rocket-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rose-rocket-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rose-rocket/eligibility/rose-rocket-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rose-rocket-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rose-rocket/ai-preferences/rose-rocket-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rose-rocket-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rose-rocket/data-license/rose-rocket-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rose-rocket-data-license.yml
created: '2026-08-26'
description: 'Rose Rocket is a Toronto-based transportation management system (TMS) for freight brokers, carriers and 3PLs, sold as an AI-native, configurable operations platform rather than an off-the-shelf template. The product covers order intake, dispatch, tendering, tracking, documents, invoicing and billing, with no-code custom fields, boards and workflows, in-product AI agents (TED, Rosie, Rocky) and role-based access control down to the widget. Its developer surface is the Platform Model API, a single generic object-CRUD REST API served at network.roserocket.com/api/v2/platformModel that reads and writes every domain object — customer, order, task, stop, manifest, commodity, partner, quote, invoice, bill, asset, tag, contact, document — through one set of /objects operations keyed by objectKey, plus user groups, boards, events and webhook destinations. Authentication is OAuth 2.0 (authorization code or client-credentials service account) against an Auth0-hosted authorization server
  at a.roserocket.com. API access is not self-serve: credentials come from an account representative or the partnership team, and the pricing page lists "unlimited API access" as an Enterprise tier feature.'
finops:
- has_sources: true
  method: derived
  name: Rose Rocket Finops
  primary_unit: platform
  service_category: ''
  slug: rose-rocket-finops
  template: false
image: https://framerusercontent.com/images/eevMW1fKr5iFYAXYwLYuO8Sp5PQ.jpg
layout: provider
modified: '2026-08-26'
name: Rose Rocket
nav: Providers
network: true
overview: 'Rose Rocket publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Boards API, Events API, Object Records API, and 1 more. Tagged areas include Transportation, Logistics, Freight, Trucking, and Transportation Management System.


  The Rose Rocket catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Rose Rocket''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, changelog, and 36 more developer resources.'
plans:
- name: Rose Rocket Plans Pricing
  plan_count: 2
  slug: rose-rocket-plans-pricing
- name: Rose Rocket Price Estimates
  plan_count: 0
  slug: rose-rocket-price-estimates
random_paper: 14
rate_limits:
- limit_count: 0
  name: Rose Rocket Rate Limits
  slug: rose-rocket-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Rose Rocket API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 2
  slug: rose-rocket-rules
score:
  band: exemplar
  composite: 70.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 60.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.96
  coverage:
    artifact_dirs: 39
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 49.2
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 70.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/rose-rocket/rose-rocket-2026-09-02T154132.png
security:
- kind: authentication
  name: Rose Rocket Authentication
  slug: rose-rocket-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Rose Rocket Domain Security
  slug: rose-rocket-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rose Rocket Vulnerability Disclosure
  slug: rose-rocket-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 4
skills:
- name: rose-rocket-authenticate
  slug: rose-rocket-authenticate
  url: https://artifacts.apis.io/rose-rocket/skills/rose-rocket-authenticate.md
- name: rose-rocket-order-to-cash
  slug: rose-rocket-order-to-cash
  url: https://artifacts.apis.io/rose-rocket/skills/rose-rocket-order-to-cash.md
- name: rose-rocket-receive-webhooks
  slug: rose-rocket-receive-webhooks
  url: https://artifacts.apis.io/rose-rocket/skills/rose-rocket-receive-webhooks.md
- name: rose-rocket-sync-external-records
  slug: rose-rocket-sync-external-records
  url: https://artifacts.apis.io/rose-rocket/skills/rose-rocket-sync-external-records.md
slug: rose-rocket
tags:
- Transportation
- Logistics
- Freight
- Trucking
- Transportation Management System
- Supply Chain
- Dispatch
- Webhook
- OAuth
- Canada
- Authentication
website: https://www.roserocket.com/
---

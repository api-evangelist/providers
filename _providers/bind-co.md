---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 112
  human_in_the_loop: 11
  name: bind.co Agentic Access
  operation_count: 177
  slug: bind-co-agentic-access
  summary_line: 177 operations · 112 acting · 11 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.bind.co/v1
  baseurl_source: declared
  description: The user's contacts and the roles each contact plays.
  name: bind.co Contacts API
  slug: bind-co-contacts-api
- baseURL: https://api.bind.co/v1
  baseurl_source: declared
  description: The emails bind.co suggests the user sends to their contacts, and the goals behind them. Reading drafts needs `drafts:read` and managing them `drafts:write`; sending one as a real email from the user'
  name: bind.co Drafts API
  slug: bind-co-drafts-api
- baseURL: https://api.bind.co/v1
  baseurl_source: declared
  description: A link that opens, in the user's mail provider, an email a record came from.
  name: bind.co Emails API
  slug: bind-co-emails-api
- baseURL: https://api.bind.co/v1
  baseurl_source: declared
  description: Send a user through consent, exchange the code for tokens, and manage those tokens.
  name: bind.co O Auth2 API
  slug: bind-co-oauth2-api
- baseURL: https://api.bind.co/v1
  baseurl_source: declared
  description: Register the endpoints bind.co sends signed events to, and read what was sent. These routes take your application's own credentials, never a user's token.
  name: bind.co OAuth2 Client Webhook Management (Developer) API
  slug: bind-co-oauth2-client-webhook-management-developer-api
- baseURL: https://api.bind.co/v1
  baseurl_source: declared
  description: Which operation types exist, and each type's record shape, scopes and verbs.
  name: bind.co Operations Catalogue API
  slug: bind-co-operations-catalogue-api
- baseURL: https://api.bind.co/v1
  baseurl_source: declared
  description: Read, correct, confirm and follow up on `cra_eligible_expenses` records.
  name: bind.co Operations:cra Eligible Expenses API
  slug: bind-co-operations-cra-eligible-expenses-api
- baseURL: https://api.bind.co/v1
  baseurl_source: declared
  description: Read, correct, confirm and follow up on `expenses` records.
  name: bind.co Operations:expenses API
  slug: bind-co-operations-expenses-api
- baseURL: https://api.bind.co/v1
  baseurl_source: declared
  description: Read, correct, confirm and follow up on `payroll_operations` records.
  name: bind.co Operations:payroll Operations API
  slug: bind-co-operations-payroll-operations-api
- baseURL: https://api.bind.co/v1
  baseurl_source: declared
  description: Read, correct, confirm and follow up on `to_dos` records.
  name: bind.co Operations:to Dos API
  slug: bind-co-operations-to-dos-api
- baseURL: https://api.bind.co/v1
  baseurl_source: declared
  description: The user's own profile and the companies they belong to.
  name: bind.co Profile API
  slug: bind-co-profile-api
artifact_total: 30
asyncapis:
- description: ''
  name: Bind Co Webhooks
  slug: bind-co-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/bind-co/agentic-access/bind-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bind-co-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bind-co/rate-limits/bind-co-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bind-co-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bind-co/rules/bind-co-rules.yml
  title: ''
  type: Spectral
  url: rules/bind-co-rules.yml
- group: design
  href: https://artifacts.apis.io/bind-co/json-ld/bind-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bind-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/bind-co/vocabulary/bind-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bind-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bind-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bind-co/asyncapi/bind-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bind-co-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bind-co/data-model/bind-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bind-co-data-model.yml
- group: operate
  href: https://artifacts.apis.io/bind-co/changelog/bind-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bind-co-changelog.yml
- group: design
  href: https://artifacts.apis.io/bind-co/conventions/bind-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bind-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/bind-co/conventions/bind-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bind-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/bind-co/authentication/bind-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bind-co-authentication.yml
- group: operate
  href: https://artifacts.apis.io/bind-co/lifecycle/bind-co-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bind-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bind-co/lifecycle/bind-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bind-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bind-co/errors/bind-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bind-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bind-co/conformance/bind-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bind-co-conformance.yml
- group: other
  href: https://artifacts.apis.io/bind-co/overlays/bind-co-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bind-co-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bind-co/llms/bind-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bind-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/bind-co/well-known/bind-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bind-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/bind-co/hosts/bind-co-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bind-co-hosts.yml
- group: build
  href: https://artifacts.apis.io/bind-co/integrations/bind-co-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/bind-co-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bind-co/vendors/bind-co-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/bind-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bind-co/scopes/bind-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bind-co-scopes.yml
- group: auth
  href: https://artifacts.apis.io/bind-co/security/bind-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bind-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bind.co
- group: docs
  title: ''
  type: Documentation
  url: https://bind.co/docs
- group: docs
  title: ''
  type: APIReference
  url: https://bind.co/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://bind.co/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://bind.co/docs/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.bind.co/
- group: start
  title: ''
  type: SignUp
  url: https://portal.bind.co/developers/signup
- group: start
  title: ''
  type: Login
  url: https://portal.bind.co/login
- group: company
  title: ''
  type: Blog
  url: https://bind.co/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bind.co
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.mycroft.io/bind-co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bind.co/terms
- group: commercial
  title: ''
  type: DeveloperTerms
  url: https://bind.co/developer-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bind.co/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://bind.co/llms.txt
- group: other
  title: ''
  type: X
  url: https://x.com/bindDotco
created: '2026-12-24'
description: bind.co provides a consent-scoped inbox API. Developers connect a user's Gmail or Outlook mailbox using OAuth 2.0 with PKCE. The API then returns structured records drawn from that inbox, including contacts and their roles, business records such as receipts and invoices, files, and suggested email drafts. Each record carries source evidence and an inference confidence. Records stay current as new mail arrives, webhooks report changes, and the user's consent limits each application to the records its approved use case allows.
image: https://bind.co/opengraph-image-12o0cb?ec09f8c05b85b129
json_schemas:
- name: ContactProfileResponse
  property_count: 26
  slug: bind-co-contact-profile-response
- name: Draft
  property_count: 29
  slug: bind-co-draft
- name: PayrollOperationsRow
  property_count: 30
  slug: bind-co-payroll-operations-row
- name: PayrollOperationsSearchRequest
  property_count: 29
  slug: bind-co-payroll-operations-search-request
- name: ToDosRow
  property_count: 32
  slug: bind-co-to-dos-row
- name: ToDosSearchRequest
  property_count: 32
  slug: bind-co-to-dos-search-request
jsonld:
- class_count: 120
  name: Bind Co Context
  property_count: 257
  slug: bind-co-context
layout: provider
modified: '2026-12-24'
name: bind.co
nav: Providers
network: true
overview: 'bind.co publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Contacts API, Drafts API, Emails API, and 8 more. Tagged areas include Company, Email, Inbox, Gmail, and Outlook.


  The bind.co catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  bind.co''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, signup flow, engineering blog, and 33 more developer resources.'
plans:
- name: bind.co Plans Pricing
  plan_count: 0
  slug: bind-co-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: bind.co Rate Limits
  slug: bind-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: bind.co API Rules
  rule_count: 71
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 15
  slug: bind-co-rules
scopes:
- name: bind.co Scopes
  scope_count: 17
  slug: bind-co-scopes
  summary_line: 17 scopes · authorizationCode
score:
  band: strong
  composite: 61.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.4
  coverage:
    artifact_dirs: 30
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 84.9
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 71.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: bind.co Authentication
  slug: bind-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: bind.co Domain Security
  slug: bind-co-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: client-reengagement
  slug: bind-co-client-reengagement
  url: https://artifacts.apis.io/bind-co/skills/bind-co-client-reengagement.md
- name: document-collection
  slug: bind-co-document-collection
  url: https://artifacts.apis.io/bind-co/skills/bind-co-document-collection.md
- name: expense-capture
  slug: bind-co-expense-capture
  url: https://artifacts.apis.io/bind-co/skills/bind-co-expense-capture.md
- name: map-your-network
  slug: bind-co-map-your-network
  url: https://artifacts.apis.io/bind-co/skills/bind-co-map-your-network.md
slug: bind-co
tags:
- Company
- Email
- Inbox
- Gmail
- Outlook
- Contacts
- Consent
- OAuth
- Webhook
- AI Agents
website: https://bind.co
---

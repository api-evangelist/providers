---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Surge Agentic Access
  operation_count: 49
  slug: surge-agentic-access
  summary_line: 49 operations · 26 acting
api_count: 1
apis:
- description: 'Remote Streamable HTTP MCP server that lets AI clients inspect accounts, check campaign status, manage numbers and contacts, and send messages in a Surge project. OAuth 2.1 via hq.surge.app or a live '
  name: Surge MCP Server
  slug: surge-mcp-server
- baseURL: https://api.surge.app
  baseurl_source: declared
  description: The Accounts API from Surge, for accounts.
  name: Surge Accounts API
  slug: surge-accounts-api
- baseURL: https://api.surge.app
  baseurl_source: declared
  description: The Audiences API from Surge, for audiences.
  name: Surge Audiences API
  slug: surge-audiences-api
- baseURL: https://api.surge.app
  baseurl_source: declared
  description: The Blasts API from Surge, for blasts.
  name: Surge Blasts API
  slug: surge-blasts-api
- baseURL: https://api.surge.app
  baseurl_source: declared
  description: The Blocked contacts API from Surge, for blocked contacts.
  name: Surge Blocked contacts API
  slug: surge-blocked-contacts-api
- baseURL: https://api.surge.app
  baseurl_source: declared
  description: The Campaigns API from Surge, for campaigns.
  name: Surge Campaigns API
  slug: surge-campaigns-api
- baseURL: https://api.surge.app
  baseurl_source: declared
  description: The Contacts API from Surge, for contacts.
  name: Surge Contacts API
  slug: surge-contacts-api
- baseURL: https://api.surge.app
  baseurl_source: declared
  description: The Messages API from Surge, for messages.
  name: Surge Messages API
  slug: surge-messages-api
- baseURL: https://api.surge.app
  baseurl_source: declared
  description: The Phone numbers API from Surge, for phone numbers.
  name: Surge Phone numbers API
  slug: surge-phone-numbers-api
- baseURL: https://api.surge.app
  baseurl_source: declared
  description: The Recordings API from Surge, for recordings.
  name: Surge Recordings API
  slug: surge-recordings-api
- baseURL: https://api.surge.app
  baseurl_source: declared
  description: The Tokens API from Surge, for tokens.
  name: Surge Tokens API
  slug: surge-tokens-api
- baseURL: https://api.surge.app
  baseurl_source: declared
  description: The Toll-Free Campaigns API from Surge, for toll-free campaigns.
  name: Surge Toll-Free Campaigns API
  slug: surge-toll-free-campaigns-api
- baseURL: https://api.surge.app
  baseurl_source: declared
  description: The Users API from Surge, for users.
  name: Surge Users API
  slug: surge-users-api
- baseURL: https://api.surge.app
  baseurl_source: declared
  description: The Verifications API from Surge, for verifications.
  name: Surge Verifications API
  slug: surge-verifications-api
artifact_total: 35
asyncapis:
- description: ''
  name: Surge Webhooks
  slug: surge-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/surge/agentic-access/surge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/surge-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/surge/rate-limits/surge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/surge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/surge/plans/surge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/surge-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/surge/rules/surge-rules.yml
  title: ''
  type: Spectral
  url: rules/surge-rules.yml
- group: design
  href: https://artifacts.apis.io/surge/json-ld/surge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/surge-context.jsonld
- group: design
  href: https://artifacts.apis.io/surge/vocabulary/surge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/surge-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/surge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/surge/asyncapi/surge-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/surge-webhooks.yml
- group: design
  href: https://artifacts.apis.io/surge/data-model/surge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/surge-data-model.yml
- group: design
  href: https://artifacts.apis.io/surge/components/surge-components.yml
  title: ''
  type: Components
  url: components/surge-components.yml
- group: operate
  href: https://artifacts.apis.io/surge/changelog/surge-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/surge-changelog.yml
- group: design
  href: https://artifacts.apis.io/surge/conventions/surge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/surge-conventions.yml
- group: start
  href: https://artifacts.apis.io/surge/sandbox/surge-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/surge-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.surge.app
- group: auth
  href: https://artifacts.apis.io/surge/security/surge-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/surge-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/surge/scopes/surge-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/surge-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.surge.app/resources/deprecations
- group: design
  href: https://artifacts.apis.io/surge/lifecycle/surge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/surge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/surge/errors/surge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/surge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/surge/conformance/surge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/surge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/surge/llms/surge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/surge-llms.txt
- group: other
  href: https://artifacts.apis.io/surge/a2a/surge-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/surge-a2a.yml
- group: build
  href: https://artifacts.apis.io/surge/mcp/surge-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/surge-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/surge/mcp/surge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/surge-mcp.yml
- group: auth
  href: https://artifacts.apis.io/surge/well-known/surge-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/surge-security.txt
- group: auth
  href: https://artifacts.apis.io/surge/well-known/surge-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/surge-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/surge/well-known/surge-hq-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/surge-hq-security.txt
- group: auth
  href: https://artifacts.apis.io/surge/well-known/surge-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/surge-api-security.txt
- group: agent
  href: https://artifacts.apis.io/surge/well-known/surge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/surge-well-known.yml
- group: other
  href: https://artifacts.apis.io/surge/hosts/surge-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/surge-hosts.yml
- group: build
  href: https://artifacts.apis.io/surge/integrations/surge-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/surge-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/surge/vendors/surge-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/surge-vendors.yml
- group: build
  href: https://artifacts.apis.io/surge/packages/surge-packages.yml
  title: ''
  type: SDKs
  url: packages/surge-packages.yml
- group: build
  href: https://artifacts.apis.io/surge/packages/surge-packages.yml
  title: ''
  type: Packages
  url: packages/surge-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.surge.app\
- group: auth
  href: https://artifacts.apis.io/surge/authentication/surge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/surge-authentication.yml
- group: auth
  href: https://artifacts.apis.io/surge/security/surge-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/surge-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/surge/security/surge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://surge.app
- group: docs
  title: ''
  type: Documentation
  url: https://docs.surge.app
- group: docs
  title: ''
  type: APIReference
  url: https://docs.surge.app/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.surge.app/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/surgeapi
- group: commercial
  title: ''
  type: Pricing
  url: https://surge.app/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://hq.surge.app/users/register
- group: start
  title: ''
  type: Login
  url: https://hq.surge.app/users/log_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://surge.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://surge.app/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://surge.app/changelog/
- group: auth
  title: ''
  type: Security
  url: https://surge.app/security/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.surge.app
- group: other
  title: ''
  type: Subprocessors
  url: https://surge.app/subprocessors/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://surge.app/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://surge.app/dpa/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.surge.app
created: '2026-12-23'
description: Surge (Surge Communications Inc) is a developer platform for adding SMS, MMS and voice to software products. Its REST API at api.surge.app covers accounts for each end customer, 10DLC and toll-free carrier campaign registration, phone number search and purchase, sending messages and blasts, contacts and audiences, phone verification (OTP), call recordings, users and embeddable inbox components, with Standard Webhooks events for delivery and registration status. Surge also runs a remote MCP server at mcp.surge.app and publishes official Python, TypeScript, Ruby and Elixir SDKs.
image: https://surge.app/surge-preview.jpg
json_schemas:
- name: Campaign
  property_count: 12
  slug: surge-campaign
- name: CampaignUpdateParams
  property_count: 9
  slug: surge-campaign-update-params
- name: MessageParams
  property_count: 0
  slug: surge-message-params
- name: PhoneNumberPurchaseParams
  property_count: 8
  slug: surge-phone-number-purchase-params
- name: TollFreeCampaignParams
  property_count: 8
  slug: surge-toll-free-campaign-params
- name: TollFreeCampaignUpdateParams
  property_count: 7
  slug: surge-toll-free-campaign-update-params
jsonld:
- class_count: 80
  name: Surge Context
  property_count: 83
  slug: surge-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.surge.app over streamable HTTP requiring OAuth; 53 tools listed.
  name: Surge MCP Server
  slug: surge-mcp-server
modified: '2026-12-24'
name: Surge
nav: Providers
network: true
overview: 'Surge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Accounts API, Audiences API, Blasts API, and 11 more. Tagged areas include Company, SMS, Messaging, MMS, and Voice.


  The Surge catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Surge''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 48 more developer resources.'
plans:
- name: Surge Plans Pricing
  plan_count: 4
  slug: surge-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: Surge Rate Limits
  slug: surge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Surge API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 8
  slug: surge-rules
scopes:
- name: Surge Scopes
  scope_count: 2
  slug: surge-scopes
  summary_line: 2 scopes
score:
  band: exemplar
  composite: 76.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.41
      facet: regulatory
      mean: 20.4
      score: 49.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 72.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.02
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 82.4
    developer_ergonomics: 64.5
    discoverability: 85.0
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 49.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Surge Authentication
  slug: surge-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Surge Domain Security
  slug: surge-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Surge Vulnerability Disclosure
  slug: surge-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Surge Trust Center
  slug: surge-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 3
skills:
- name: surge-phone-verification
  slug: surge-phone-verification
  url: https://artifacts.apis.io/surge/skills/surge-phone-verification.md
- name: surge-register-campaign
  slug: surge-register-campaign
  url: https://artifacts.apis.io/surge/skills/surge-register-campaign.md
- name: surge-send-sms
  slug: surge-send-sms
  url: https://artifacts.apis.io/surge/skills/surge-send-sms.md
slug: surge
tags:
- Company
- SMS
- Messaging
- MMS
- Voice
- Telecommunications
- 10DLC
- Phone Verification
- MCP
website: https://surge.app
---

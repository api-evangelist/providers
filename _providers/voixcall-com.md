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
  - authentication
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: VoixCall Agentic Access
  operation_count: 20
  slug: voixcall-com-agentic-access
  summary_line: 20 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.voixcall.com/v1
  baseurl_source: declared
  description: The account API from VoixCall, for account.
  name: VoixCall Account API
  slug: voixcall-com-account-api
- baseURL: https://api.voixcall.com/v1
  baseurl_source: declared
  description: The calls API from VoixCall, for calls.
  name: VoixCall Calls API
  slug: voixcall-com-calls-api
- baseURL: https://api.voixcall.com/v1
  baseurl_source: declared
  description: The contacts API from VoixCall, for contacts.
  name: VoixCall Contacts API
  slug: voixcall-com-contacts-api
- baseURL: https://api.voixcall.com/v1
  baseurl_source: declared
  description: The credits API from VoixCall, for credits.
  name: VoixCall Credits API
  slug: voixcall-com-credits-api
- baseURL: https://api.voixcall.com/v1
  baseurl_source: declared
  description: The messages API from VoixCall, for messages.
  name: VoixCall Messages API
  slug: voixcall-com-messages-api
- baseURL: https://api.voixcall.com/v1
  baseurl_source: declared
  description: The numbers API from VoixCall, for numbers.
  name: VoixCall Numbers API
  slug: voixcall-com-numbers-api
- baseURL: https://api.voixcall.com/v1
  baseurl_source: declared
  description: The rates API from VoixCall, for rates.
  name: VoixCall Rates API
  slug: voixcall-com-rates-api
- baseURL: https://api.voixcall.com/v1
  baseurl_source: declared
  description: The Sign up API from VoixCall, for sign up.
  name: VoixCall Sign up API
  slug: voixcall-com-sign-up-api
- baseURL: https://api.voixcall.com/v1
  baseurl_source: declared
  description: The transcripts API from VoixCall, for transcripts.
  name: VoixCall Transcripts API
  slug: voixcall-com-transcripts-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/voixcall-com/capabilities/voixcall-com-capability-edges.yml
  title: VoixCall Business Capability Map
  type: CapabilityMap
  url: capabilities/voixcall-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/voixcall-com/agentic-access/voixcall-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voixcall-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/voixcall-com/rate-limits/voixcall-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voixcall-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/voixcall-com/rules/voixcall-com-rules.yml
  title: ''
  type: Spectral
  url: rules/voixcall-com-rules.yml
- group: design
  href: https://artifacts.apis.io/voixcall-com/json-ld/voixcall-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/voixcall-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/voixcall-com/vocabulary/voixcall-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voixcall-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/voixcall-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/voixcall-com/data-model/voixcall-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/voixcall-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/voixcall-com/changelog/voixcall-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/voixcall-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/voixcall-com/conventions/voixcall-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/voixcall-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/voixcall-com/conventions/voixcall-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voixcall-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/voixcall-com/security/voixcall-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/voixcall-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voixcall-com/authentication/voixcall-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voixcall-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/voixcall-com/lifecycle/voixcall-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/voixcall-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voixcall-com/lifecycle/voixcall-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voixcall-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voixcall-com/errors/voixcall-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voixcall-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voixcall-com/conformance/voixcall-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voixcall-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voixcall-com/llms/voixcall-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voixcall-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/voixcall-com/mcp/voixcall-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voixcall-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/voixcall-com/well-known/voixcall-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/voixcall-com-security.txt
- group: agent
  href: https://artifacts.apis.io/voixcall-com/well-known/voixcall-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voixcall-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/voixcall-com/hosts/voixcall-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voixcall-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/voixcall-com/vendors/voixcall-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voixcall-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/voixcall-com/packages/voixcall-com-packages.yml
  title: ''
  type: Packages
  url: packages/voixcall-com-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@voixcall/sdk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VoixCall
- group: operate
  title: ''
  type: ChangeLog
  url: https://voixcall.com/developers/changelog
- group: auth
  href: https://artifacts.apis.io/voixcall-com/scopes/voixcall-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/voixcall-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/voixcall-com/security/voixcall-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/voixcall-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/voixcall-com/security/voixcall-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voixcall-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voixcall.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://voixcall.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://voixcall.com/developers/reference
- group: docs
  title: ''
  type: APIReference
  url: https://api.voixcall.com/v1/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://voixcall.com/developers/quickstart
- group: company
  title: ''
  type: Blog
  url: https://voixcall.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://voixcall.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voixcall.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voixcall.com/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.voixcall.com/v1/openapi.json
  - status: 401
    url: https://api.voixcall.com/mcp
  - status: 200
    url: https://voixcall.com/
  reason: partner-login
  state: gated
created: '2026-11-28'
description: VoixCall provides an international calling service that enables users to make high-quality voice calls to any phone number worldwide via a browser, iOS or Android app. It offers a pay‑as‑you‑go credit system with rates as low as $0.02 per minute, no subscriptions, and encrypted calls for privacy. The platform targets travelers, expats, businesses and anyone needing affordable global communication.
image: https://voixcall.com/og-image.png
json_schemas:
- name: CallDetail
  property_count: 23
  slug: voixcall-com-call-detail
- name: Quote
  property_count: 19
  slug: voixcall-com-quote
- name: Rate
  property_count: 11
  slug: voixcall-com-rate
- name: TranscriptDetail
  property_count: 13
  slug: voixcall-com-transcript-detail
- name: TranscriptRequested
  property_count: 12
  slug: voixcall-com-transcript-requested
- name: User
  property_count: 7
  slug: voixcall-com-user
jsonld:
- class_count: 32
  name: Voixcall Com Context
  property_count: 103
  slug: voixcall-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.voixcall.com requiring OAuth.
  name: VoixCall MCP Server
  slug: voixcall-com-mcp-yml
modified: '2026-11-28'
name: VoixCall
nav: Providers
network: true
overview: 'VoixCall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Calls API, Contacts API, and 6 more. Tagged areas include Company, Telephony, International Calls, Software-as-a-Service, and Communications.


  The VoixCall catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VoixCall''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 32 more developer resources.'
random_paper: 30
rate_limits:
- limit_count: 21
  name: VoixCall Rate Limits
  slug: voixcall-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: VoixCall API Rules
  rule_count: 70
  severity_counts:
    error: 63
    hint: 0
    info: 6
    warn: 1
  slug: voixcall-com-rules
scopes:
- name: VoixCall Scopes
  scope_count: 13
  slug: voixcall-com-scopes
  summary_line: 13 scopes · authorizationCode
score:
  band: strong
  composite: 64.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.6
      facet: regulatory
      mean: 15.1
      score: 39.1
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 57.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.5
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 78.0
    developer_ergonomics: 59.9
    discoverability: 85.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: VoixCall Authentication
  slug: voixcall-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VoixCall Domain Security
  slug: voixcall-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VoixCall Vulnerability Disclosure
  slug: voixcall-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: create-call
  slug: voixcall-com-create-call
  url: https://artifacts.apis.io/voixcall-com/skills/voixcall-com-create-call.md
slug: voixcall-com
tags:
- Company
- Telephony
- International Calls
- Software-as-a-Service
- Communications
website: https://voixcall.com/
---

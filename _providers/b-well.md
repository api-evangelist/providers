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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: b.well Agentic Access
  operation_count: 3
  slug: b-well-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 2
apis:
- description: 'Federated GraphQL gateway plus REST endpoints that let end-user applications read and write a person''s health data, manage data-source connections, handle consent, and coordinate care workflows in an '
  name: b.well Application APIs
  slug: application-apis
- description: System-level FHIR R4 API over b.well's normalized clinical data store, built on the open-source Helix FHIR Server. Supports standard FHIR REST search, $everything bulk patient retrieval, International
  name: b.well FHIR Server
  slug: fhir-server
- description: A b.well-hosted Model Context Protocol server that exposes a catalog of healthcare agents/tools — insurance coverage validation, FHIR record and lab retrieval, patient summaries, provider search, appo
  name: b.well Health SDK for AI (MCP Server)
  slug: health-sdk-for-ai-mcp
- baseURL: https://api.client-sandbox.icanbwell.com/v1
  baseurl_source: declared
  description: The Users API from b.well — 2 operation(s) for users.
  name: b.well Users API
  phrasing_intents:
  - id: postUsersByIdDataExports
    intent: Export a user's personal health data
    question: How do I export a user's personal health data for a GDPR request?
  - id: deleteUsersById
    intent: Delete a user's profile
    question: How do I delete a user's profile and associated data?
  phrasing_ops: 2
  slug: b-well-users-api
- baseURL: https://api.client-sandbox.icanbwell.com/v1
  baseurl_source: declared
  description: The Webhook API from b.well — 1 operation(s) for webhook.
  name: b.well Webhook API
  phrasing_intents:
  - id: postWebhook
    intent: Receive a bwell async operation event
    question: How do I receive bwell async operation events?
  phrasing_ops: 1
  slug: b-well-webhook-api
artifact_total: 26
asyncapis:
- description: ''
  name: B Well Webhooks
  slug: b-well-webhooks
collections:
- collection_type: open
  name: Client Webhook API
  slug: open-b-well-client-webhook-api
- collection_type: open
  name: bwell User Data Operations
  slug: open-b-well-user-data-operations
- collection_type: open
  name: bwell User Data Operations Users API
  slug: open-b-well-users-api
- collection_type: open
  name: Client Webhook API
  slug: open-b-well-webhook-api
common:
- group: company
  title: ''
  type: Blog
  url: https://resources.icanbwell.com/resource-type/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://resources.icanbwell.com/feed/
- group: other
  href: https://artifacts.apis.io/b-well/overlays/b-well-client-webhook-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/b-well-client-webhook-api-overlay.yaml
- group: operate
  title: ''
  type: Releases
  url: https://github.com/icanbwell/fhir-server/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/icanbwell/fhir-server/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/icanbwell/fhir-server/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/b-well/agentic-access/b-well-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/b-well-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.icanbwell.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.bwell.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bwell.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://developer.bwell.com/reference/ts-sdk-apireference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.bwell.com/docs/welcome
- group: auth
  href: https://artifacts.apis.io/b-well/authentication/b-well-authentication.yml
  title: ''
  type: Authentication
  url: authentication/b-well-authentication.yml
- group: auth
  href: https://artifacts.apis.io/b-well/scopes/b-well-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/b-well-scopes.yml
- group: operate
  title: ''
  type: Support
  url: mailto:support@icanbwell.com
- group: company
  title: ''
  type: Blog
  url: https://resources.icanbwell.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/icanbwell
- group: start
  title: ''
  type: Login
  url: https://developer.bwell.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.icanbwell.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.icanbwell.com/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bwell.com
- group: operate
  href: https://artifacts.apis.io/b-well/changelog/b-well-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/b-well-changelog.yml
- group: design
  href: https://artifacts.apis.io/b-well/lifecycle/b-well-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/b-well-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/b-well/packages/b-well-packages.yml
  title: ''
  type: Packages
  url: packages/b-well-packages.yml
- group: build
  href: https://artifacts.apis.io/b-well/packages/b-well-packages.yml
  title: ''
  type: SDKs
  url: packages/b-well-packages.yml
- group: agent
  href: https://artifacts.apis.io/b-well/well-known/b-well-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/b-well-well-known.yml
- group: auth
  href: https://artifacts.apis.io/b-well/well-known/b-well-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/b-well-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.icanbwell.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/b-well/security/b-well-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/b-well-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/b-well/security/b-well-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/b-well-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/b-well/llms/b-well-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/b-well-llms.txt
- group: agent
  href: https://artifacts.apis.io/b-well/mcp/b-well-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/b-well-mcp.yml
- group: build
  href: https://artifacts.apis.io/b-well/mcp/b-well-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/b-well-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/b-well/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/b-well/conformance/b-well-conformance.yml
  title: ''
  type: Conformance
  url: conformance/b-well-conformance.yml
- group: design
  href: https://artifacts.apis.io/b-well/errors/b-well-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/b-well-problem-types.yml
- group: design
  href: https://artifacts.apis.io/b-well/conventions/b-well-conventions.yml
  title: ''
  type: Conventions
  url: conventions/b-well-conventions.yml
- group: start
  href: https://artifacts.apis.io/b-well/sandbox/b-well-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/b-well-sandbox.yml
- group: design
  href: https://artifacts.apis.io/b-well/components/b-well-components.yml
  title: ''
  type: Components
  url: components/b-well-components.yml
- group: design
  href: https://artifacts.apis.io/b-well/data-model/b-well-data-model.yml
  title: ''
  type: DataModel
  url: data-model/b-well-data-model.yml
- group: design
  href: https://artifacts.apis.io/b-well/asyncapi/b-well-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/b-well-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/b-well/plans/b-well-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/b-well-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/b-well/rate-limits/b-well-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/b-well-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/b-well/security/b-well-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/b-well-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/b-well/security/b-well-trust-center.yml
  title: ''
  type: Compliance
  url: security/b-well-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/b-well/terms/b-well-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/b-well-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/b-well/privacy/b-well-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/b-well-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/b-well/compliance/b-well-compliance.yml
  title: ''
  type: Attestations
  url: compliance/b-well-compliance.yml
- group: other
  href: https://artifacts.apis.io/b-well/eligibility/b-well-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/b-well-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/b-well/ai-preferences/b-well-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/b-well-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/b-well/data-license/b-well-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/b-well-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/icanbwell/langchain-ai-skills-framework
created: '2026-08-06'
description: b.well Connected Health is a Baltimore-based digital health platform that unifies a person's fragmented medical, pharmacy, claims, wearable and lab data into a single FHIR-native longitudinal health record, then exposes that record to partner applications through a developer platform. The company operates a consumer-mediated health data network spanning millions of providers, health plans, HIEs/HINs, TEFCA QHINs and CMS-aligned networks, and licenses it to health systems, payers, employers and retail health brands who embed it in their own apps. Its developer surface is built around four Health SDKs (Web/TypeScript, Android/Kotlin, iOS/Swift and an AI SDK that speaks Model Context Protocol), a federated GraphQL gateway, REST endpoints for user data operations and webhooks, and a FHIR R4 server (the open-source Helix FHIR Server) supporting $everything and International Patient Summary retrieval. Authentication is OAuth 2.0 throughout — token exchange with OIDC for end-user context,
  client credentials for system-to-system access, and HMAC-SHA512 request signing on the user data operations API.
finops:
- has_sources: true
  method: derived
  name: b.well Finops
  primary_unit: ''
  service_category: ''
  slug: b-well-finops
  template: true
image: https://www.icanbwell.com/wp-content/uploads/2023/01/bwell-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.client-sandbox.icanbwell.com over HTTP; 31 tools listed.
  name: b.well MCP Server
  slug: bwell-mcp-fhir-agent
modified: '2026-10-06'
name: b.well
nav: Providers
network: true
overview: 'b.well publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Users API, Webhook API, and 3 more. Tagged areas include Company, Health, Healthcare, Digital Health, and FHIR.


  The b.well catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  b.well''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, support, changelog, and 45 more developer resources.'
plans:
- name: b.well Plans Pricing
  plan_count: 0
  slug: b-well-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: b.well Rate Limits
  slug: b-well-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: b.well API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: b-well-rules
scopes:
- name: b.well Scopes
  scope_count: 4
  slug: b-well-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.27
      facet: regulatory
      mean: 12.1
      score: 40.6
      weight: 0.15
    - against: base
      contribution: -0.76
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.41
  coverage:
    artifact_dirs: 43
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 57.0
    developer_ergonomics: 72.7
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  open_source:
    applies: true
    score: 50.0
  previous_composite: 60.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 40.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/b-well/b-well-2026-08-07T162052.png
security:
- kind: authentication
  name: b.well Authentication
  slug: b-well-authentication
  summary_line: oauth2/apiKey · 7 schemes
- kind: domain-security
  name: b.well Domain Security
  slug: b-well-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: b.well Vulnerability Disclosure
  slug: b-well-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: b.well Trust Center
  slug: b-well-trust-center
  summary_line: HITRUST, NIST Cybersecurity Framework (CSF), HIPAA
skill_count: 5
skills:
- name: Answer a patient's insurance question
  slug: b-well-answer-an-insurance-question
  url: https://artifacts.apis.io/b-well/skills/b-well-answer-an-insurance-question.md
- name: Find a provider and book an appointment
  slug: b-well-book-an-appointment
  url: https://artifacts.apis.io/b-well/skills/b-well-book-an-appointment.md
- name: Connect a patient to a health data source
  slug: b-well-connect-a-data-source
  url: https://artifacts.apis.io/b-well/skills/b-well-connect-a-data-source.md
- name: Honor a user's data export or deletion request
  slug: b-well-honor-a-data-rights-request
  url: https://artifacts.apis.io/b-well/skills/b-well-honor-a-data-rights-request.md
- name: Retrieve a patient's health records
  slug: b-well-retrieve-health-records
  url: https://artifacts.apis.io/b-well/skills/b-well-retrieve-health-records.md
slug: b-well
tags:
- Company
- Health
- Healthcare
- Digital Health
- FHIR
- Health Data
- Interoperability
- Patient Access
- Health Records
- MCP
website: https://www.icanbwell.com/
---

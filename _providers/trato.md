---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://enterprise.api.trato.io
  baseurl_source: declared
  description: Create, configure, send, sign and manage contracts.
  name: Trato Contracts API
  slug: trato-contracts-api
- baseURL: https://enterprise.api.trato.io
  baseurl_source: declared
  description: Attach custom metadata properties to a contract.
  name: Trato Custom Properties API
  slug: trato-custom-properties-api
- baseURL: https://enterprise.api.trato.io
  baseurl_source: declared
  description: Manage participants (signers) on a contract.
  name: Trato Participants API
  slug: trato-participants-api
- baseURL: https://enterprise.api.trato.io
  baseurl_source: declared
  description: Manage read-only observers of a contract.
  name: Trato Spectators API
  slug: trato-spectators-api
- baseURL: https://enterprise.api.trato.io
  baseurl_source: declared
  description: List reusable contract templates.
  name: Trato Templates API
  slug: trato-templates-api
artifact_total: 15
asyncapis:
- description: TRATO delivers contract and milestone lifecycle events to subscriber URLs as HTTP POST callbacks. Webhooks are configured in the user profile per event type. Each request carries an `X-Trato-Secret` h
  name: TRATO Webhooks
  slug: trato-webhooks-asyncapi
collections:
- collection_type: open
  name: TRATO Contract Contracts API
  slug: open-trato-contracts-api
- collection_type: open
  name: TRATO Contract Contracts Custom Properties API
  slug: open-trato-custom-properties-api
- collection_type: open
  name: TRATO Contract Contracts Participants API
  slug: open-trato-participants-api
- collection_type: open
  name: TRATO Contract Contracts Spectators API
  slug: open-trato-spectators-api
- collection_type: open
  name: TRATO Contract Contracts Templates API
  slug: open-trato-templates-api
common:
- group: company
  title: ''
  type: Website
  url: https://trato.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.trato.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.trato.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.trato.io/contracts
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.trato.io/
- group: company
  title: ''
  type: Blog
  url: https://blog.trato.io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trato.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/contratosapp
- group: operate
  title: ''
  type: Support
  url: https://trato.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://trato.io/#pricing
- group: start
  title: ''
  type: Login
  url: https://clm.trato.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trato.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trato.io/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tratolegaltech/
- group: auth
  href: https://artifacts.apis.io/trato/authentication/trato-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trato-authentication.yml
- group: design
  href: https://artifacts.apis.io/trato/asyncapi/trato-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/trato-webhooks-asyncapi.yml
- group: docs
  href: https://artifacts.apis.io/trato/asyncapi/trato-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/trato-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/trato/mcp/trato-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/trato-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trato/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/trato/sandbox/trato-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trato-sandbox.yml
- group: design
  href: https://artifacts.apis.io/trato/conventions/trato-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trato-conventions.yml
- group: design
  href: https://artifacts.apis.io/trato/errors/trato-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trato-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trato/data-model/trato-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trato-data-model.yml
- group: design
  href: https://artifacts.apis.io/trato/lifecycle/trato-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trato-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trato/conformance/trato-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trato-conformance.yml
- group: auth
  href: https://artifacts.apis.io/trato/security/trato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trato-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/trato/well-known/trato-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trato-well-known.yml
- group: agent
  href: https://artifacts.apis.io/trato/llms/trato-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trato-llms.txt
- group: other
  href: https://artifacts.apis.io/trato/overlays/trato-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trato-openapi-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/trato/terms/trato-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trato-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trato/privacy/trato-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trato-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trato/eligibility/trato-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trato-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trato/ai-preferences/trato-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trato-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trato/data-license/trato-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trato-data-license.yml
created: '2026-07-17'
description: TRATO is an AI-powered Contract Lifecycle Management (CLM) and electronic signature platform used by more than 180,000 users to centralize, draft, approve, sign and track contracts. It offers template-based smart drafting, automated approval routing, real-time contract tracking, and secure e-signatures, with multi-jurisdiction legal expertise across Mexico, Spain and Germany and support for Mexican NOM-151 advanced electronic signatures. TRATO exposes a JWT-authenticated REST API (Contracts, Templates, Milestones) and webhook events for programmatic contract generation and integration with CRM, document management and payment systems. Founded in 2014 in Mexico City and backed by 500 Global.
image: https://trato.io
layout: provider
modified: '2026-07-21'
name: Trato
nav: Providers
network: true
overview: 'Trato is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Contracts API, Custom Properties API, Participants API, and 2 more. Tagged areas include Company, Contract Management, Contract Lifecycle Management, E-Signature, and Legal Tech.


  The Trato catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Trato''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, authentication, and 27 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Trato API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 3
  slug: trato-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.78
  coverage:
    artifact_dirs: 30
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 21.8
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 31.0
  previous_composite: 41.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/trato/trato-2026-08-17T082426.png
security:
- kind: authentication
  name: Trato Authentication
  slug: trato-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Trato Domain Security
  slug: trato-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Create and send a TRATO contract for signature
  slug: trato-create-and-send-contract
  url: https://artifacts.apis.io/trato/skills/trato-create-and-send-contract.md
slug: trato
tags:
- Company
- Contract Management
- Contract Lifecycle Management
- E-Signature
- Legal Tech
- Document Management
- Workflow Automation
- Legal
website: https://trato.io
---

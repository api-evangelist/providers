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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: UrbanFox Agentic Access
  operation_count: 14
  slug: urbanfox-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.demo-retail.urbanfox.io
  baseurl_source: declared
  description: Fraud case retrieval and updates.
  name: UrbanFox Cases API
  slug: urbanfox-cases-api
- baseURL: https://api.demo-retail.urbanfox.io
  baseurl_source: declared
  description: End-user account retrieval, creation, updates, and deletion.
  name: UrbanFox End User Accounts API
  slug: urbanfox-end-user-accounts-api
- baseURL: https://api.demo-retail.urbanfox.io
  baseurl_source: declared
  description: Aggregated tenant metrics and time-series reporting.
  name: UrbanFox Metrics API
  slug: urbanfox-metrics-api
- baseURL: https://api.demo-retail.urbanfox.io
  baseurl_source: declared
  description: Tenant integration snippet retrieval.
  name: UrbanFox Snippet API
  slug: urbanfox-snippet-api
- baseURL: https://api.demo-retail.urbanfox.io
  baseurl_source: declared
  description: Tenant details and tenant authentication credentials.
  name: UrbanFox Tenants API
  slug: urbanfox-tenants-api
- baseURL: https://api.demo-retail.urbanfox.io
  baseurl_source: declared
  description: OAuth token generation for machine-to-machine authentication.
  name: UrbanFox O Auth API
  slug: urbanfox-oauth-api
artifact_total: 22
collections:
- collection_type: open
  name: UrbanFox Customer Cases API
  slug: open-urbanfox-cases-api
- collection_type: open
  name: UrbanFox Customer Cases End User Accounts API
  slug: open-urbanfox-end-user-accounts-api
- collection_type: open
  name: UrbanFox Customer Cases Metrics API
  slug: open-urbanfox-metrics-api
- collection_type: open
  name: UrbanFox Customer Cases OAuth API
  slug: open-urbanfox-oauth-api
- collection_type: open
  name: UrbanFox Customer Cases Snippet API
  slug: open-urbanfox-snippet-api
- collection_type: open
  name: UrbanFox Customer Cases Tenants API
  slug: open-urbanfox-tenants-api
common:
- group: commercial
  href: https://artifacts.apis.io/urbanfox/plans/urbanfox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/urbanfox-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/urbanfox/overlays/urbanfox-customer-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/urbanfox-customer-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://urbanfox.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.urbanfox.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.urbanfox.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.urbanfox.io/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.urbanfox.io/tutorials/first-api-call
- group: operate
  title: ''
  type: Support
  url: https://docs.urbanfox.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.urbanfox.io/privacy-policy
- group: commercial
  title: Plans (Free trial / Business / Enterprise) published on the homepage
  type: Pricing
  url: https://www.urbanfox.io/
- group: start
  title: Sign Up (homepage call-to-action form)
  type: SignUp
  url: https://2ffr2z.share-eu1.hsforms.com/2wcLUdqqOSWOmGkVadK7V0g
- group: agent
  href: https://artifacts.apis.io/urbanfox/llms/urbanfox-llms.txt
  title: Published at https://docs.urbanfox.io/llms.txt
  type: LLMsTxt
  url: llms/urbanfox-llms.txt
- group: auth
  href: https://artifacts.apis.io/urbanfox/authentication/urbanfox-authentication.yml
  title: ''
  type: Authentication
  url: authentication/urbanfox-authentication.yml
- group: auth
  href: https://artifacts.apis.io/urbanfox/scopes/urbanfox-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/urbanfox-scopes.yml
- group: auth
  href: https://artifacts.apis.io/urbanfox/security/urbanfox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urbanfox-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/urbanfox/agentic-access/urbanfox-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/urbanfox-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/urbanfox/mcp/urbanfox-mcp.yml
  title: Candidate MCP tool surface derived from the OpenAPI (no official server)
  type: X-MCPServerCandidate
  url: mcp/urbanfox-mcp.yml
- group: design
  href: https://artifacts.apis.io/urbanfox/conformance/urbanfox-conformance.yml
  title: ''
  type: Conformance
  url: conformance/urbanfox-conformance.yml
- group: design
  href: https://artifacts.apis.io/urbanfox/errors/urbanfox-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/urbanfox-problem-types.yml
- group: design
  href: https://artifacts.apis.io/urbanfox/lifecycle/urbanfox-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/urbanfox-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/urbanfox/conventions/urbanfox-conventions.yml
  title: ''
  type: Conventions
  url: conventions/urbanfox-conventions.yml
- group: design
  href: https://artifacts.apis.io/urbanfox/components/urbanfox-components.yml
  title: ''
  type: Components
  url: components/urbanfox-components.yml
- group: design
  href: https://artifacts.apis.io/urbanfox/data-model/urbanfox-data-model.yml
  title: ''
  type: DataModel
  url: data-model/urbanfox-data-model.yml
- group: build
  href: https://artifacts.apis.io/urbanfox/packages/urbanfox-packages.yml
  title: Registry search record - no first-party SDKs published
  type: Packages
  url: packages/urbanfox-packages.yml
- group: agent
  href: https://artifacts.apis.io/urbanfox/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: UrbanFox is an AI-powered online payment fraud detection and prevention platform that uses generative AI and behavioral intelligence - rather than static rule-sets - to detect payment fraud, account takeover, and bot traffic across transactions, sessions, and accounts. The Techstars-backed company ships a tenant-scoped Customer API (OAuth 2.0 client credentials) for fraud case management, end-user account management, activity metrics, credential rotation, and clickstream collector integration.
image: https://www.urbanfox.io/hubfs/Favicon.png
layout: provider
modified: '2026-07-21'
name: UrbanFox
nav: Providers
network: true
overview: 'UrbanFox publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Cases API, End User Accounts API, Metrics API, and 3 more. Tagged areas include Fraud Prevention, Payment Fraud, Account Takeover, Bot Detection, and Risk Management.


  The UrbanFox catalog on APIs.io includes 1 Spectral governance ruleset.


  UrbanFox''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 18 more developer resources.'
plans:
- name: UrbanFox Plans Pricing
  plan_count: 0
  slug: urbanfox-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: UrbanFox API Rules
  rule_count: 77
  severity_counts:
    error: 68
    hint: 0
    info: 5
    warn: 4
  slug: urbanfox-rules
scopes:
- name: UrbanFox Scopes
  scope_count: 13
  slug: urbanfox-scopes
  summary_line: 13 scopes · clientCredentials
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 19.5
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.87
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 62.0
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/urbanfox/urbanfox-2026-08-17T082646.png
security:
- kind: authentication
  name: UrbanFox Authentication
  slug: urbanfox-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: UrbanFox Domain Security
  slug: urbanfox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Authenticate and list fraud cases
  slug: urbanfox-authenticate-and-list-cases
  url: https://artifacts.apis.io/urbanfox/skills/urbanfox-authenticate-and-list-cases.md
- name: Investigate and close a fraud case
  slug: urbanfox-investigate-and-close-case
  url: https://artifacts.apis.io/urbanfox/skills/urbanfox-investigate-and-close-case.md
- name: Manage end-user accounts
  slug: urbanfox-manage-end-user-accounts
  url: https://artifacts.apis.io/urbanfox/skills/urbanfox-manage-end-user-accounts.md
- name: Query tenant activity metrics
  slug: urbanfox-query-metrics
  url: https://artifacts.apis.io/urbanfox/skills/urbanfox-query-metrics.md
slug: urbanfox
tags:
- Fraud Prevention
- Payment Fraud
- Account Takeover
- Bot Detection
- Risk Management
- Security
- Artificial Intelligence
- E-Commerce
website: https://urbanfox.io/
---

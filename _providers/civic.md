---
access_model:
  confidence: medium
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
  - security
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: Civic Agentic Access
  operation_count: 7
  slug: civic-agentic-access
  summary_line: 7 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Civic Hub is a Model Context Protocol gateway that provides AI agents with secure, audited access to 80+ external tools and services through a single Streamable HTTP endpoint. Authentication uses 30-d
  name: Civic Hub MCP API
  slug: civic-hub-mcp-api
- description: Civic Auth provides OAuth 2.0 and PKCE-based authentication for web and mobile applications with support for email, Google, and Web3 wallet sign-in. Includes embedded wallet provisioning on Solana and
  name: Civic Auth API
  slug: civic-auth-api
- baseURL: https://app.civic.com/hub/mcp
  baseurl_source: declared
  description: Issue and manage Civic Passes
  name: Civic Pass API
  phrasing_intents:
  - id: listPass
    intent: List issued Civic Passes
    question: Which Civic Passes have I issued to users?
  - id: issuePass
    intent: Issue a Civic Pass to a wallet
    question: How do I issue a Civic Pass to a user's wallet?
  - id: getPass
    intent: Get a Civic Pass's details
    question: What are the details of a Civic Pass I issued?
  - id: patchPass
    intent: Update a Civic Pass's status or expiry
    question: Can I change a Civic Pass's status or expire it early?
  - id: deletePass
    intent: Revoke a Civic Pass
    question: How do I revoke a Civic Pass so it can't be used again?
  phrasing_ops: 5
  slug: civic-pass-api
- baseURL: https://app.civic.com/hub/mcp
  baseurl_source: declared
  description: Get user PII and approve / reject receipt of PII
  name: Civic Piirequest API
  phrasing_intents:
  - id: getPii
    intent: Get a user's PII before issuing a pass
    question: How do I retrieve the PII a user submitted before issuing their Civic Pass?
  - id: updatePiiReceipt
    intent: Approve or reject a user's Civic Pass
    question: How do I approve a user's Civic Pass after reviewing their PII?
  phrasing_ops: 2
  slug: civic-piirequest-api
artifact_total: 24
collections:
- collection_type: postman
  name: Civic Customer pass API
  slug: postman-civic-pass-api
- collection_type: postman
  name: Civic Customer pass piirequest API
  slug: postman-civic-piirequest-api
- collection_type: open
  name: Civic Customer pass API
  slug: open-civic-pass-api
- collection_type: open
  name: Civic Customer pass piirequest API
  slug: open-civic-piirequest-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.civic.com/feed.xml
- group: other
  href: https://artifacts.apis.io/civic/capabilities/civic-capability-edges.yml
  title: Civic Business Capability Map
  type: CapabilityMap
  url: capabilities/civic-capability-edges.yml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/civicteam/typescript-sdk/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/civic/overview
- group: agent
  href: https://artifacts.apis.io/civic/agentic-access/civic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/civic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/civic/security/civic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/civic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/civic/authentication/civic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/civic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/civic/scopes/civic-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/civic-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.civic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.civic.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.civic.com/civic/quickstart
- group: start
  title: ''
  type: Portal
  url: https://app.civic.com
- group: start
  title: ''
  type: Signup
  url: https://app.civic.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.civic.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/civic/plans/civic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/civic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/civic/rate-limits/civic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/civic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/civic/finops/civic-finops.yml
  title: ''
  type: FinOps
  url: finops/civic-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.civic.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.civic.com/civic/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/civicteam
- group: auth
  title: ''
  type: Security
  url: https://docs.civic.com/civic/reference/security
- group: operate
  title: ''
  type: Contact
  url: mailto:bd@civic.com
- group: commercial
  href: https://artifacts.apis.io/civic/terms/civic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/civic-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/civic/data-license/civic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/civic-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/civicteam/openclaw-civic-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/civicteam/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/civicteam/civic-gads
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/civicteam/civic-mcp-gateway
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/civicteam/openclaw-google
created: '2026-06-14'
description: Civic is a digital identity and security platform offering authentication, identity verification, and AI agent security infrastructure. Core products include Civic Hub (a Model Context Protocol gateway with guardrails, audit logging, secret management, and instant revocation for AI agents connecting to tools), Civic Auth (OAuth 2.0 / PKCE authentication for web and mobile apps with email, Google, and Web3 wallet sign-in plus embedded wallets on Solana and EVM chains), and Civic Labs (open-source agent infrastructure components). Originally known as a Web3 identity and KYC verification platform issuing Civic Passes (non-transferable on-chain tokens representing verified user attributes), Civic has evolved into a broader agent security layer. The Hub MCP gateway exposes a single Streamable HTTP endpoint backed by 80+ pre-built MCP server integrations and is compatible with 23+ AI agent frameworks.
examples:
- key_count: 4
  name: Civic Pass Get
  slug: civic-pass-get
- key_count: 4
  name: Civic Pass Issue
  slug: civic-pass-issue
- key_count: 4
  name: Civic Pass List
  slug: civic-pass-list
- key_count: 4
  name: Civic Pass Update
  slug: civic-pass-update
- key_count: 4
  name: Civic Pii Get
  slug: civic-pii-get
finops:
- has_sources: true
  method: derived
  name: Civic Finops
  primary_unit: identified accounts / month
  service_category: ''
  slug: civic-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/civic.png
json_schemas:
- name: Civic Pass Customer API Schemas
  property_count: 0
  slug: civic-pass-customer-api
jsonld:
- class_count: 2
  name: Civic Pass Context
  property_count: 25
  slug: civic-pass-context
layout: provider
modified: '2026-10-06'
name: Civic
nav: Providers
network: true
overview: 'Civic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Pass API, Piirequest API, and 2 more. Tagged areas include AI Agents, Authentication, Digital Identity, Identity Verification, and KYC.


  The Civic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Civic''s developer surface includes authentication, documentation, getting-started guide, developer portal, signup flow, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: Civic Plans Pricing
  plan_count: 7
  slug: civic-plans-pricing
- name: Civic Price Estimates
  plan_count: 0
  slug: civic-price-estimates
random_paper: 6
rate_limits:
- limit_count: 2
  name: Civic Rate Limits
  slug: civic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Civic — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: civic-jsonschema-spectral-rules
scopes:
- name: Civic Scopes
  scope_count: 2
  slug: civic-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 55.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.99
  coverage:
    artifact_dirs: 30
    catalog_earned: 65.3
    catalog_earned_first_party: 12.0
    catalog_gap: 49.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 9.8
    contract_quality: 67.4
    developer_ergonomics: 67.9
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 55.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/civic/civic-2026-06-20T174430.png
security:
- kind: authentication
  name: Civic Authentication
  slug: civic-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Civic Domain Security
  slug: civic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: civic
tags:
- AI Agents
- Authentication
- Digital Identity
- Identity Verification
- KYC
- MCP
- OAuth
- Security
- Solana
- Web3
- Wallets
website: https://www.civic.com/
---

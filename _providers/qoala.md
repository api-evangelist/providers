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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    idempotency: documented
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
    pagination_ratio: na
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
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Qoala Agentic Access
  operation_count: 12
  slug: qoala-agentic-access
  summary_line: 12 operations · 9 acting
api_count: 14
apis:
- baseURL: https://api.qoala.app
  baseurl_source: declared
  description: 'Session management for the Qoala for Enterprise platform — create an authentication session from an email and security code, and refresh it with a refresh token. Returns a JWT access token, a refresh '
  name: Qoala Authentication API
  slug: qoala-authentication-api
- baseURL: https://api.qoala.app
  baseurl_source: declared
  description: Policy API documentation consist of create policy, get policy detail or status, policy cancellation and policy activation.
  name: Qoala API Specification API
  slug: qoala-api-specification-api
artifact_total: 15
asyncapis:
- description: ''
  name: Qoala Webhooks
  slug: qoala-webhooks
collections:
- collection_type: open
  name: Qoala API Specification API
  slug: open-qoala-api-specification-api
- collection_type: open
  name: Authentication API
  slug: open-qoala-authentication-api
common:
- group: agent
  href: https://artifacts.apis.io/qoala/agentic-access/qoala-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qoala-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/qoala/security/qoala-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qoala-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qoala/authentication/qoala-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qoala-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://qoala.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.qoala.app/reference/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qoala.app/reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.qoala.app/reference/api-integration
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.qoala.app/reference/introduction
- group: auth
  title: ''
  type: Authentication
  url: https://docs.qoala.app/reference/authentication
- group: operate
  title: ''
  type: Support
  url: https://www.qoala.app/id-en/faq
- group: start
  title: ''
  type: SignUp
  url: https://www.qoala.app/id-en/account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qoala.app/id-en/privacy-notice
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qoala-engineering
- group: company
  title: ''
  type: Partners
  url: https://www.qoala.app/id-en/partnership
- group: agent
  href: https://artifacts.apis.io/qoala/well-known/qoala-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qoala-well-known.yml
- group: agent
  href: https://artifacts.apis.io/qoala/llms/qoala-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qoala-llms.txt
- group: agent
  title: ''
  type: MCPServer
  url: https://docs.qoala.app/mcp
- group: agent
  href: https://artifacts.apis.io/qoala/mcp/qoala-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qoala-mcp.yml
- group: build
  href: https://artifacts.apis.io/qoala/mcp/qoala-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/qoala-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/qoala/conventions/qoala-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qoala-conventions.yml
- group: design
  href: https://artifacts.apis.io/qoala/conventions/qoala-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/qoala-conventions.yml
- group: design
  href: https://artifacts.apis.io/qoala/errors/qoala-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qoala-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qoala/lifecycle/qoala-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/qoala-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/qoala/conformance/qoala-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qoala-conformance.yml
- group: start
  href: https://artifacts.apis.io/qoala/sandbox/qoala-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/qoala-sandbox.yml
- group: design
  href: https://artifacts.apis.io/qoala/data-model/qoala-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qoala-data-model.yml
- group: design
  href: https://artifacts.apis.io/qoala/asyncapi/qoala-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/qoala-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/qoala/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/qoala/skills/qoala-activate-gadget-policy.md
  title: Activate a Qoala gadget policy after verification
  type: AgentSkill
  url: skills/qoala-activate-gadget-policy.md
- group: agent
  href: https://artifacts.apis.io/qoala/skills/qoala-authenticate-session.md
  title: Create and refresh a Qoala Enterprise session
  type: AgentSkill
  url: skills/qoala-authenticate-session.md
- group: agent
  href: https://artifacts.apis.io/qoala/skills/qoala-cancel-policy.md
  title: Cancel a Qoala policy
  type: AgentSkill
  url: skills/qoala-cancel-policy.md
- group: agent
  href: https://artifacts.apis.io/qoala/skills/qoala-file-and-track-claim.md
  title: File and track a Qoala claim
  type: AgentSkill
  url: skills/qoala-file-and-track-claim.md
- group: agent
  href: https://artifacts.apis.io/qoala/skills/qoala-issue-policy.md
  title: Issue a Qoala insurance policy (asynchronous)
  type: AgentSkill
  url: skills/qoala-issue-policy.md
- group: other
  href: https://artifacts.apis.io/qoala/privacy/qoala-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qoala-privacy-policy.yml
created: '2026-08-05'
description: 'Qoala is a Southeast Asian omni-channel insurtech, headquartered in Jakarta and operating across Indonesia, Malaysia, Thailand and Vietnam, that distributes personal and embedded insurance through a consumer app, an agent platform (Qoala Plus) and a partner/enterprise API. Qoala for Enterprise exposes a partner-facing REST API covering policy issuance and claim handling across travel (flight, train, bus, hotel, experience), gadget, goods, vehicle, logistics, health, credit and credit-life product lines. Policy creation is asynchronous: partners POST a quotation, receive a quotation number as acknowledgement, and are notified of the issued policy through a partner callback webhook. Authentication is by partner API key in the x-api-key header.'
image: https://assets.qoala.app/images/icons/qoala.png
layout: provider
mcp_servers:
- description: ''
  name: Qoala MCP Server
  slug: mcp
modified: '2026-08-05'
name: Qoala
nav: Providers
network: true
overview: 'Qoala publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Authentication API and API Specification API. Tagged areas include Insurance, Insurtech, Embedded Insurance, Policies, and Claims.


  The Qoala catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Qoala''s developer surface includes authentication, documentation, API reference, getting-started guide, support, signup flow, sandbox, and 27 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Qoala API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 6
    warn: 1
  slug: qoala-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.32
      facet: regulatory
      mean: 16.6
      score: 14.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.28
  coverage:
    artifact_dirs: 27
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 59.1
    developer_ergonomics: 62.2
    discoverability: 76.7
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: derived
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
    regime: Insurance
    regime_id: insurance
    score: 14.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qoala/qoala-2026-08-17T081418.png
security:
- kind: authentication
  name: Qoala Authentication
  slug: qoala-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Qoala Domain Security
  slug: qoala-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Activate a Qoala gadget policy after verification
  slug: qoala-activate-gadget-policy
  url: https://artifacts.apis.io/qoala/skills/qoala-activate-gadget-policy.md
- name: Create and refresh a Qoala Enterprise session
  slug: qoala-authenticate-session
  url: https://artifacts.apis.io/qoala/skills/qoala-authenticate-session.md
- name: Cancel a Qoala policy
  slug: qoala-cancel-policy
  url: https://artifacts.apis.io/qoala/skills/qoala-cancel-policy.md
- name: File and track a Qoala claim
  slug: qoala-file-and-track-claim
  url: https://artifacts.apis.io/qoala/skills/qoala-file-and-track-claim.md
- name: Issue a Qoala insurance policy (asynchronous)
  slug: qoala-issue-policy
  url: https://artifacts.apis.io/qoala/skills/qoala-issue-policy.md
slug: qoala
tags:
- Insurance
- Insurtech
- Embedded Insurance
- Policies
- Claims
- Southeast Asia
- Indonesia
- Financial Services
- Partner API
website: https://qoala.com/
---

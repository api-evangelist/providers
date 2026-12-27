---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Cleat Agentic Access
  operation_count: 2
  slug: cleat-so-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://cleat.so
  baseurl_source: declared
  description: The numbers in a workspace, and the messages they received.
  name: Cleat Lines API
  slug: cleat-so-lines-api
artifact_total: 14
asyncapis:
- description: ''
  name: Cleat So Webhooks
  slug: cleat-so-webhooks
common:
- group: other
  href: https://artifacts.apis.io/cleat-so/capabilities/cleat-so-capability-edges.yml
  title: Cleat Business Capability Map
  type: CapabilityMap
  url: capabilities/cleat-so-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cleat-so/agentic-access/cleat-so-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cleat-so-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cleat-so/rate-limits/cleat-so-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cleat-so-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cleat-so/plans/cleat-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cleat-so-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cleat-so/rules/cleat-so-rules.yml
  title: ''
  type: Spectral
  url: rules/cleat-so-rules.yml
- group: design
  href: https://artifacts.apis.io/cleat-so/json-ld/cleat-so-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cleat-so-context.jsonld
- group: design
  href: https://artifacts.apis.io/cleat-so/vocabulary/cleat-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cleat-so-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cleat-so/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cleat-so/asyncapi/cleat-so-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cleat-so-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cleat-so/data-model/cleat-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cleat-so-data-model.yml
- group: build
  href: https://artifacts.apis.io/cleat-so/cli/cleat-so-cli.yml
  title: ''
  type: CLI
  url: cli/cleat-so-cli.yml
- group: design
  href: https://artifacts.apis.io/cleat-so/conventions/cleat-so-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cleat-so-conventions.yml
- group: start
  href: https://artifacts.apis.io/cleat-so/sandbox/cleat-so-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cleat-so-sandbox.yml
- group: design
  href: https://artifacts.apis.io/cleat-so/lifecycle/cleat-so-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cleat-so-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cleat-so/errors/cleat-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cleat-so-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cleat-so/conformance/cleat-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cleat-so-conformance.yml
- group: other
  href: https://artifacts.apis.io/cleat-so/overlays/cleat-so-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cleat-so-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cleat-so/llms/cleat-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cleat-so-llms.txt
- group: build
  href: https://artifacts.apis.io/cleat-so/mcp/cleat-so-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cleat-so-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cleat-so/mcp/cleat-so-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cleat-so-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cleat-so/well-known/cleat-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleat-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/cleat-so/hosts/cleat-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleat-so-hosts.yml
- group: build
  href: https://artifacts.apis.io/cleat-so/integrations/cleat-so-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cleat-so-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cleat-so/vendors/cleat-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleat-so-vendors.yml
- group: build
  href: https://artifacts.apis.io/cleat-so/packages/cleat-so-packages.yml
  title: ''
  type: SDKs
  url: packages/cleat-so-packages.yml
- group: build
  href: https://artifacts.apis.io/cleat-so/packages/cleat-so-packages.yml
  title: ''
  type: Packages
  url: packages/cleat-so-packages.yml
- group: auth
  href: https://artifacts.apis.io/cleat-so/authentication/cleat-so-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cleat-so-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cleat-so/security/cleat-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleat-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleat.so/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cleat.so/for/developers
- group: docs
  title: ''
  type: APIReference
  url: https://cleat.so/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://cleat.so/guides
- group: agent
  title: ''
  type: LLMsTxt
  url: https://cleat.so/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/davidcleat
- group: commercial
  title: ''
  type: Pricing
  url: https://cleat.so/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cleat.so/signup
- group: start
  title: ''
  type: Login
  url: https://cleat.so/login
- group: operate
  title: ''
  type: StatusPage
  url: https://cleat.so/status
- group: auth
  title: ''
  type: TrustCenter
  url: https://cleat.so/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cleat.so/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleat.so/privacy
- group: commercial
  href: https://artifacts.apis.io/cleat-so/terms/cleat-so-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleat-so-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleat-so/privacy/cleat-so-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleat-so-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleat-so/eligibility/cleat-so-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cleat-so-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://cleat.so/.well-known/agent-skills/index.json
created: '2026-11-04'
description: Cleat (cleat.so, operated by Hyppe Tech LLC) provides a real US mobile line, not VoIP, for receiving SMS verification codes, with ID-verified owners, a live shared team inbox, and forwarding to email and Telegram for $24.99 per month. For developers and QA teams it offers a REST API (Bearer API keys prefixed clt_) to list lines and poll received texts with parsed codes, plus signed webhooks that push each incoming text, described in a published OpenAPI 3.1 contract.
image: https://cleat.so/opengraph-image
json_schemas:
- name: Line
  property_count: 5
  slug: cleat-so-line
- name: Message
  property_count: 9
  slug: cleat-so-message
jsonld:
- class_count: 3
  name: Cleat So Context
  property_count: 13
  slug: cleat-so-context
layout: provider
mcp_servers:
- description: Remote MCP server at cleat.so requiring an API key; 4 tools listed.
  name: Cleat MCP Server
  slug: cleat
modified: '2026-11-04'
name: Cleat
nav: Providers
network: true
overview: 'Cleat publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Lines API. Tagged areas include Company, SMS, Phone Numbers, Verification Codes, and Two-Factor Authentication.


  The Cleat catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cleat''s developer surface includes CLI, sandbox, authentication, API reference, documentation, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Cleat Plans Pricing
  plan_count: 2
  slug: cleat-so-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: Cleat Rate Limits
  slug: cleat-so-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Cleat API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: cleat-so-rules
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 20.4
      score: 21.0
      weight: 0.15
    base: 62.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.49
  coverage:
    artifact_dirs: 35
    catalog_earned: 75.8
    catalog_earned_first_party: 16.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 22.0
    contract_quality: 75.6
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Cleat Authentication
  slug: cleat-so-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cleat Domain Security
  slug: cleat-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: cleat-catch-up-on-missed-messages
  slug: cleat-so-catch-up-on-missed-messages
  url: https://artifacts.apis.io/cleat-so/skills/cleat-so-catch-up-on-missed-messages.md
- name: cleat-receive-a-verification-code
  slug: cleat-so-receive-a-verification-code
  url: https://artifacts.apis.io/cleat-so/skills/cleat-so-receive-a-verification-code.md
slug: cleat-so
tags:
- Company
- SMS
- Phone Numbers
- Verification Codes
- Two-Factor Authentication
- Webhook
- Telephony
website: https://cleat.so/
---

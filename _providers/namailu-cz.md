---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 66.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: namailu.cz Agentic Access
  operation_count: 28
  slug: namailu-cz-agentic-access
  summary_line: 28 operations · 18 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.namailu.cz
  baseurl_source: declared
  description: The Acp API from namailu.cz — 4 operation(s) for acp.
  name: namailu.cz Acp API
  slug: namailu-cz-acp-api
- baseURL: https://api.namailu.cz
  baseurl_source: declared
  description: The Device API from namailu.cz — 1 operation(s) for device.
  name: namailu.cz Device API
  slug: namailu-cz-device-api
- baseURL: https://api.namailu.cz
  baseurl_source: declared
  description: The Health API from namailu.cz — 1 operation(s) for health.
  name: namailu.cz Health API
  slug: namailu-cz-health-api
- baseURL: https://api.namailu.cz
  baseurl_source: declared
  description: The Inboxes API from namailu.cz — 10 operation(s) for inboxes.
  name: namailu.cz Inboxes API
  slug: namailu-cz-inboxes-api
- baseURL: https://api.namailu.cz
  baseurl_source: declared
  description: The Key Rotation API from namailu.cz — 1 operation(s) for key rotation.
  name: namailu.cz Key Rotation API
  slug: namailu-cz-key-rotation-api
- baseURL: https://api.namailu.cz
  baseurl_source: declared
  description: The Messages API from namailu.cz — 6 operation(s) for messages.
  name: namailu.cz Messages API
  slug: namailu-cz-messages-api
- baseURL: https://api.namailu.cz
  baseurl_source: declared
  description: The Metrics API from namailu.cz — 1 operation(s) for metrics.
  name: namailu.cz Metrics API
  slug: namailu-cz-metrics-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/namailu-cz/capabilities/namailu-cz-capability-edges.yml
  title: namailu.cz Business Capability Map
  type: CapabilityMap
  url: capabilities/namailu-cz-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/namailu-cz/agentic-access/namailu-cz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/namailu-cz-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/namailu-cz/plans/namailu-cz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/namailu-cz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/namailu-cz/rules/namailu-cz-rules.yml
  title: ''
  type: Spectral
  url: rules/namailu-cz-rules.yml
- group: design
  href: https://artifacts.apis.io/namailu-cz/json-ld/namailu-cz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/namailu-cz-context.jsonld
- group: design
  href: https://artifacts.apis.io/namailu-cz/vocabulary/namailu-cz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/namailu-cz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/namailu-cz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/namailu-cz/data-model/namailu-cz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/namailu-cz-data-model.yml
- group: design
  href: https://artifacts.apis.io/namailu-cz/conventions/namailu-cz-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/namailu-cz-conventions.yml
- group: design
  href: https://artifacts.apis.io/namailu-cz/conventions/namailu-cz-conventions.yml
  title: ''
  type: Conventions
  url: conventions/namailu-cz-conventions.yml
- group: design
  href: https://artifacts.apis.io/namailu-cz/errors/namailu-cz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/namailu-cz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/namailu-cz/conformance/namailu-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/namailu-cz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/namailu-cz/llms/namailu-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namailu-cz-llms.txt
- group: other
  href: https://artifacts.apis.io/namailu-cz/a2a/namailu-cz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/namailu-cz-a2a.yml
- group: agent
  href: https://artifacts.apis.io/namailu-cz/mcp/namailu-cz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/namailu-cz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/namailu-cz/well-known/namailu-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/namailu-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/namailu-cz/hosts/namailu-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/namailu-cz-hosts.yml
- group: auth
  href: https://artifacts.apis.io/namailu-cz/authentication/namailu-cz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/namailu-cz-authentication.yml
- group: auth
  href: https://artifacts.apis.io/namailu-cz/security/namailu-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namailu-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://namailu.cz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.namailu.cz
- group: other
  title: ''
  type: Leadership
  url: https://www.namailu.cz/cs/plans/team
- group: start
  title: ''
  type: Login
  url: https://namailu.cz/cs/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.namailu.cz/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.namailu.cz/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.namailu.cz/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.namailu.cz/terms
created: '2026-11-19'
description: Namailu.cz provides free email hosting tailored for AI agents and people, offering custom domains, mailboxes, and a REST API for agents. Users can manage domains, mailboxes, and API keys via a portal, with support for IMAP/SMTP and a webmail interface. The service emphasizes privacy, data retention policies, and compliance, targeting both individual users and organizations seeking AI-integrated email solutions.
image: https://www.namailu.cz/static/og-namailu.png
json_schemas:
- name: EmptyTrashResponse
  property_count: 4
  slug: namailu-cz-empty-trash-response
- name: InboxCreate
  property_count: 2
  slug: namailu-cz-inbox-create
- name: InboxKeyCreate
  property_count: 3
  slug: namailu-cz-inbox-key-create
- name: KeyRotationActivateResponse
  property_count: 4
  slug: namailu-cz-key-rotation-activate-response
- name: PolicyUpdate
  property_count: 3
  slug: namailu-cz-policy-update
- name: WebhookSecretRotateResponse
  property_count: 4
  slug: namailu-cz-webhook-secret-rotate-response
jsonld:
- class_count: 13
  name: Namailu Cz Context
  property_count: 30
  slug: namailu-cz-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.namailu.cz.
  name: namailu.cz MCP Server
  slug: namailu-cz-mcp-yml
modified: '2026-11-19'
name: namailu.cz
nav: Providers
network: true
overview: 'namailu.cz publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Acp API, Device API, Health API, and 4 more. Tagged areas include Email Hosting, AI Agents, Webmail, and Organisations.


  The namailu.cz catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  namailu.cz''s developer surface includes authentication, pricing, signup flow, and 24 more developer resources.'
plans:
- name: namailu.cz Plans Pricing
  plan_count: 6
  slug: namailu-cz-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: namailu.cz API Rules
  rule_count: 43
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 6
  slug: namailu-cz-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.66
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 22.7
    discoverability: 78.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: namailu.cz Authentication
  slug: namailu-cz-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: namailu.cz Domain Security
  slug: namailu-cz-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: namailu-cz-send-message
  slug: namailu-cz-send-message
  url: https://artifacts.apis.io/namailu-cz/skills/namailu-cz-send-message.md
slug: namailu-cz
tags:
- Email Hosting
- AI Agents
- Webmail
- Organisations
website: https://namailu.cz/
---

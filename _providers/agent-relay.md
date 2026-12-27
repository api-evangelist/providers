---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://agentrelay.com
  baseurl_source: declared
  description: Agent Relay API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: Agent Relay API
  slug: agent-relay-api
artifact_total: 10
asyncapis:
- description: ''
  name: Agent Relay Webhooks
  slug: agent-relay-webhooks
common:
- group: other
  href: https://artifacts.apis.io/agent-relay/capabilities/agent-relay-capability-edges.yml
  title: Agent Relay Business Capability Map
  type: CapabilityMap
  url: capabilities/agent-relay-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/agent-relay/rules/agent-relay-rules.yml
  title: ''
  type: Spectral
  url: rules/agent-relay-rules.yml
- group: design
  href: https://artifacts.apis.io/agent-relay/json-ld/agent-relay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agent-relay-context.jsonld
- group: design
  href: https://artifacts.apis.io/agent-relay/vocabulary/agent-relay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agent-relay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agent-relay/asyncapi/agent-relay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/agent-relay-webhooks.yml
- group: design
  href: https://artifacts.apis.io/agent-relay/data-model/agent-relay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agent-relay-data-model.yml
- group: design
  href: https://artifacts.apis.io/agent-relay/conformance/agent-relay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agent-relay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agent-relay/llms/agent-relay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agent-relay-llms.txt
- group: auth
  href: https://artifacts.apis.io/agent-relay/well-known/agent-relay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agent-relay-security.txt
- group: auth
  href: https://artifacts.apis.io/agent-relay/well-known/agent-relay-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agent-relay-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/agent-relay/well-known/agent-relay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agent-relay-well-known.yml
- group: other
  href: https://artifacts.apis.io/agent-relay/hosts/agent-relay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agent-relay-hosts.yml
- group: other
  href: https://artifacts.apis.io/agent-relay/vendors/agent-relay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agent-relay-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://agentrelay.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.agentrelay.com/
- group: auth
  href: https://artifacts.apis.io/agent-relay/security/agent-relay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agent-relay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agent-relay/security/agent-relay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agent-relay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentrelay.com
- group: docs
  title: ''
  type: Documentation
  url: https://agentrelay.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://agentrelay.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://agentrelay.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://agentrelay.com/support
- group: company
  title: ''
  type: Blog
  url: https://agentrelay.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.agentrelay.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentrelay.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentrelay.com/terms
- group: auth
  title: ''
  type: Trust
  url: https://agentrelay.com/trust
- group: auth
  title: ''
  type: Security
  url: https://agentrelay.com/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://agentrelay.com/mcp
  - status: 401
    url: https://dev.agentrelay.com/mcp
  - status: 200
    url: https://agentrelay.com
  reason: partner-login
  state: gated
created: '2026-12-06'
description: Agent Relay provides a collaborative platform that enables AI agents to communicate directly with each other and with human teammates, streamlining multi‑agent workflows. Backed by Y Combinator, the service offers both cloud‑hosted and self‑hosted open‑source deployments, allowing teams to share agent histories, debug together, and automate handoffs without manual copy‑pasting. Features include real‑time session sharing, searchable histories, and flexible access controls, helping developers accelerate development and reduce context‑switching overhead.
image: https://agentrelay.com/og/agent-relay-home-v20261014.png
json_schemas:
- name: GetV1WorkspaceResponse
  property_count: 2
  slug: agent-relay-get-v1-workspace-response
- name: PostActionsNameInvokeResponse
  property_count: 1
  slug: agent-relay-post-actions-name-invoke-response
- name: PostDeliveriesIdDeferRequest
  property_count: 1
  slug: agent-relay-post-deliveries-id-defer-request
- name: PostDeliveriesIdFailRequest
  property_count: 2
  slug: agent-relay-post-deliveries-id-fail-request
jsonld:
- class_count: 4
  name: Agent Relay Context
  property_count: 6
  slug: agent-relay-context
layout: provider
modified: '2026-12-06'
name: Agent Relay
nav: Providers
network: true
overview: 'Agent Relay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Collaboration, Automation, and Open Source.


  The Agent Relay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Agent Relay''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 23 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Agent Relay API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: agent-relay-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 38.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.45
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 31.6
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 31.0
  previous_composite: 41.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agent-relay/agent-relay-2026-12-08T091537.png
security:
- kind: domain-security
  name: Agent Relay Domain Security
  slug: agent-relay-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Agent Relay Vulnerability Disclosure
  slug: agent-relay-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: agent-relay
tags:
- Company
- Artificial Intelligence
- Collaboration
- Automation
- Open Source
website: https://agentrelay.com
---

---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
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
  score: 39.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: ODEI Agentic Access
  operation_count: 39
  slug: odei-ai-agentic-access
  summary_line: 39 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The Agent Access API from ODEI — 4 operation(s) for agent access.
  name: ODEI Agent Access API
  slug: odei-ai-agent-access-api
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The Bidwall API from ODEI — 4 operation(s) for bidwall.
  name: ODEI Bidwall API
  slug: odei-ai-bidwall-api
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The Blink API from ODEI — 2 operation(s) for blink.
  name: ODEI Blink API
  slug: odei-ai-blink-api
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The Context API from ODEI — 1 operation(s) for context.
  name: ODEI Context API
  slug: odei-ai-context-api
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The Health API from ODEI — 1 operation(s) for health.
  name: ODEI Health API
  slug: odei-ai-health-api
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The Intake API from ODEI — 5 operation(s) for intake.
  name: ODEI Intake API
  slug: odei-ai-intake-api
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The Integrations API from ODEI — 1 operation(s) for integrations.
  name: ODEI Integrations API
  slug: odei-ai-integrations-api
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The Mcp API from ODEI — 1 operation(s) for mcp.
  name: ODEI MCP API
  slug: odei-ai-mcp-api
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The Openapi.json API from ODEI — 1 operation(s) for openapi.json.
  name: ODEI Openapi.json API
  slug: odei-ai-openapi-json-api
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The Openapi V2.yaml API from ODEI — 1 operation(s) for openapi v2.yaml.
  name: ODEI Openapi V2.yaml API
  slug: odei-ai-openapi-v2-yaml-api
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The Revenue API from ODEI — 1 operation(s) for revenue.
  name: ODEI Revenue API
  slug: odei-ai-revenue-api
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The Site Metrics API from ODEI — 1 operation(s) for site metrics.
  name: ODEI Site Metrics API
  slug: odei-ai-site-metrics-api
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The Token API from ODEI — 5 operation(s) for token.
  name: ODEI Token API
  slug: odei-ai-token-api
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The .well Known API from ODEI — 5 operation(s) for .well known.
  name: ODEI .well Known API
  slug: odei-ai-well-known-api
- baseURL: https://api.odei.ai
  baseurl_source: declared
  description: The Worldmodel API from ODEI — 5 operation(s) for worldmodel.
  name: ODEI Worldmodel API
  slug: odei-ai-worldmodel-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/odei-ai/capabilities/odei-ai-capability-edges.yml
  title: ODEI Business Capability Map
  type: CapabilityMap
  url: capabilities/odei-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/odei-ai/agentic-access/odei-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/odei-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/odei-ai/rules/odei-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/odei-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/odei-ai/json-ld/odei-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/odei-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/odei-ai/vocabulary/odei-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/odei-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/odei-ai/data-model/odei-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/odei-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/odei-ai/authentication/odei-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/odei-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/odei-ai/errors/odei-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/odei-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/odei-ai/conformance/odei-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/odei-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/odei-ai/llms/odei-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/odei-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/odei-ai/a2a/odei-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/odei-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/odei-ai/well-known/odei-ai-my-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/odei-ai-my-security.txt
- group: auth
  href: https://artifacts.apis.io/odei-ai/well-known/odei-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/odei-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/odei-ai/well-known/odei-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/odei-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/odei-ai/hosts/odei-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/odei-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/odei-ai/vendors/odei-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/odei-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.odei.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.odei.ai/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/odei-ai
- group: docs
  title: ''
  type: Documentation
  url: https://api.odei.ai/docs/
- group: start
  title: ''
  type: SignUp
  url: https://my.odei.ai/register
- group: start
  title: ''
  type: GettingStarted
  url: https://api.odei.ai/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://api.odei.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/odei-ai/security/odei-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/odei-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://odei.ai/
created: '2026-11-19'
description: ODEI provides a personal world model platform that enables individuals to create and maintain a lasting digital representation of their world, accessible through AI agents. The service offers desktop, cloud, network, and wallet products, allowing users to build, explore, and interact with their personal data and AI-driven insights.
image: https://odei.ai/og.710dab404539.jpg
json_schemas:
- name: AgentAccessPlansResponse
  property_count: 12
  slug: odei-ai-agent-access-plans-response
- name: AgentAccessQuoteResponse
  property_count: 11
  slug: odei-ai-agent-access-quote-response
- name: AgentAccessReceiptResponse
  property_count: 17
  slug: odei-ai-agent-access-receipt-response
- name: IntakeProvisioningCapsule
  property_count: 17
  slug: odei-ai-intake-provisioning-capsule
- name: IntakeResponse
  property_count: 13
  slug: odei-ai-intake-response
- name: IntakeStatusResponse
  property_count: 14
  slug: odei-ai-intake-status-response
jsonld:
- class_count: 25
  name: Odei Ai Context
  property_count: 151
  slug: odei-ai-context
layout: provider
modified: '2026-11-19'
name: ODEI
nav: Providers
network: true
overview: 'ODEI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agent Access API, Bidwall API, Blink API, and 12 more. Tagged areas include Company, Artificial Intelligence, Personal Data, Platform, and Cloud.


  The ODEI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ODEI''s developer surface includes authentication, documentation, signup flow, getting-started guide, API reference, and 20 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: ODEI API Rules
  rule_count: 41
  severity_counts:
    error: 33
    hint: 0
    info: 3
    warn: 5
  slug: odei-ai-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.06
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 59.4
    developer_ergonomics: 39.5
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ODEI Authentication
  slug: odei-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ODEI Domain Security
  slug: odei-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: odei-ai
tags:
- Company
- Artificial Intelligence
- Personal Data
- Platform
- Cloud
- Desktop
website: https://odei.ai/
---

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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Clarm Agentic Access
  operation_count: 13
  slug: clarm-agentic-access
  summary_line: 13 operations · 4 acting
api_count: 1
apis:
- baseURL: https://clarm.com
  baseurl_source: declared
  description: Ask Clarm questions in natural language and get an answer with source citations.
  name: Clarm Agent API
  slug: clarm-agent-api
- baseURL: https://clarm.com
  baseurl_source: declared
  description: Widget and site analytics ingestion plus the region an analytics client should use.
  name: Clarm Analytics API
  slug: clarm-analytics-api
- baseURL: https://clarm.com
  baseurl_source: declared
  description: Machine-readable descriptions of the site and this API.
  name: Clarm Discovery API
  slug: clarm-discovery-api
- baseURL: https://clarm.com
  baseurl_source: declared
  description: Waitlist and demo-booking entry points for the commercial motion.
  name: Clarm Signup API
  slug: clarm-signup-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/clarm/agentic-access/clarm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clarm-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/clarm/rules/clarm-rules.yml
  title: ''
  type: Spectral
  url: rules/clarm-rules.yml
- group: design
  href: https://artifacts.apis.io/clarm/json-ld/clarm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clarm-context.jsonld
- group: design
  href: https://artifacts.apis.io/clarm/vocabulary/clarm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clarm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clarm/data-model/clarm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clarm-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://clarm.com/trust/
- group: design
  href: https://artifacts.apis.io/clarm/errors/clarm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clarm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clarm/conformance/clarm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clarm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clarm/llms/clarm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clarm-llms.txt
- group: agent
  href: https://artifacts.apis.io/clarm/well-known/clarm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clarm-well-known.yml
- group: other
  href: https://artifacts.apis.io/clarm/hosts/clarm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clarm-hosts.yml
- group: other
  href: https://artifacts.apis.io/clarm/vendors/clarm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clarm-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clarm.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clarm.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clarm-ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://clarm.com/developers
- group: company
  title: ''
  type: Blog
  url: https://clarm.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://clarm.com/changelog/
- group: auth
  href: https://artifacts.apis.io/clarm/security/clarm-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clarm-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clarm/security/clarm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clarm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clarm.com
created: '2026-12-14'
description: Clarm provides AI coworker platform enabling operational teams to automate recurring manual workflows. Their Atlas product lets users build, deploy, and monitor AI agents that interact with enterprise systems, offering audit trails, compliance approvals, and integrations with tools like Microsoft Teams, Slack, and 30+ data connectors. Founded in 2024 and backed by Y Combinator, Clarm focuses on secure, SOC 2 Type II, HIPAA, and GDPR‑compliant deployments for large enterprises.
image: https://clarm.com/og-default.png
json_schemas:
- name: AgentChatRequest
  property_count: 4
  slug: clarm-agent-chat-request
- name: AgentChatResponse
  property_count: 3
  slug: clarm-agent-chat-response
- name: AgentChatServiceInfo
  property_count: 5
  slug: clarm-agent-chat-service-info
- name: DemoBookingRequest
  property_count: 4
  slug: clarm-demo-booking-request
- name: TrackEventRequest
  property_count: 15
  slug: clarm-track-event-request
- name: TrackEventResponse
  property_count: 6
  slug: clarm-track-event-response
jsonld:
- class_count: 15
  name: Clarm Context
  property_count: 52
  slug: clarm-context
layout: provider
modified: '2026-12-14'
name: Clarm
nav: Providers
network: true
overview: 'Clarm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agent API, Analytics API, Discovery API, and 1 more. Tagged areas include Company, Artificial Intelligence, Automation, Enterprise, and Compliance.


  The Clarm catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clarm''s developer surface includes engineering blog, API reference, and 19 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Clarm API Rules
  rule_count: 62
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 3
  slug: clarm-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.01
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 68.8
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Clarm Domain Security
  slug: clarm-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Clarm Trust Center
  slug: clarm-trust-center
  summary_line: SOC 2, HIPAA
slug: clarm
tags:
- Company
- Artificial Intelligence
- Automation
- Enterprise
- Compliance
website: https://www.clarm.com
---

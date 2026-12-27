---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Telvana Agentic Access
  operation_count: 29
  slug: telvana-com-agentic-access
  summary_line: 29 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.telvana.com
  baseurl_source: declared
  description: Endpoints for managing agent configuration, settings, and outbound prompts
  name: Telvana Agents API
  slug: telvana-com-agents-api
- baseURL: https://api.telvana.com
  baseurl_source: declared
  description: Endpoints for managing and retrieving conversation data
  name: Telvana Conversations API
  slug: telvana-com-conversations-api
- baseURL: https://api.telvana.com
  baseurl_source: declared
  description: Endpoints for managing knowledge bases, documents, and agent-knowledge base associations. Supports document upload with automatic parsing, chunking, and vector embedding for semantic search.
  name: Telvana Knowledge Bases API
  slug: telvana-com-knowledge-bases-api
- baseURL: https://api.telvana.com
  baseurl_source: declared
  description: Endpoints for initiating outbound calls
  name: Telvana Outbound API
  slug: telvana-com-outbound-api
- baseURL: https://api.telvana.com
  baseurl_source: declared
  description: Endpoints for texting from an agent's number and following a text's delivery
  name: Telvana SMS API
  slug: telvana-com-sms-api
- baseURL: https://api.telvana.com
  baseurl_source: declared
  description: Endpoints for retrieving system-defined conversation tags
  name: Telvana Tags API
  slug: telvana-com-tags-api
- baseURL: https://api.telvana.com
  baseurl_source: declared
  description: Webhook payloads sent by Telvana to customer endpoints (not API endpoints to call)
  name: Telvana Webhooks API
  slug: telvana-com-webhooks-api
artifact_total: 17
asyncapis:
- description: ''
  name: Telvana Com Webhooks
  slug: telvana-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/telvana-com/capabilities/telvana-com-capability-edges.yml
  title: Telvana Business Capability Map
  type: CapabilityMap
  url: capabilities/telvana-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/telvana-com/agentic-access/telvana-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/telvana-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/telvana-com/plans/telvana-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/telvana-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/telvana-com/rules/telvana-com-rules.yml
  title: ''
  type: Spectral
  url: rules/telvana-com-rules.yml
- group: design
  href: https://artifacts.apis.io/telvana-com/json-ld/telvana-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/telvana-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/telvana-com/vocabulary/telvana-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/telvana-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/telvana-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/telvana-com/asyncapi/telvana-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/telvana-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/telvana-com/data-model/telvana-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/telvana-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/telvana-com/conventions/telvana-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/telvana-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/telvana-com/conventions/telvana-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/telvana-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/telvana-com/authentication/telvana-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telvana-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/telvana-com/errors/telvana-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/telvana-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/telvana-com/conformance/telvana-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telvana-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/telvana-com/llms/telvana-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telvana-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/telvana-com/well-known/telvana-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telvana-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/telvana-com/hosts/telvana-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/telvana-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/telvana-com/vendors/telvana-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/telvana-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.telvana.com/
- group: auth
  href: https://artifacts.apis.io/telvana-com/security/telvana-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telvana-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://telvana.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.telvana.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://telvana.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://telvana.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://telvana.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://telvana.com/contact
- group: company
  title: ''
  type: Blog
  url: https://telvana.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://telvana.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://telvana.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://telvana.com/privacy
created: '2026-11-26'
description: Telvana provides an AI agent platform for contact centers, enabling voice, SMS, and web‑chat interactions. Their solution automates inbound call handling, outbound campaigns, and integrates with phone systems, CRMs, and scheduling tools. Telvana’s agents answer common queries, reduce hold times, and improve customer experience while offering analytics, transcription, and customizable workflows for industries like healthcare, transportation, and finance.
image: https://telvana.com/og.png
jsonld:
- class_count: 16
  name: Telvana Com Context
  property_count: 81
  slug: telvana-com-context
layout: provider
modified: '2026-11-26'
name: Telvana
nav: Providers
network: true
overview: 'Telvana publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agents API, Conversations API, Knowledge Bases API, and 4 more. Tagged areas include Artificial Intelligence, Contact Center, Voice, SMS, and Web Chat.


  The Telvana catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Telvana''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: Telvana Plans Pricing
  plan_count: 2
  slug: telvana-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Telvana API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 9
  slug: telvana-com-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.03
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.8
    catalog_earned_first_party: 8.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Telvana Authentication
  slug: telvana-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Telvana Domain Security
  slug: telvana-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: telvana-com-create-outbound-prompt
  slug: telvana-com-create-outbound-prompt
  url: https://artifacts.apis.io/telvana-com/skills/telvana-com-create-outbound-prompt.md
- name: telvana-com-send-sms-and-check-status
  slug: telvana-com-send-sms-and-check-status
  url: https://artifacts.apis.io/telvana-com/skills/telvana-com-send-sms-and-check-status.md
- name: telvana-com-update-agent-knowledge-bases
  slug: telvana-com-update-agent-knowledge-bases
  url: https://artifacts.apis.io/telvana-com/skills/telvana-com-update-agent-knowledge-bases.md
slug: telvana-com
tags:
- Artificial Intelligence
- Contact Center
- Voice
- SMS
- Web Chat
website: https://telvana.com/
---

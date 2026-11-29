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
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: 'Deyaho API as documented publicly: 34 operations. Contract generated from the documentation by API Evangelist (2026-11-05); not the provider''s own document.'
  name: Deyaho API
  slug: deyaho-com-api
artifact_total: 15
asyncapis:
- description: ''
  name: Deyaho Com Webhooks
  slug: deyaho-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/deyaho-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/deyaho-com/well-known/deyaho-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deyaho-com-well-known.yml
- group: design
  href: https://artifacts.apis.io/deyaho-com/rules/deyaho-com-rules.yml
  title: ''
  type: Spectral
  url: rules/deyaho-com-rules.yml
- group: design
  href: https://artifacts.apis.io/deyaho-com/json-ld/deyaho-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/deyaho-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/deyaho-com/vocabulary/deyaho-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/deyaho-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/deyaho-com/asyncapi/deyaho-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/deyaho-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/deyaho-com/data-model/deyaho-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deyaho-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/deyaho-com/conformance/deyaho-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deyaho-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/deyaho-com/llms/deyaho-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deyaho-com-llms.txt
- group: other
  href: https://artifacts.apis.io/deyaho-com/hosts/deyaho-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deyaho-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://app.deyaho.com/login
- group: auth
  href: https://artifacts.apis.io/deyaho-com/security/deyaho-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deyaho-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deyaho.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.deyaho.com/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://deyaho.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://deyaho.com/en/blog
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.deyaho.com/
created: '2026-11-05'
description: Deyaho offers AI‑powered voice and text agents that operate 24/7 in over 30 languages, enabling businesses to automate customer service, sales, and management tasks. Their platform integrates with existing systems, providing multilingual support, analytics, and customizable workflows for enterprises across diverse sectors, helping improve efficiency and customer experience.
image: https://deyaho.com/og-home.jpg
json_schemas:
- name: GetApiV1AgentsCkq1Response
  property_count: 9
  slug: deyaho-com-get-api-v1-agents-ckq1-response
- name: GetApiV1ExportResponse
  property_count: 7
  slug: deyaho-com-get-api-v1-export-response
- name: GetExportResponse
  property_count: 7
  slug: deyaho-com-get-export-response
- name: PatchAgentsIdRequest
  property_count: 9
  slug: deyaho-com-patch-agents-id-request
- name: PostAgentsRequest
  property_count: 5
  slug: deyaho-com-post-agents-request
- name: PutIntegrationsWebhookRequest
  property_count: 3
  slug: deyaho-com-put-integrations-webhook-request
jsonld:
- class_count: 33
  name: Deyaho Com Context
  property_count: 44
  slug: deyaho-com-context
layout: provider
mcp_servers:
- description: Public MCP server for real phone calls (provider statement)
  name: Deyaho MCP Server
  slug: https-mcp-deyaho-com
modified: '2026-11-05'
name: Deyaho
nav: Providers
network: true
overview: 'Deyaho is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Voice, Text, Multilingual, and Automation.


  The Deyaho catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Deyaho''s developer surface includes documentation, pricing, engineering blog, and 14 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Deyaho API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 3
  slug: deyaho-com-rules
score:
  band: thin
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 27.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.35
  coverage:
    artifact_dirs: 20
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 35.6
    contract_quality: 35.7
    developer_ergonomics: 13.7
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deyaho Domain Security
  slug: deyaho-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: deyaho-com-create-agent-with-kb-and-channel
  slug: deyaho-com-create-agent-with-kb-and-channel
- name: deyaho-com-create-and-fetch-agent
  slug: deyaho-com-create-and-fetch-agent
- name: deyaho-com-integrations-setup
  slug: deyaho-com-integrations-setup
slug: deyaho-com
tags:
- Artificial Intelligence
- Voice
- Text
- Multilingual
- Automation
- Company
website: https://deyaho.com/
---

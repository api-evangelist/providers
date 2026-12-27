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
    error_semantics: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Relay Agentic Access
  operation_count: 28
  slug: yesrelay-com-agentic-access
  summary_line: 28 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.yesrelay.com
  baseurl_source: declared
  description: The Flow Schema API from Relay, for flow schema.
  name: Relay Flow Schema API
  slug: yesrelay-com-flow-schema-api
- baseURL: https://api.yesrelay.com
  baseurl_source: declared
  description: The Flows API from Relay, for flows.
  name: Relay Flows API
  slug: yesrelay-com-flows-api
- baseURL: https://api.yesrelay.com
  baseurl_source: declared
  description: The Mcp API from Relay, for mcp.
  name: Relay MCP API
  slug: yesrelay-com-mcp-api
- baseURL: https://api.yesrelay.com
  baseurl_source: declared
  description: The Me API from Relay, for me.
  name: Relay Me API
  slug: yesrelay-com-me-api
- baseURL: https://api.yesrelay.com
  baseurl_source: declared
  description: The Members API from Relay, for members.
  name: Relay Members API
  slug: yesrelay-com-members-api
- baseURL: https://api.yesrelay.com
  baseurl_source: declared
  description: The Voices API from Relay, for voices.
  name: Relay Voices API
  slug: yesrelay-com-voices-api
- baseURL: https://api.yesrelay.com
  baseurl_source: declared
  description: The Workspaces API from Relay, for workspaces.
  name: Relay Workspaces API
  slug: yesrelay-com-workspaces-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/yesrelay-com/capabilities/yesrelay-com-capability-edges.yml
  title: Relay Business Capability Map
  type: CapabilityMap
  url: capabilities/yesrelay-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yesrelay-com/agentic-access/yesrelay-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yesrelay-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/yesrelay-com/rules/yesrelay-com-rules.yml
  title: ''
  type: Spectral
  url: rules/yesrelay-com-rules.yml
- group: design
  href: https://artifacts.apis.io/yesrelay-com/json-ld/yesrelay-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/yesrelay-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/yesrelay-com/vocabulary/yesrelay-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yesrelay-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/yesrelay-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/yesrelay-com/data-model/yesrelay-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yesrelay-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/yesrelay-com/errors/yesrelay-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yesrelay-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yesrelay-com/conformance/yesrelay-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yesrelay-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yesrelay-com/llms/yesrelay-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yesrelay-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/yesrelay-com/well-known/yesrelay-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yesrelay-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/yesrelay-com/hosts/yesrelay-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yesrelay-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/yesrelay-com/vendors/yesrelay-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yesrelay-com-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://yesrelay.com/fr/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yesrelay.com/fr/confidentialite
- group: company
  title: ''
  type: Blog
  url: https://yesrelay.com/fr/blog
- group: auth
  href: https://artifacts.apis.io/yesrelay-com/authentication/yesrelay-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yesrelay-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/yesrelay-com/security/yesrelay-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yesrelay-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yesrelay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://yesrelay.com/fr/
- group: commercial
  title: ''
  type: Pricing
  url: https://yesrelay.com/fr/tarifs
created: '2026-11-29'
description: Relay provides a business phone number service that lets companies make and receive calls and SMS directly from a web browser or app. It offers team-based pricing, shared inboxes, and integrates with existing workflows, aiming to replace traditional telecom providers while keeping numbers under the company’s brand. The platform emphasizes privacy, no resale of minutes, and easy management for teams of up to ten users.
json_schemas:
- name: AgendaItemPatchReq
  property_count: 7
  slug: yesrelay-com-agenda-item-patch-req
- name: AgendaItemReq
  property_count: 8
  slug: yesrelay-com-agenda-item-req
- name: ContactReq
  property_count: 11
  slug: yesrelay-com-contact-req
- name: FlowCheckReq
  property_count: 2
  slug: yesrelay-com-flow-check-req
- name: FlowCreateReq
  property_count: 3
  slug: yesrelay-com-flow-create-req
- name: FlowDraftReq
  property_count: 4
  slug: yesrelay-com-flow-draft-req
jsonld:
- class_count: 8
  name: Yesrelay Com Context
  property_count: 28
  slug: yesrelay-com-context
layout: provider
modified: '2026-11-29'
name: Relay
nav: Providers
network: true
overview: 'Relay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Flow Schema API, Flows API, MCP API, and 4 more. Tagged areas include Business Phone, Communications, SMS, Voice, and Team Collaboration.


  The Relay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Relay''s developer surface includes engineering blog, authentication, documentation, pricing, and 17 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Relay API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: yesrelay-com-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.12
      facet: regulatory
      mean: 20.4
      score: 12.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.59
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 67.2
    developer_ergonomics: 25.0
    discoverability: 69.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 12.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Relay Authentication
  slug: yesrelay-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Relay Domain Security
  slug: yesrelay-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: yesrelay-com-send-sms
  slug: yesrelay-com-send-sms
  url: https://artifacts.apis.io/yesrelay-com/skills/yesrelay-com-send-sms.md
slug: yesrelay-com
tags:
- Business Phone
- Communications
- SMS
- Voice
- Team Collaboration
website: https://yesrelay.com/
---

---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'MailTempo API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: MailTempo API
  slug: mailtempo-com-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/mailtempo-com/capabilities/mailtempo-com-capability-edges.yml
  title: MailTempo Business Capability Map
  type: CapabilityMap
  url: capabilities/mailtempo-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/mailtempo-com/rules/mailtempo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mailtempo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mailtempo-com/json-ld/mailtempo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mailtempo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mailtempo-com/vocabulary/mailtempo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mailtempo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mailtempo-com/data-model/mailtempo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailtempo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailtempo-com/conformance/mailtempo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailtempo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailtempo-com/mcp/mailtempo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mailtempo-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/mailtempo-com/hosts/mailtempo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mailtempo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mailtempo-com/vendors/mailtempo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mailtempo-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.mailtempo.com/developers
- group: auth
  href: https://artifacts.apis.io/mailtempo-com/security/mailtempo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailtempo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailtempo.com/
coverage:
  checked: '2026-11-17'
  detail: The developer portal at https://www.mailtempo.com/developers provides API documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.mailtempo.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: MailTempo is a free disposable email service that lets users generate temporary email addresses instantly, receive mail within seconds, and discard the inbox after use. It requires no signup, no password, and no tracking, offering features like automatic HTML sanitization, remote image blocking, and a 60‑day message history. Ideal for sign‑ups, verification codes, and protecting personal email from spam.
json_schemas:
- name: PostApiMcpRequest
  property_count: 3
  slug: mailtempo-com-post-api-mcp-request
jsonld:
- class_count: 1
  name: Mailtempo Com Context
  property_count: 3
  slug: mailtempo-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.mailtempo.com.
  name: MailTempo MCP Server
  slug: mailtempo-com-mcp-yml
modified: '2026-11-17'
name: MailTempo
nav: Providers
network: true
overview: 'MailTempo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Disposable, Free, and Privacy.


  The MailTempo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: MailTempo API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: mailtempo-com-rules
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 13.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.2
    catalog_earned_first_party: 0.0
    catalog_gap: 73.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 9.3
    discoverability: 48.3
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mailtempo-com/mailtempo-com-2026-12-08T225816.png
security:
- kind: domain-security
  name: MailTempo Domain Security
  slug: mailtempo-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mailtempo-com
tags:
- Email
- Disposable
- Free
- Privacy
website: https://mailtempo.com/
---

---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 16.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'GYIBB API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: GYIBB API
  slug: gyibb-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/gyibb-com/plans/gyibb-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gyibb-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gyibb-com/rules/gyibb-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gyibb-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gyibb-com/json-ld/gyibb-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gyibb-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gyibb-com/vocabulary/gyibb-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gyibb-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gyibb-com/data-model/gyibb-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gyibb-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/gyibb-com/security/gyibb-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gyibb-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/gyibb-com/conformance/gyibb-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gyibb-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gyibb-com/llms/gyibb-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gyibb-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gyibb-com/mcp/gyibb-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gyibb-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/gyibb-com/hosts/gyibb-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gyibb-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gyibb-com/vendors/gyibb-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gyibb-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gyibb.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gyibb.com/legal/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://gyibb.com/insights/headphones/reference
- group: auth
  href: https://artifacts.apis.io/gyibb-com/security/gyibb-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gyibb-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gyibb-com/security/gyibb-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gyibb-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gyibb.com/
coverage:
  checked: '2026-11-10'
  detail: Provider documentation pages are HTML without any machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://gyibb.com/insights/headphones/reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GYIBB provides honest product reviews synthesized from real user voices. The platform aggregates user feedback to deliver unbiased assessments of products, aiming to help consumers make informed decisions without marketing bias. It emphasizes transparency, community-driven content, and a straightforward user experience.
image: https://gyibb.com/og-image.png
json_schemas:
- name: PostMcpRequest
  property_count: 4
  slug: gyibb-com-post-mcp-request
jsonld:
- class_count: 1
  name: Gyibb Com Context
  property_count: 4
  slug: gyibb-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at gyibb.com.
  name: GYIBB MCP Server
  slug: gyibb-com-mcp-yml
modified: '2026-11-10'
name: GYIBB
nav: Providers
network: true
overview: 'GYIBB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Reviews, Consumer, Transparency, and Community.


  The GYIBB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GYIBB''s developer surface includes API reference and 16 more developer resources.'
plans:
- name: GYIBB Plans Pricing
  plan_count: 3
  slug: gyibb-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: GYIBB API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: gyibb-com-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 25.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.75
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 19.6
    developer_ergonomics: 7.0
    discoverability: 66.7
    operational_transparency: 9.5
  previous_composite: 26.7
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
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gyibb-com/gyibb-com-2026-12-08T213638.png
security:
- kind: domain-security
  name: GYIBB Domain Security
  slug: gyibb-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: GYIBB Vulnerability Disclosure
  slug: gyibb-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: gyibb-com
tags:
- Company
- Reviews
- Consumer
- Transparency
- Community
website: https://gyibb.com/
---

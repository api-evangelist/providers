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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Sauna Guide Agentic Access
  operation_count: 1
  slug: sauna-guide-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://sauna.guide
  baseurl_source: declared
  description: Model Context Protocol over Streamable HTTP.
  name: Sauna Guide MCP API
  slug: sauna-guide-mcp-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/sauna-guide/capabilities/sauna-guide-capability-edges.yml
  title: Sauna Guide Business Capability Map
  type: CapabilityMap
  url: capabilities/sauna-guide-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sauna-guide/agentic-access/sauna-guide-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sauna-guide-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sauna-guide/rules/sauna-guide-rules.yml
  title: ''
  type: Spectral
  url: rules/sauna-guide-rules.yml
- group: design
  href: https://artifacts.apis.io/sauna-guide/json-ld/sauna-guide-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sauna-guide-context.jsonld
- group: design
  href: https://artifacts.apis.io/sauna-guide/vocabulary/sauna-guide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sauna-guide-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sauna-guide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sauna-guide/data-model/sauna-guide-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sauna-guide-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://sauna.guide/contact
- group: design
  href: https://artifacts.apis.io/sauna-guide/errors/sauna-guide-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sauna-guide-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sauna-guide/conformance/sauna-guide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sauna-guide-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sauna-guide/llms/sauna-guide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sauna-guide-llms.txt
- group: agent
  href: https://artifacts.apis.io/sauna-guide/mcp/sauna-guide-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sauna-guide-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sauna-guide/well-known/sauna-guide-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sauna-guide-security.txt
- group: agent
  href: https://artifacts.apis.io/sauna-guide/well-known/sauna-guide-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sauna-guide-well-known.yml
- group: other
  href: https://artifacts.apis.io/sauna-guide/hosts/sauna-guide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sauna-guide-hosts.yml
- group: other
  href: https://artifacts.apis.io/sauna-guide/vendors/sauna-guide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sauna-guide-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://sauna.guide/news/harvia-new-products-q4-2026
- group: docs
  title: ''
  type: Documentation
  url: https://sauna.guide/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://sauna.guide/accessories/penguin-chillers-setup
- group: auth
  href: https://artifacts.apis.io/sauna-guide/security/sauna-guide-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sauna-guide-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sauna-guide/security/sauna-guide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sauna-guide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sauna.guide/
- group: company
  title: ''
  type: About
  url: https://sauna.guide/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sauna.guide/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sauna.guide/terms
- group: operate
  title: ''
  type: Contact
  url: https://sauna.guide/contact
created: '2026-11-23'
description: Sauna Guide is an editorial site that helps consumers make informed decisions about home sauna purchases. It provides independent reviews, cost guides, brand comparisons, and practical advice without selling any sauna products. The site emphasizes transparency, discloses paid relationships, and aims to empower buyers with accurate, unbiased information.
image: https://sauna.guide/og-image.jpg
json_schemas:
- name: McpRequest
  property_count: 0
  slug: sauna-guide-mcp-request
- name: McpResponse
  property_count: 0
  slug: sauna-guide-mcp-response
jsonld:
- class_count: 10
  name: Sauna Guide Context
  property_count: 31
  slug: sauna-guide-context
layout: provider
mcp_servers:
- description: Remote MCP server at sauna.guide.
  name: Sauna Guide MCP Server
  slug: sauna-guide-mcp-yml
modified: '2026-11-23'
name: Sauna Guide
nav: Providers
network: true
overview: 'Sauna Guide publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: MCP API. Tagged areas include Company, Sauna, Homes, Buying Guide, and Reviews.


  The Sauna Guide catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sauna Guide''s developer surface includes documentation, getting-started guide, and 24 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Sauna Guide API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: sauna-guide-rules
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.32
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 72.8
    developer_ergonomics: 22.7
    discoverability: 86.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Sauna Guide Domain Security
  slug: sauna-guide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sauna Guide Vulnerability Disclosure
  slug: sauna-guide-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: handle-mcp
  slug: sauna-guide-handle-mcp
  url: https://artifacts.apis.io/sauna-guide/skills/sauna-guide-handle-mcp.md
slug: sauna-guide
tags:
- Company
- Sauna
- Homes
- Buying Guide
- Reviews
website: https://sauna.guide/
---

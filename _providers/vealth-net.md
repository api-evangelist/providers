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
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 89
  human_in_the_loop: 6
  name: Vealth Agentic Access
  operation_count: 140
  slug: vealth-net-agentic-access
  summary_line: 140 operations · 89 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://vealth.net
  baseurl_source: declared
  description: The health API from Vealth, for health.
  name: Vealth Health API
  slug: vealth-net-health-api
- baseURL: https://vealth.net
  baseurl_source: declared
  description: The labor API from Vealth, for labor.
  name: Vealth Labor API
  slug: vealth-net-labor-api
- baseURL: https://vealth.net
  baseurl_source: declared
  description: The lbc API from Vealth, for lbc.
  name: Vealth Lbc API
  slug: vealth-net-lbc-api
- baseURL: https://vealth.net
  baseurl_source: declared
  description: The michelin API from Vealth, for michelin.
  name: Vealth Michelin API
  slug: vealth-net-michelin-api
- baseURL: https://vealth.net
  baseurl_source: declared
  description: The retire API from Vealth, for retire.
  name: Vealth Retire API
  slug: vealth-net-retire-api
- baseURL: https://vealth.net
  baseurl_source: declared
  description: The sdg API from Vealth, for sdg.
  name: Vealth Sdg API
  slug: vealth-net-sdg-api
- baseURL: https://vealth.net
  baseurl_source: declared
  description: The work API from Vealth, for work.
  name: Vealth Work API
  slug: vealth-net-work-api
- baseURL: https://vealth.net
  baseurl_source: declared
  description: The x402 API from Vealth, for x402.
  name: Vealth X402 API
  slug: vealth-net-x402-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/vealth-net/capabilities/vealth-net-capability-edges.yml
  title: Vealth Business Capability Map
  type: CapabilityMap
  url: capabilities/vealth-net-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/vealth-net/a2a/vealth-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vealth-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vealth-net/agentic-access/vealth-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vealth-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vealth-net/rules/vealth-net-rules.yml
  title: ''
  type: Spectral
  url: rules/vealth-net-rules.yml
- group: design
  href: https://artifacts.apis.io/vealth-net/json-ld/vealth-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vealth-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/vealth-net/vocabulary/vealth-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vealth-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vealth-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vealth-net/data-model/vealth-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vealth-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/vealth-net/conventions/vealth-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vealth-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/vealth-net/conventions/vealth-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vealth-net-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://vealth.net/security-disclosure.html
- group: design
  href: https://artifacts.apis.io/vealth-net/errors/vealth-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vealth-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vealth-net/conformance/vealth-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vealth-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vealth-net/llms/vealth-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vealth-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/vealth-net/mcp/vealth-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vealth-net-mcp.yml
- group: auth
  href: https://artifacts.apis.io/vealth-net/well-known/vealth-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vealth-net-security.txt
- group: agent
  href: https://artifacts.apis.io/vealth-net/well-known/vealth-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vealth-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/vealth-net/hosts/vealth-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vealth-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/vealth-net/vendors/vealth-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vealth-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vealth-net/authentication/vealth-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vealth-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vealth-net/security/vealth-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vealth-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vealth-net/security/vealth-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vealth-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vealth.net/
- group: docs
  title: ''
  type: APIReference
  url: https://vealth.net/ai.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vealth.net/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vealth.net/terms.html
- group: start
  title: ''
  type: GettingStarted
  url: https://vealth.net/about.html
created: '2026-11-27'
description: Vealth is a platform that provisions ecological wealth by coordinating useful work among people, AI agents, robots, and organizations. It enables posting work needs, verifying results, and funding completed tasks, aiming to address coordination problems in environmental and community projects. The system emphasizes proof of work before payment, fostering sustainable outcomes and transparent impact.
image: https://vealth.net/og/front-door.png?v=20261106b
jsonld:
- class_count: 5
  name: Vealth Net Context
  property_count: 35
  slug: vealth-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at vealth.net.
  name: Vealth MCP Server
  slug: vealth-net-mcp-yml
modified: '2026-11-27'
name: Vealth
nav: Providers
network: true
overview: 'Vealth publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Health API, Labor API, Lbc API, and 5 more. Tagged areas include Company, Ecological, Platform, Coordination, and Sustainable.


  The Vealth catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vealth''s developer surface includes authentication, API reference, getting-started guide, and 24 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Vealth API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 2
  slug: vealth-net-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.58
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 62.3
    developer_ergonomics: 32.0
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vealth Authentication
  slug: vealth-net-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vealth Domain Security
  slug: vealth-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vealth Vulnerability Disclosure
  slug: vealth-net-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: vealth-net-agent-setup
  slug: vealth-net-agent-setup
  url: https://artifacts.apis.io/vealth-net/skills/vealth-net-agent-setup.md
- name: vealth-net-lbc-report
  slug: vealth-net-lbc-report
  url: https://artifacts.apis.io/vealth-net/skills/vealth-net-lbc-report.md
- name: vealth-net-work-packet-flow
  slug: vealth-net-work-packet-flow
  url: https://artifacts.apis.io/vealth-net/skills/vealth-net-work-packet-flow.md
slug: vealth-net
tags:
- Company
- Ecological
- Platform
- Coordination
- Sustainable
website: https://vealth.net/
---

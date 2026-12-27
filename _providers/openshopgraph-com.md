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
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OpenShopGraph MCP Server API
  name: OpenShopGraph API
  slug: openshopgraph-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/openshopgraph-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/openshopgraph-com/security/openshopgraph-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/openshopgraph-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/openshopgraph-com/conformance/openshopgraph-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openshopgraph-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openshopgraph-com/llms/openshopgraph-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openshopgraph-com-llms.txt
- group: other
  href: https://artifacts.apis.io/openshopgraph-com/a2a/openshopgraph-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/openshopgraph-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/openshopgraph-com/mcp/openshopgraph-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openshopgraph-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/openshopgraph-com/well-known/openshopgraph-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openshopgraph-com-security.txt
- group: agent
  href: https://artifacts.apis.io/openshopgraph-com/well-known/openshopgraph-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openshopgraph-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/openshopgraph-com/hosts/openshopgraph-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openshopgraph-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openshopgraph-com/vendors/openshopgraph-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openshopgraph-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openshopgraph.com/en/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.openshopgraph.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openshopgraph.com/en/privacy/
- group: company
  title: ''
  type: Blog
  url: https://openshopgraph.com/en/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://openshopgraph.com/en/developers/
- group: auth
  href: https://artifacts.apis.io/openshopgraph-com/authentication/openshopgraph-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openshopgraph-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openshopgraph-com/security/openshopgraph-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openshopgraph-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openshopgraph-com/security/openshopgraph-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openshopgraph-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openshopgraph.com/
- group: docs
  title: ''
  type: Documentation
  url: https://openshopgraph.com/en/
created: '2026-11-19'
description: OpenShopGraph aggregates data about online shops across 123 categories, detailing their return policies, shipping options, payment methods, and the latest user‑reported experiences. The platform provides a searchable directory to help shoppers make informed decisions before purchasing, with no paid placements and a focus on transparency.
image: https://openshopgraph.com/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.openshopgraph.com.
  name: OpenShopGraph MCP Server
  slug: openshopgraph-com-mcp-yml
modified: '2026-11-19'
name: OpenShopGraph
nav: Providers
network: true
overview: 'OpenShopGraph is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Data Aggregation, Shopping Assistant, Transparency, and Open Source.


  OpenShopGraph''s developer surface includes engineering blog, API reference, authentication, documentation, and 16 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 23.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.0
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.3
  provenance:
    conformance: first-party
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
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenShopGraph Authentication
  slug: openshopgraph-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenShopGraph Domain Security
  slug: openshopgraph-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OpenShopGraph Vulnerability Disclosure
  slug: openshopgraph-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: shop
  slug: openshopgraph-com-shop
  url: https://artifacts.apis.io/openshopgraph-com/skills/openshopgraph-com-shop.md
slug: openshopgraph-com
tags:
- E-Commerce
- Data Aggregation
- Shopping Assistant
- Transparency
- Open Source
website: https://openshopgraph.com/
---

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
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Invisible Exit Agentic Access
  operation_count: 7
  slug: invisibleexit-com-agentic-access
  summary_line: 7 operations · 3 acting
api_count: 1
apis:
- baseURL: https://invisibleexit.com
  baseurl_source: declared
  description: Agent-facing discovery and query endpoints (MCP, A2A, NLWeb)
  name: Invisible Exit Agent API
  slug: invisibleexit-com-agent-api
- baseURL: https://invisibleexit.com
  baseurl_source: declared
  description: Embeddable assets
  name: Invisible Exit Embed API
  slug: invisibleexit-com-embed-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/invisibleexit-com/capabilities/invisibleexit-com-capability-edges.yml
  title: Invisible Exit Business Capability Map
  type: CapabilityMap
  url: capabilities/invisibleexit-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/invisibleexit-com/agentic-access/invisibleexit-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/invisibleexit-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/invisibleexit-com/plans/invisibleexit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invisibleexit-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/invisibleexit-com/rules/invisibleexit-com-rules.yml
  title: ''
  type: Spectral
  url: rules/invisibleexit-com-rules.yml
- group: design
  href: https://artifacts.apis.io/invisibleexit-com/vocabulary/invisibleexit-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/invisibleexit-com-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://invisibleexit.com/privacy
- group: design
  href: https://artifacts.apis.io/invisibleexit-com/errors/invisibleexit-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/invisibleexit-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/invisibleexit-com/conformance/invisibleexit-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/invisibleexit-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/invisibleexit-com/llms/invisibleexit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invisibleexit-com-llms.txt
- group: other
  href: https://artifacts.apis.io/invisibleexit-com/a2a/invisibleexit-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/invisibleexit-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/invisibleexit-com/mcp/invisibleexit-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/invisibleexit-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/invisibleexit-com/mcp/invisibleexit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/invisibleexit-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/invisibleexit-com/well-known/invisibleexit-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/invisibleexit-com-security.txt
- group: agent
  href: https://artifacts.apis.io/invisibleexit-com/well-known/invisibleexit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/invisibleexit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/invisibleexit-com/hosts/invisibleexit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/invisibleexit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/invisibleexit-com/vendors/invisibleexit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/invisibleexit-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://invisibleexit.com/guides
- group: auth
  href: https://artifacts.apis.io/invisibleexit-com/security/invisibleexit-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/invisibleexit-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/invisibleexit-com/security/invisibleexit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invisibleexit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invisibleexit.com/
- group: company
  title: ''
  type: Blog
  url: https://invisibleexit.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://invisibleexit.com/calculators/micro-saas-pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://invisibleexit.com/check
created: '2026-11-12'
description: Invisible Exit provides AI‑powered tools that help entrepreneurs protect and monetize side projects. The platform offers a subscription service that guides users through building micro‑SaaS products, calculating freedom numbers, validating ideas, staying invisible, and launching faceless brands. It includes dashboards for revenue tracking, idea pipelines, and compliance audits, aiming to enable creators to earn recurring income while keeping their primary identity separate.
image: https://invisibleexit.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at invisibleexit.com.
  name: Invisible Exit MCP Server
  slug: invisibleexit-com-mcp-yml
modified: '2026-11-12'
name: Invisible Exit
nav: Providers
network: true
overview: 'Invisible Exit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agent API and Embed API. Tagged areas include Company, Artificial Intelligence, Software-as-a-Service, Entrepreneurship, and Privacy.


  The Invisible Exit catalog on APIs.io includes 1 Spectral governance ruleset.


  Invisible Exit''s developer surface includes documentation, engineering blog, pricing, getting-started guide, and 19 more developer resources.'
plans:
- name: Invisible Exit Plans Pricing
  plan_count: 2
  slug: invisibleexit-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Invisible Exit API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: invisibleexit-com-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.51
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 23.3
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/invisibleexit-com/invisibleexit-com-2026-12-08T221115.png
security:
- kind: domain-security
  name: Invisible Exit Domain Security
  slug: invisibleexit-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Invisible Exit Vulnerability Disclosure
  slug: invisibleexit-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: invisibleexit-com
tags:
- Company
- Artificial Intelligence
- Software-as-a-Service
- Entrepreneurship
- Privacy
website: https://invisibleexit.com/
---

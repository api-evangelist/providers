---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Elements Live Agentic Access
  operation_count: 14
  slug: elements-live-com-agentic-access
  summary_line: 14 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.elements-live.com/v1
  baseurl_source: declared
  description: The Elements API from Elements Live — 4 operation(s) for elements.
  name: Elements Live Elements API
  slug: elements-live-com-elements-api
- baseURL: https://www.elements-live.com/v1
  baseurl_source: declared
  description: The Lab API from Elements Live — 2 operation(s) for lab.
  name: Elements Live Lab API
  slug: elements-live-com-lab-api
- baseURL: https://www.elements-live.com/v1
  baseurl_source: declared
  description: The Research API from Elements Live — 1 operation(s) for research.
  name: Elements Live Research API
  slug: elements-live-com-research-api
- baseURL: https://www.elements-live.com/v1
  baseurl_source: declared
  description: The Subjects API from Elements Live — 5 operation(s) for subjects.
  name: Elements Live Subjects API
  slug: elements-live-com-subjects-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/elements-live-com/capabilities/elements-live-com-capability-edges.yml
  title: Elements Live Business Capability Map
  type: CapabilityMap
  url: capabilities/elements-live-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/elements-live-com/agentic-access/elements-live-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/elements-live-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/elements-live-com/plans/elements-live-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/elements-live-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/elements-live-com/rules/elements-live-com-rules.yml
  title: ''
  type: Spectral
  url: rules/elements-live-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/elements-live-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/elements-live-com/conformance/elements-live-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elements-live-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elements-live-com/llms/elements-live-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elements-live-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/elements-live-com/mcp/elements-live-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/elements-live-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/elements-live-com/hosts/elements-live-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elements-live-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/elements-live-com/vendors/elements-live-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elements-live-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elements-live.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elements-live.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.elements-live.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.elements-live.com/auth/login
- group: docs
  title: ''
  type: APIReference
  url: https://www.elements-live.com/docs/api
- group: auth
  href: https://artifacts.apis.io/elements-live-com/authentication/elements-live-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elements-live-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/elements-live-com/security/elements-live-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elements-live-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://elements-live.com/
created: '2026-11-06'
description: Elements Live provides a real-time scientific research trends dashboard covering all 118 chemical elements. It offers Research Intensity Scores derived from live publication volume and citation data, spanning over a century of history. Users can explore citation networks, publication impact, and trend analytics across disciplines, enabling data-driven insights into scientific activity.
image: https://www.elements-live.com/static/img/og-card.png?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at www.elements-live.com.
  name: Elements Live MCP Server
  slug: elements-live-com-mcp-yml
modified: '2026-11-06'
name: Elements Live
nav: Providers
network: true
overview: 'Elements Live publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Elements API, Lab API, Research API, and 1 more. Tagged areas include Research, Science, Metrics, Dashboards, and Data.


  The Elements Live catalog on APIs.io includes 1 Spectral governance ruleset.


  Elements Live''s developer surface includes pricing, API reference, authentication, and 15 more developer resources.'
plans:
- name: Elements Live Plans Pricing
  plan_count: 2
  slug: elements-live-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Elements Live API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: elements-live-com-rules
score:
  band: thin
  composite: 37.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.55
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 46.8
    developer_ergonomics: 20.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Elements Live Authentication
  slug: elements-live-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Elements Live Domain Security
  slug: elements-live-com-domain-security
  summary_line: TLSv1.3
slug: elements-live-com
tags:
- Research
- Science
- Metrics
- Dashboards
- Data
website: https://elements-live.com/
---

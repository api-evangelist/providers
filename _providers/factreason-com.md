---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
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
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: FactReason Agentic Access
  operation_count: 20
  slug: factreason-com-agentic-access
  summary_line: 20 operations · 4 acting
api_count: 1
apis:
- baseURL: https://factreason.com
  baseurl_source: declared
  description: The Apis API from FactReason — 7 operation(s) for apis.
  name: FactReason APIs API
  slug: factreason-com-apis-api
- baseURL: https://factreason.com
  baseurl_source: declared
  description: The Balance API from FactReason — 1 operation(s) for balance.
  name: FactReason Balance API
  slug: factreason-com-balance-api
- baseURL: https://factreason.com
  baseurl_source: declared
  description: The Components API from FactReason — 2 operation(s) for components.
  name: FactReason Components API
  slug: factreason-com-components-api
- baseURL: https://factreason.com
  baseurl_source: declared
  description: The Discover API from FactReason — 1 operation(s) for discover.
  name: FactReason Discover API
  slug: factreason-com-discover-api
- baseURL: https://factreason.com
  baseurl_source: declared
  description: The Health API from FactReason — 1 operation(s) for health.
  name: FactReason Health API
  slug: factreason-com-health-api
- baseURL: https://factreason.com
  baseurl_source: declared
  description: The Keys API from FactReason — 1 operation(s) for keys.
  name: FactReason Keys API
  slug: factreason-com-keys-api
- baseURL: https://factreason.com
  baseurl_source: declared
  description: The Mcp API from FactReason — 1 operation(s) for mcp.
  name: FactReason MCP API
  slug: factreason-com-mcp-api
- baseURL: https://factreason.com
  baseurl_source: declared
  description: The Packages API from FactReason — 2 operation(s) for packages.
  name: FactReason Packages API
  slug: factreason-com-packages-api
- baseURL: https://factreason.com
  baseurl_source: declared
  description: The Pricing API from FactReason — 1 operation(s) for pricing.
  name: FactReason Pricing API
  slug: factreason-com-pricing-api
- baseURL: https://factreason.com
  baseurl_source: declared
  description: The Report Error API from FactReason — 1 operation(s) for report error.
  name: FactReason Report Error API
  slug: factreason-com-report-error-api
- baseURL: https://factreason.com
  baseurl_source: declared
  description: The Search API from FactReason — 1 operation(s) for search.
  name: FactReason Search API
  slug: factreason-com-search-api
- baseURL: https://factreason.com
  baseurl_source: declared
  description: The Stats API from FactReason — 1 operation(s) for stats.
  name: FactReason Stats API
  slug: factreason-com-stats-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/factreason-com/capabilities/factreason-com-capability-edges.yml
  title: FactReason Business Capability Map
  type: CapabilityMap
  url: capabilities/factreason-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/factreason-com/agentic-access/factreason-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/factreason-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/factreason-com/plans/factreason-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/factreason-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/factreason-com/rules/factreason-com-rules.yml
  title: ''
  type: Spectral
  url: rules/factreason-com-rules.yml
- group: operate
  href: https://artifacts.apis.io/factreason-com/changelog/factreason-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/factreason-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://factreason.com/terms
- group: design
  href: https://artifacts.apis.io/factreason-com/errors/factreason-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/factreason-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/factreason-com/conformance/factreason-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/factreason-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/factreason-com/llms/factreason-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/factreason-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/factreason-com/mcp/factreason-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/factreason-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/factreason-com/well-known/factreason-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/factreason-com-security.txt
- group: agent
  href: https://artifacts.apis.io/factreason-com/well-known/factreason-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/factreason-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/factreason-com/hosts/factreason-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/factreason-com-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://factreason.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://factreason.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/factreason-com/authentication/factreason-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/factreason-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/factreason-com/security/factreason-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/factreason-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/factreason-com/security/factreason-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/factreason-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://factreason.com/
- group: docs
  title: ''
  type: Documentation
  url: https://factreason.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://factreason.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://factreason.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://factreason.com/privacy
created: '2026-11-07'
description: FactReason provides coding agents with verifiable npm and PyPI upgrade advisories, API schemas, and component facts over its MCP platform. The service offers metered access to upgrade data, complete with source evidence, enabling AI agents to safely incorporate dependency updates. FactReason aims to improve software supply chain security and reliability for developers and automated tools.
image: https://factreason.com/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at factreason.com.
  name: FactReason MCP Server
  slug: factreason-com-mcp-yml
modified: '2026-11-07'
name: FactReason
nav: Providers
network: true
overview: 'FactReason publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including APIs API, Balance API, Components API, and 9 more. Tagged areas include Reference Data, AI Agents, Dependency Management, API Catalog, and Upgrade Advisories.


  The FactReason catalog on APIs.io includes 1 Spectral governance ruleset.


  FactReason''s developer surface includes changelog, API reference, authentication, documentation, pricing, and 18 more developer resources.'
plans:
- name: FactReason Plans Pricing
  plan_count: 8
  slug: factreason-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: FactReason API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: factreason-com-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.88
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 52.7
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FactReason Authentication
  slug: factreason-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FactReason Domain Security
  slug: factreason-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: FactReason Vulnerability Disclosure
  slug: factreason-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: factreason-com
tags:
- Reference Data
- AI Agents
- Dependency Management
- API Catalog
- Upgrade Advisories
- Metered API
website: https://factreason.com/
---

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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Scrutica Agentic Access
  operation_count: 6
  slug: scrutica-com-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://scrutica.com
  baseurl_source: declared
  description: The Datasets API from Scrutica — 1 operation(s) for datasets.
  name: Scrutica Datasets API
  slug: scrutica-com-datasets-api
- baseURL: https://scrutica.com
  baseurl_source: declared
  description: The Export Controls API from Scrutica — 1 operation(s) for export controls.
  name: Scrutica Export Controls API
  slug: scrutica-com-export-controls-api
- baseURL: https://scrutica.com
  baseurl_source: declared
  description: The Health API from Scrutica — 1 operation(s) for health.
  name: Scrutica Health API
  slug: scrutica-com-health-api
- baseURL: https://scrutica.com
  baseurl_source: declared
  description: The Page Md API from Scrutica — 1 operation(s) for page md.
  name: Scrutica Page Md API
  slug: scrutica-com-page-md-api
- baseURL: https://scrutica.com
  baseurl_source: declared
  description: The Sovereign Programs API from Scrutica — 2 operation(s) for sovereign programs.
  name: Scrutica Sovereign Programs API
  slug: scrutica-com-sovereign-programs-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/scrutica-com/agentic-access/scrutica-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scrutica-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/scrutica-com/rules/scrutica-com-rules.yml
  title: ''
  type: Spectral
  url: rules/scrutica-com-rules.yml
- group: operate
  href: https://artifacts.apis.io/scrutica-com/changelog/scrutica-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/scrutica-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://scrutica.com/privacy
- group: design
  href: https://artifacts.apis.io/scrutica-com/errors/scrutica-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scrutica-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scrutica-com/conformance/scrutica-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scrutica-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scrutica-com/llms/scrutica-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scrutica-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scrutica-com/mcp/scrutica-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scrutica-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/scrutica-com/well-known/scrutica-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scrutica-com-security.txt
- group: agent
  href: https://artifacts.apis.io/scrutica-com/well-known/scrutica-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scrutica-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scrutica-com/hosts/scrutica-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scrutica-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scrutica-com/vendors/scrutica-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scrutica-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scrutica.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://scrutica.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://scrutica.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/scrutica-com/security/scrutica-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scrutica-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scrutica-com/security/scrutica-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scrutica-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scrutica.com/
created: '2026-11-23'
description: Scrutica is an open-access compute governance platform that aggregates, cross-references, and analyses AI infrastructure data, including facilities, supply chains, export controls, and sovereign programmes. It provides a searchable reference for researchers and policymakers to understand the physical AI compute ecosystem.
image: https://scrutica.com/api/og/home
layout: provider
mcp_servers:
- description: Remote MCP server at scrutica.com.
  name: Scrutica MCP Server
  slug: scrutica-com-mcp-yml
modified: '2026-11-23'
name: Scrutica
nav: Providers
network: true
overview: 'Scrutica publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Datasets API, Export Controls API, Health API, and 2 more. Tagged areas include Artificial Intelligence, Compute, Governance, Infrastructure, and Data.


  The Scrutica catalog on APIs.io includes 1 Spectral governance ruleset.


  Scrutica''s developer surface includes changelog, API reference, and 16 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Scrutica API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: scrutica-com-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    base: 32.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.92
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 7.0
    discoverability: 91.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Scrutica Domain Security
  slug: scrutica-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Scrutica Vulnerability Disclosure
  slug: scrutica-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: scrutica-com
tags:
- Artificial Intelligence
- Compute
- Governance
- Infrastructure
- Data
website: https://scrutica.com/
---

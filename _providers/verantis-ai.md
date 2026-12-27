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
  band: agent-aware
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Verantis Agentic Access
  operation_count: 8
  slug: verantis-ai-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://app.verantis.ai
  baseurl_source: declared
  description: The Check API from Verantis, for check.
  name: Verantis Check API
  slug: verantis-ai-check-api
- baseURL: https://app.verantis.ai
  baseurl_source: declared
  description: The Entities API from Verantis, for entities.
  name: Verantis Entities API
  slug: verantis-ai-entities-api
- baseURL: https://app.verantis.ai
  baseurl_source: declared
  description: The Operators API from Verantis, for operators.
  name: Verantis Operators API
  slug: verantis-ai-operators-api
- baseURL: https://app.verantis.ai
  baseurl_source: declared
  description: The Overview API from Verantis, for overview.
  name: Verantis Overview API
  slug: verantis-ai-overview-api
- baseURL: https://app.verantis.ai
  baseurl_source: declared
  description: The Services API from Verantis, for services.
  name: Verantis Services API
  slug: verantis-ai-services-api
- baseURL: https://app.verantis.ai
  baseurl_source: declared
  description: The Stats API from Verantis, for stats.
  name: Verantis Stats API
  slug: verantis-ai-stats-api
- baseURL: https://app.verantis.ai
  baseurl_source: declared
  description: The Verdict API from Verantis, for verdict.
  name: Verantis Verdict API
  slug: verantis-ai-verdict-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/verantis-ai/capabilities/verantis-ai-capability-edges.yml
  title: Verantis Business Capability Map
  type: CapabilityMap
  url: capabilities/verantis-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/verantis-ai/agentic-access/verantis-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verantis-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/verantis-ai/rules/verantis-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/verantis-ai-rules.yml
- group: auth
  title: ''
  type: Security
  url: https://verantis.ai/terms
- group: design
  href: https://artifacts.apis.io/verantis-ai/errors/verantis-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verantis-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verantis-ai/conformance/verantis-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verantis-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verantis-ai/llms/verantis-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verantis-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/verantis-ai/mcp/verantis-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/verantis-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/verantis-ai/well-known/verantis-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/verantis-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/verantis-ai/well-known/verantis-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verantis-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/verantis-ai/hosts/verantis-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verantis-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/verantis-ai/vendors/verantis-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verantis-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/verantis-ai/security/verantis-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verantis-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/verantis-ai/security/verantis-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verantis-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verantis.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://verantis.ai/api
- group: docs
  title: ''
  type: APIReference
  url: https://verantis.ai/api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verantis.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verantis.ai/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.verantis.ai/overview
created: '2026-11-27'
description: Verantis provides a verified directory for machine payments, offering a centralized MCP server that can be accessed remotely via https://api.verantis.ai/mcp. The platform aggregates payment data, supports integration through raw HTTP JSON APIs, and includes documentation, methodology, and terms. It is intended for informational use and does not constitute financial, investment, or legal advice. Verantis aims to improve transparency and accessibility of machine payment data for developers and analysts.
image: https://verantis.ai/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.verantis.ai.
  name: Verantis MCP Server
  slug: verantis-ai-mcp-yml
modified: '2026-11-27'
name: Verantis
nav: Providers
network: true
overview: 'Verantis publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Check API, Entities API, Operators API, and 4 more. Tagged areas include Company, Payments, Directory, and Machine Payments.


  The Verantis catalog on APIs.io includes 1 Spectral governance ruleset.


  Verantis'' developer surface includes documentation, API reference, and 18 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Verantis API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: verantis-ai-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 19.5
      score: 18.8
      weight: 0.15
    base: 29.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.5
  coverage:
    artifact_dirs: 14
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 18.2
    contract_quality: 48.6
    developer_ergonomics: 25.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Verantis Domain Security
  slug: verantis-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Verantis Vulnerability Disclosure
  slug: verantis-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: verantis-ai
tags:
- Company
- Payments
- Directory
- Machine Payments
website: https://verantis.ai/
---

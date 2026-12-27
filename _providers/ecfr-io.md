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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ecfr-io Agentic Access
  operation_count: 3
  slug: ecfr-io-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://ecfr.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Document API from ecfr-io — 1 operation(s) for document.
  name: ecfr-io Document API
  slug: ecfr-io-document-api
- baseURL: https://ecfr.io
  baseurl_source: declared
  description: The Search API from ecfr-io — 1 operation(s) for search.
  name: ecfr-io Search API
  slug: ecfr-io-search-api
- baseURL: https://ecfr.io
  baseurl_source: declared
  conformant_ops: 1
  description: The Titles API from ecfr-io — 1 operation(s) for titles.
  name: ecfr-io Titles API
  slug: ecfr-io-titles-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/ecfr-io/capabilities/ecfr-io-capability-edges.yml
  title: ecfr-io Business Capability Map
  type: CapabilityMap
  url: capabilities/ecfr-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ecfr-io/mcp/ecfr-io-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/ecfr-io-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ecfr-io/agentic-access/ecfr-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ecfr-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ecfr-io/rules/ecfr-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ecfr-io-rules.yml
- group: agent
  href: https://artifacts.apis.io/ecfr-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ecfr-io/errors/ecfr-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ecfr-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ecfr-io/conformance/ecfr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ecfr-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ecfr-io/llms/ecfr-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecfr-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ecfr-io/well-known/ecfr-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecfr-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ecfr-io/hosts/ecfr-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ecfr-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ecfr-io/vendors/ecfr-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ecfr-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ecfr-io/security/ecfr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecfr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ecfr.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ecfr.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://ecfr.io/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://ecfr.io/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ecfr.io/privacy-policy
- group: other
  href: https://artifacts.apis.io/ecfr-io/privacy/ecfr-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ecfr-io-privacy-policy.yml
created: '2026-10-30'
description: eCFR.io provides free, read‑only JSON API and MCP server access to the Electronic Code of Federal Regulations (eCFR). Users can search, browse, and retrieve current and historical federal regulations without authentication. The service includes an OpenAPI specification, developer guides, and example usage, supporting cross‑origin requests for applications and AI agents.
layout: provider
modified: '2026-10-30'
name: ecfr-io
nav: Providers
network: true
overview: 'ecfr-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Document API, Search API, and Titles API. Tagged areas include Government, Law, Regulations, Open Data, and Free.


  The ecfr-io catalog on APIs.io includes 1 Spectral governance ruleset.


  ecfr-io''s developer surface includes documentation, API reference, getting-started guide, and 15 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: ecfr-io API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: ecfr-io-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.41
      facet: regulatory
      mean: 13.3
      score: 10.6
      weight: 0.15
    base: 34.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.91
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 26.1
    contract_governance: 18.2
    contract_quality: 47.6
    developer_ergonomics: 34.2
    discoverability: 81.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ecfr-io/ecfr-io-2026-11-03T131255.png
security:
- kind: domain-security
  name: ecfr-io Domain Security
  slug: ecfr-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ecfr-io
tags:
- Government
- Law
- Regulations
- Open Data
- Free
website: https://ecfr.io/
---

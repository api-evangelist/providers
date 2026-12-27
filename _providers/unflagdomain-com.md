---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: unflagdomain Agentic Access
  operation_count: 4
  slug: unflagdomain-com-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://unflagdomain.com
  baseurl_source: declared
  description: The Scan API from unflagdomain, for scan.
  name: unflagdomain Scan API
  slug: unflagdomain-com-scan-api
- baseURL: https://unflagdomain.com
  baseurl_source: declared
  description: The Service API from unflagdomain, for service.
  name: unflagdomain Service API
  slug: unflagdomain-com-service-api
- baseURL: https://unflagdomain.com
  baseurl_source: declared
  description: The Stats API from unflagdomain, for stats.
  name: unflagdomain Stats API
  slug: unflagdomain-com-stats-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/unflagdomain-com/agentic-access/unflagdomain-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unflagdomain-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/unflagdomain-com/plans/unflagdomain-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unflagdomain-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unflagdomain-com/rules/unflagdomain-com-rules.yml
  title: ''
  type: Spectral
  url: rules/unflagdomain-com-rules.yml
- group: design
  href: https://artifacts.apis.io/unflagdomain-com/json-ld/unflagdomain-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unflagdomain-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/unflagdomain-com/vocabulary/unflagdomain-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unflagdomain-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/unflagdomain-com/data-model/unflagdomain-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unflagdomain-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/unflagdomain-com/errors/unflagdomain-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unflagdomain-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unflagdomain-com/conformance/unflagdomain-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unflagdomain-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unflagdomain-com/llms/unflagdomain-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unflagdomain-com-llms.txt
- group: build
  href: https://artifacts.apis.io/unflagdomain-com/mcp/unflagdomain-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/unflagdomain-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/unflagdomain-com/mcp/unflagdomain-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unflagdomain-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unflagdomain-com/well-known/unflagdomain-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unflagdomain-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/unflagdomain-com/hosts/unflagdomain-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unflagdomain-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/unflagdomain-com/vendors/unflagdomain-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unflagdomain-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unflagdomain.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unflagdomain.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://unflagdomain.com/pricing
- group: start
  title: ''
  type: Login
  url: https://unflagdomain.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://unflagdomain.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://unflagdomain.com/developers
- group: company
  title: ''
  type: Blog
  url: https://unflagdomain.com/blog
- group: auth
  href: https://artifacts.apis.io/unflagdomain-com/authentication/unflagdomain-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unflagdomain-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unflagdomain-com/security/unflagdomain-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unflagdomain-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unflagdomain.com/
created: '2026-11-27'
description: unflagdomain provides website blacklist removal and false‑positive delisting services. It scans domains across 136 security vendors, identifies which have flagged the site, and for a one‑time €49 fee sends a removal request to each vendor on the customer’s behalf. The service aims to quickly restore legitimate sites to the open internet, reducing downtime and reputational damage caused by erroneous blocklisting.
image: https://unflagdomain.com/opengraph-image?761bcf16f697fd00
json_schemas:
- name: BlocklistStats
  property_count: 5
  slug: unflagdomain-com-blocklist-stats
- name: ScanResult
  property_count: 10
  slug: unflagdomain-com-scan-result
- name: ServiceInfo
  property_count: 13
  slug: unflagdomain-com-service-info
jsonld:
- class_count: 5
  name: Unflagdomain Com Context
  property_count: 33
  slug: unflagdomain-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at unflagdomain.com.
  name: unflagdomain MCP Server
  slug: unflagdomain-com-mcp-yml
modified: '2026-11-27'
name: unflagdomain
nav: Providers
network: true
overview: 'unflagdomain publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Scan API, Service API, and Stats API. Tagged areas include Blacklist, Domain, Security, delisting, and Removal.


  The unflagdomain catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  unflagdomain''s developer surface includes pricing, documentation, engineering blog, authentication, and 20 more developer resources.'
plans:
- name: unflagdomain Plans Pricing
  plan_count: 1
  slug: unflagdomain-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: unflagdomain API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: unflagdomain-com-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.79
  coverage:
    artifact_dirs: 23
    catalog_earned: 67.2
    catalog_earned_first_party: 8.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 62.1
    developer_ergonomics: 32.6
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: unflagdomain Authentication
  slug: unflagdomain-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: unflagdomain Domain Security
  slug: unflagdomain-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: unflagdomain-com
tags:
- Blacklist
- Domain
- Security
- delisting
- Removal
website: https://unflagdomain.com/
---

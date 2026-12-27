---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: vaanzari-com Agentic Access
  operation_count: 1
  slug: vaanzari-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://vaanzari.com
  baseurl_source: declared
  description: International storefront stablecoin checkout and admin custody reconciliation. Separate from agent hosted-checkout OAuth tools.
  name: vaanzari-com Stablecoin API
  slug: vaanzari-com-stablecoin-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/vaanzari-com/data-model/vaanzari-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vaanzari-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/vaanzari-com/agentic-access/vaanzari-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vaanzari-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vaanzari-com/rules/vaanzari-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vaanzari-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vaanzari-com/vocabulary/vaanzari-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vaanzari-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/vaanzari-com/changelog/vaanzari-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vaanzari-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/vaanzari-com/authentication/vaanzari-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vaanzari-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://vaanzari.com/developers/versioning
- group: design
  href: https://artifacts.apis.io/vaanzari-com/lifecycle/vaanzari-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vaanzari-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vaanzari-com/errors/vaanzari-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vaanzari-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vaanzari-com/conformance/vaanzari-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vaanzari-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vaanzari-com/llms/vaanzari-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vaanzari-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/vaanzari-com/mcp/vaanzari-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vaanzari-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vaanzari-com/well-known/vaanzari-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vaanzari-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vaanzari-com/hosts/vaanzari-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vaanzari-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/vaanzari-com/vendors/vaanzari-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vaanzari-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vaanzari.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vaanzari.com/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://vaanzari.com/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vaanzari
- group: auth
  href: https://artifacts.apis.io/vaanzari-com/security/vaanzari-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaanzari-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vaanzari.com/
created: '2026-11-27'
description: Vaanzari operates an online catalogue for Vaanzari Silks Private Limited that lists Banarasi sarees, including Art Silk, Semi Katan Silk, Malmal Cotton, Jamawar, Mashru, Tissue, Viscose, and Viscose Cotton varieties. The site provides product facts such as silk type, zari, weave, motif, craft time, provenance, certification, dimensions, and artisan information, and offers the catalogue to customers worldwide through a public REST API for agents and developers. Shipping, returns, and other policies are detailed for customers in multiple markets.
image: https://vaanzari.com/og/vaanzari-default.jpg
json_schemas:
- name: StablecoinRail
  property_count: 0
  slug: vaanzari-com-stablecoin-rail
layout: provider
mcp_servers:
- description: Remote MCP server at vaanzari.com.
  name: vaanzari-com MCP Server
  slug: vaanzari-com-mcp-yml
modified: '2026-11-27'
name: vaanzari-com
nav: Providers
network: true
overview: 'vaanzari-com publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Stablecoin API. Tagged areas include Sarees, Catalog API, and Artisans.


  The vaanzari-com catalog on APIs.io includes 1 Spectral governance ruleset.


  vaanzari-com''s developer surface includes changelog, authentication, API reference, and 18 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: vaanzari-com API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: vaanzari-com-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 37.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.59
  coverage:
    artifact_dirs: 21
    catalog_earned: 43.2
    catalog_earned_first_party: 0.0
    catalog_gap: 56.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: vaanzari-com Authentication
  slug: vaanzari-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: vaanzari-com Domain Security
  slug: vaanzari-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vaanzari-com
tags:
- Sarees
- Catalog API
- Artisans
website: https://vaanzari.com/
---

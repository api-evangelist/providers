---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Domandata Agentic Access
  operation_count: 6
  slug: domandata-net-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.domandata.net
  baseurl_source: declared
  description: 'Read-only access to the surveys a user can edit in Domandata: cursor-paginated survey responses, the codebook (data dictionary), and full-dataset exports as CSV, JSON, SPSS, Stata or R, plus backgroun'
  name: Domandata Survey Data API
  slug: domandata-net-api
artifact_total: 13
common:
- group: operate
  href: https://artifacts.apis.io/domandata-net/rate-limits/domandata-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/domandata-net-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/domandata-net/lifecycle/domandata-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/domandata-net-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/domandata-net/agentic-access/domandata-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/domandata-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/domandata-net/conventions/domandata-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/domandata-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/domandata-net/errors/domandata-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/domandata-net-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/domandata-net/well-known/domandata-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/domandata-net-security.txt
- group: agent
  href: https://artifacts.apis.io/domandata-net/well-known/domandata-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/domandata-net-well-known.yml
- group: build
  href: https://artifacts.apis.io/domandata-net/integrations/domandata-net-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/domandata-net-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/domandata-net/finops/domandata-net-finops.yml
  title: ''
  type: FinOps
  url: finops/domandata-net-finops.yml
- group: agent
  href: https://artifacts.apis.io/domandata-net/mcp/domandata-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/domandata-net-mcp.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.domandata.net/guides
- group: commercial
  href: https://artifacts.apis.io/domandata-net/plans/domandata-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/domandata-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/domandata-net/rules/domandata-net-rules.yml
  title: ''
  type: Spectral
  url: rules/domandata-net-rules.yml
- group: design
  href: https://artifacts.apis.io/domandata-net/json-ld/domandata-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/domandata-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/domandata-net/vocabulary/domandata-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/domandata-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/domandata-net/data-model/domandata-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/domandata-net-data-model.yml
- group: operate
  href: https://artifacts.apis.io/domandata-net/changelog/domandata-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/domandata-net-changelog.yml
- group: design
  href: https://artifacts.apis.io/domandata-net/conventions/domandata-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/domandata-net-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.domandata.net/trust
- group: auth
  href: https://artifacts.apis.io/domandata-net/authentication/domandata-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/domandata-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/domandata-net/conformance/domandata-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/domandata-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/domandata-net/llms/domandata-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/domandata-net-llms.txt
- group: other
  href: https://artifacts.apis.io/domandata-net/hosts/domandata-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/domandata-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/domandata-net/vendors/domandata-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/domandata-net-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.domandata.net/status
- group: auth
  title: ''
  type: Security
  url: https://www.domandata.net/security
- group: start
  title: ''
  type: Login
  url: https://www.domandata.net/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.domandata.net/changelog
- group: auth
  href: https://artifacts.apis.io/domandata-net/security/domandata-net-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/domandata-net-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/domandata-net/security/domandata-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/domandata-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/domandata-net/security/domandata-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/domandata-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.domandata.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.domandata.net/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.domandata.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.domandata.net/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.domandata.net/help
coverage:
  checked: '2026-12-02'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable spec.
  evidence:
  - status: 200
    url: https://www.domandata.net/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-05'
description: Domandata provides academic survey software for social science research and experiments. It offers visual branching, random assignment, quotas, and analysis‑ready exports, enabling researchers to design complex surveys, manage participant allocation, and obtain clean data for rigorous analysis. The platform supports customizable logic, secure data handling, and integrates with statistical tools, making it suitable for universities, labs, and research institutes seeking robust experimental survey capabilities.
finops:
- has_sources: true
  method: derived
  name: Domandata Finops
  primary_unit: subscription
  service_category: ''
  slug: domandata-net-finops
  template: false
image: https://www.domandata.net/opengraph-image?3aa6850c66b27afc
json_schemas:
- name: GetApiV1ResponsesResponse
  property_count: 2
  slug: domandata-net-get-api-v1-responses-response
jsonld:
- class_count: 1
  name: Domandata Net Context
  property_count: 2
  slug: domandata-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.domandata.net.
  name: Domandata MCP Server
  slug: domandata-mcp-server
modified: '2026-12-07'
name: Domandata
nav: Providers
network: true
overview: 'Domandata publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Survey Data API. Tagged areas include Company, Surveys, Academic, Research, and Software.


  The Domandata catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Domandata''s developer surface includes documentation, changelog, authentication, pricing, support, and 31 more developer resources.'
plans:
- name: Domandata Plans Pricing
  plan_count: 6
  slug: domandata-net-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: Domandata Rate Limits
  slug: domandata-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Domandata API Rules
  rule_count: 70
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 3
  slug: domandata-net-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.75
      facet: regulatory
      mean: 18.4
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.06
  coverage:
    artifact_dirs: 28
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 35.6
    contract_quality: 50.1
    developer_ergonomics: 25.6
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 50.0
      derived: 1
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Domandata Authentication
  slug: domandata-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Domandata Domain Security
  slug: domandata-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Domandata Vulnerability Disclosure
  slug: domandata-net-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Domandata Trust Center
  slug: domandata-net-trust-center
  summary_line: trust center published
slug: domandata-net
tags:
- Company
- Surveys
- Academic
- Research
- Software
website: https://www.domandata.net/
---

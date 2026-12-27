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
  band: agent-aware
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
    error_semantics: derived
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: OFACScreen Agentic Access
  operation_count: 1
  slug: ofacscreen-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.ofacscreen.com/api/v1
  baseurl_source: declared
  description: The Screen API from OFACScreen — 1 operation(s) for screen.
  name: OFACScreen Screen API
  slug: ofacscreen-com-screen-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/ofacscreen-com/vocabulary/ofacscreen-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ofacscreen-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ofacscreen-com/data-model/ofacscreen-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ofacscreen-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ofacscreen-com/agentic-access/ofacscreen-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ofacscreen-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ofacscreen-com/plans/ofacscreen-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ofacscreen-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ofacscreen-com/rules/ofacscreen-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ofacscreen-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/ofacscreen-com/authentication/ofacscreen-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ofacscreen-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ofacscreen-com/errors/ofacscreen-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ofacscreen-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ofacscreen-com/conformance/ofacscreen-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ofacscreen-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ofacscreen-com/llms/ofacscreen-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ofacscreen-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ofacscreen-com/mcp/ofacscreen-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ofacscreen-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ofacscreen-com/hosts/ofacscreen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ofacscreen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ofacscreen-com/vendors/ofacscreen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ofacscreen-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.ofacscreen.com/accounts/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ofacscreen.com/sanctions-screening-mcp-server/
- group: auth
  href: https://artifacts.apis.io/ofacscreen-com/security/ofacscreen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ofacscreen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ofacscreen.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ofacscreen.com/api-docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ofacscreen.com/pricing/
- group: company
  title: ''
  type: About
  url: https://www.ofacscreen.com/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ofacscreen.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ofacscreen.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.ofacscreen.com/blog/
created: '2026-11-19'
description: OFACScreen provides comprehensive sanctions screening software for U.S. businesses, offering daily updates from 14 official OFAC and international lists. The platform enables quick name checks, record-keeping, and integration via an API, helping companies stay compliant without costly enterprise solutions.
json_schemas:
- name: NameScreenResponse
  property_count: 0
  slug: ofacscreen-com-name-screen-response
- name: ScreenRequest
  property_count: 0
  slug: ofacscreen-com-screen-request
layout: provider
mcp_servers:
- description: Remote MCP server at www.ofacscreen.com.
  name: OFACScreen MCP Server
  slug: ofacscreen-com-mcp-yml
modified: '2026-11-19'
name: OFACScreen
nav: Providers
network: true
overview: 'OFACScreen publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Screen API. Tagged areas include Sanctions, Compliance, Screening, and Financial Services.


  The OFACScreen catalog on APIs.io includes 1 Spectral governance ruleset.


  OFACScreen''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: OFACScreen Plans Pricing
  plan_count: 4
  slug: ofacscreen-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: OFACScreen API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: ofacscreen-com-rules
score:
  band: developing
  composite: 44.6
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
    base: 44.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.58
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.8
    catalog_earned_first_party: 12.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 59.3
    developer_ergonomics: 34.9
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: OFACScreen Authentication
  slug: ofacscreen-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OFACScreen Domain Security
  slug: ofacscreen-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ofacscreen-com
tags:
- Sanctions
- Compliance
- Screening
- Financial Services
website: https://ofacscreen.com/
---

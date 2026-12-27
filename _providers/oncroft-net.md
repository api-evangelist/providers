---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Croft API documented at the developer portal
  name: Croft API
  slug: croft-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: 'Croft API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Croft API
  slug: oncroft-net-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/oncroft-net/plans/oncroft-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oncroft-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oncroft-net/rules/oncroft-net-rules.yml
  title: ''
  type: Spectral
  url: rules/oncroft-net-rules.yml
- group: design
  href: https://artifacts.apis.io/oncroft-net/json-ld/oncroft-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oncroft-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/oncroft-net/vocabulary/oncroft-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oncroft-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oncroft-net/data-model/oncroft-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oncroft-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/oncroft-net/conformance/oncroft-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oncroft-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oncroft-net/llms/oncroft-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oncroft-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/oncroft-net/mcp/oncroft-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oncroft-net-mcp.yml
- group: auth
  href: https://artifacts.apis.io/oncroft-net/well-known/oncroft-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oncroft-net-security.txt
- group: auth
  href: https://artifacts.apis.io/oncroft-net/well-known/oncroft-net-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oncroft-net-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/oncroft-net/well-known/oncroft-net-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oncroft-net-app-security.txt
- group: agent
  href: https://artifacts.apis.io/oncroft-net/well-known/oncroft-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oncroft-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/oncroft-net/hosts/oncroft-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oncroft-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/oncroft-net/vendors/oncroft-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oncroft-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oncroft.net/terms/
- group: operate
  title: ''
  type: Support
  url: https://oncroft.net/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://app.oncroft.net/status
- group: operate
  title: ''
  type: Roadmap
  url: https://oncroft.net/templates/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oncroft.net/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.oncroft.net/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://oncroft.net/for/developers/
- group: auth
  href: https://artifacts.apis.io/oncroft-net/security/oncroft-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oncroft-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oncroft-net/security/oncroft-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oncroft-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oncroft.net/
- group: docs
  title: ''
  type: Documentation
  url: https://oncroft.net/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://oncroft.net/pricing/
- group: company
  title: ''
  type: Blog
  url: https://oncroft.net/blog/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://oncroft.net/security/
coverage:
  checked: '2026-11-19'
  detail: Developer portal pages are heavily JavaScript‑rendered and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://oncroft.net/for/developers/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: Croft provides secure, governed hosting for AI‑built internal applications, enabling teams to build, deploy, and manage AI‑driven apps with built‑in single sign‑on, data protection, and compliance controls. Founded by veterans of Litmos and ThisData, the New Zealand‑based platform emphasizes guardrails, exportability, and no vendor lock‑in, offering a free trial without a credit card.
image: https://oncroft.net/assets/og/home.jpg?v=1795115061
json_schemas:
- name: PostCallGithubListIssuesRequest
  property_count: 1
  slug: oncroft-net-post-call-github-list-issues-request
- name: PostCallGithubListIssuesResponse
  property_count: 2
  slug: oncroft-net-post-call-github-list-issues-response
jsonld:
- class_count: 2
  name: Oncroft Net Context
  property_count: 3
  slug: oncroft-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.oncroft.net.
  name: Croft MCP Server
  slug: oncroft-net-mcp-yml
modified: '2026-11-19'
name: Croft
nav: Providers
network: true
overview: 'Croft is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Hosting, Secure, and Governance.


  The Croft catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Croft''s developer surface includes support, documentation, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: Croft Plans Pricing
  plan_count: 4
  slug: oncroft-net-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Croft API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: oncroft-net-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 37.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 25.6
    discoverability: 76.7
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Croft Domain Security
  slug: oncroft-net-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Croft Vulnerability Disclosure
  slug: oncroft-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: oncroft-net
tags:
- Company
- Artificial Intelligence
- Hosting
- Secure
- Governance
- New Zealand
website: https://oncroft.net/
---

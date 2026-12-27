---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Vooks Agentic Access
  operation_count: 13
  slug: vooks-agentic-access
  summary_line: 13 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.vooks.com/api/v1
  baseurl_source: declared
  description: Batch reads and asynchronous catalog exports.
  name: Vooks Bulk API
  slug: vooks-bulk-api
- baseURL: https://www.vooks.com/api/v1
  baseurl_source: declared
  description: Titles and the topics they are filed under.
  name: Vooks Catalog API
  slug: vooks-catalog-api
- baseURL: https://www.vooks.com/api/v1
  baseurl_source: declared
  description: Published subscription plans and trial terms.
  name: Vooks Pricing API
  slug: vooks-pricing-api
- baseURL: https://www.vooks.com/api/v1
  baseurl_source: declared
  description: Fixed test data with production response shapes.
  name: Vooks Sandbox API
  slug: vooks-sandbox-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/vooks/agentic-access/vooks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vooks-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vooks/plans/vooks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vooks-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vooks/rules/vooks-rules.yml
  title: ''
  type: Spectral
  url: rules/vooks-rules.yml
- group: design
  href: https://artifacts.apis.io/vooks/json-ld/vooks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vooks-context.jsonld
- group: design
  href: https://artifacts.apis.io/vooks/vocabulary/vooks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vooks-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vooks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vooks/data-model/vooks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vooks-data-model.yml
- group: design
  href: https://artifacts.apis.io/vooks/conventions/vooks-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vooks-conventions.yml
- group: design
  href: https://artifacts.apis.io/vooks/conventions/vooks-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vooks-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vooks/authentication/vooks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vooks-authentication.yml
- group: design
  href: https://artifacts.apis.io/vooks/errors/vooks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vooks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vooks/conformance/vooks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vooks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vooks/llms/vooks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vooks-llms.txt
- group: other
  href: https://artifacts.apis.io/vooks/a2a/vooks-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vooks-a2a.yml
- group: agent
  href: https://artifacts.apis.io/vooks/mcp/vooks-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vooks-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vooks/well-known/vooks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vooks-well-known.yml
- group: other
  href: https://artifacts.apis.io/vooks/hosts/vooks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vooks-hosts.yml
- group: other
  href: https://artifacts.apis.io/vooks/vendors/vooks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vooks-vendors.yml
- group: build
  href: https://artifacts.apis.io/vooks/packages/vooks-packages.yml
  title: ''
  type: SDKs
  url: packages/vooks-packages.yml
- group: build
  href: https://artifacts.apis.io/vooks/packages/vooks-packages.yml
  title: ''
  type: Packages
  url: packages/vooks-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vooks.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://help.vooks.com/support/home
- group: start
  title: ''
  type: SignUp
  url: https://signup.vooks.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vooks.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vooks.com/plans/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vooks
- group: company
  title: ''
  type: Blog
  url: https://www.vooks.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.vooks.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.vooks.com/developers
- group: auth
  href: https://artifacts.apis.io/vooks/scopes/vooks-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vooks-scopes.yml
- group: auth
  href: https://artifacts.apis.io/vooks/security/vooks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vooks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vooks.com
created: '2026-12-24'
description: Vooks provides an ad‑free streaming platform that offers a digital library of animated storybooks, audiobooks, eBooks, creator tools and printable activities. The service is aimed at children under nine, families and educators who want safe, read‑along content that combines animation, narration and highlighted text. Subscriptions grant unlimited access on iOS and Android devices, with offline download capability.
image: https://media.vooks.com/wp-content/uploads/2026/06/unnamed.png
jsonld:
- class_count: 19
  name: Vooks Context
  property_count: 67
  slug: vooks-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.vooks.com.
  name: Vooks MCP Server
  slug: vooks-mcp-yml
modified: '2026-12-24'
name: Vooks
nav: Providers
network: true
overview: 'Vooks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Bulk API, Catalog API, Pricing API, and 1 more. Tagged areas include Company.


  The Vooks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vooks'' developer surface includes authentication, support, signup flow, pricing, engineering blog, documentation, API reference, and 25 more developer resources.'
plans:
- name: Vooks Plans Pricing
  plan_count: 2
  slug: vooks-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 118
  extends:
  - spectral:oas
  name: Vooks API Rules
  rule_count: 77
  severity_counts:
    error: 71
    hint: 0
    info: 3
    warn: 3
  slug: vooks-rules
scopes:
- name: Vooks Scopes
  scope_count: 3
  slug: vooks-scopes
  summary_line: 3 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 44.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.8
  coverage:
    artifact_dirs: 24
    catalog_earned: 51.8
    catalog_earned_first_party: 8.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 55.8
    developer_ergonomics: 43.6
    discoverability: 68.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vooks Authentication
  slug: vooks-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vooks Domain Security
  slug: vooks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: vooks-bulk-catalog-export
  slug: vooks-bulk-catalog-export
  url: https://artifacts.apis.io/vooks/skills/vooks-bulk-catalog-export.md
slug: vooks
tags:
- Company
website: https://vooks.com
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Vori Agentic Access
  operation_count: 9
  slug: vori-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.vori.com
  baseurl_source: declared
  description: The Store products API from Vori — 7 operation(s) for store products.
  name: Vori Store products API
  slug: vori-store-products-api
artifact_total: 8
collections:
- collection_type: open
  name: Vori Store products API
  slug: open-vori-store-products-api
common:
- group: other
  href: https://artifacts.apis.io/vori/capabilities/vori-capability-edges.yml
  title: Vori Business Capability Map
  type: CapabilityMap
  url: capabilities/vori-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.vori.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.vori.com/
- group: docs
  title: ''
  type: APIReference
  url: https://help.vori.com/api-reference/store-products/list-store-products
- group: start
  title: ''
  type: GettingStarted
  url: https://help.vori.com/api/introduction
- group: operate
  title: ''
  type: Support
  url: https://help.vori.com/
- group: company
  title: ''
  type: Blog
  url: https://www.vori.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voriteam
- group: start
  title: ''
  type: Login
  url: https://app.vori.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vori.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vori.com/privacy
- group: auth
  href: https://artifacts.apis.io/vori/authentication/vori-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vori-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vori/security/vori-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vori-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vori/agentic-access/vori-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vori-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/vori/packages/vori-packages.yml
  title: ''
  type: Packages
  url: packages/vori-packages.yml
- group: agent
  href: https://artifacts.apis.io/vori/mcp/vori-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/vori-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vori/llms/vori-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vori-llms.txt
- group: other
  href: https://artifacts.apis.io/vori/overlays/vori-store-products-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vori-store-products-overlay.yaml
- group: design
  href: https://artifacts.apis.io/vori/conformance/vori-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vori-conformance.yml
- group: design
  href: https://artifacts.apis.io/vori/errors/vori-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vori-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vori/lifecycle/vori-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vori-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vori/conventions/vori-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vori-conventions.yml
- group: design
  href: https://artifacts.apis.io/vori/data-model/vori-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vori-data-model.yml
- group: agent
  href: https://artifacts.apis.io/vori/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/vori/terms/vori-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vori-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vori/privacy/vori-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vori-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vori/eligibility/vori-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vori-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vori/data-license/vori-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vori-data-license.yml
created: '2026-07-17'
description: Vori is a connected point-of-sale and operations platform built exclusively for independent grocery stores, unifying checkout, payments (EBT, eWIC, contactless, gift cards), loyalty and SMS marketing, ordering, receiving, invoice processing, inventory, pricing automation, and reporting in one system. The Vori REST API at api.vori.com lets grocers and their integrations read and manage store catalog data — store products, pricing rules, product history, and search — using bearer-token authentication.
image: https://cdn.prod.website-files.com/696a48a7323254ea5a7ab884/696a48a7323254ea5a7ab8c0_logo.png
layout: provider
modified: '2026-07-21'
name: Vori
nav: Providers
network: true
overview: 'Vori publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Store products API. Tagged areas include Company, Application, Grocery, Point-of-Sale, and Retail.


  The Vori catalog on APIs.io includes 1 Spectral governance ruleset.


  Vori''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 22 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Vori API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: vori-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.98
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 52.1
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vori/vori-2026-09-02T170242.png
security:
- kind: authentication
  name: Vori Authentication
  slug: vori-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vori Domain Security
  slug: vori-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Search and audit Vori product changes
  slug: vori-audit-product-changes
  url: https://artifacts.apis.io/vori/skills/vori-audit-product-changes.md
- name: Manage Vori store products
  slug: vori-manage-store-products
  url: https://artifacts.apis.io/vori/skills/vori-manage-store-products.md
slug: vori
tags:
- Company
- Application
- Grocery
- Point-of-Sale
- Retail
- Inventory
- Payments
- Commerce
website: https://www.vori.com
---

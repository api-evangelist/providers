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
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 52.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MerchantFlow Agentic Access
  operation_count: 12
  slug: merchantflow-ai-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://merchantflow.ai/api/v1
  baseurl_source: declared
  description: The Metrics API from MerchantFlow — 4 operation(s) for metrics.
  name: MerchantFlow Metrics API
  slug: merchantflow-ai-metrics-api
- baseURL: https://merchantflow.ai/api/v1
  baseurl_source: declared
  description: The Orders API from MerchantFlow — 2 operation(s) for orders.
  name: MerchantFlow Orders API
  slug: merchantflow-ai-orders-api
- baseURL: https://merchantflow.ai/api/v1
  baseurl_source: declared
  description: The Products API from MerchantFlow — 2 operation(s) for products.
  name: MerchantFlow Products API
  slug: merchantflow-ai-products-api
- baseURL: https://merchantflow.ai/api/v1
  baseurl_source: declared
  description: The Profitability API from MerchantFlow — 2 operation(s) for profitability.
  name: MerchantFlow Profitability API
  slug: merchantflow-ai-profitability-api
- baseURL: https://merchantflow.ai/api/v1
  baseurl_source: declared
  description: The Store API from MerchantFlow — 2 operation(s) for store.
  name: MerchantFlow Store API
  slug: merchantflow-ai-store-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/merchantflow-ai/capabilities/merchantflow-ai-capability-edges.yml
  title: MerchantFlow Business Capability Map
  type: CapabilityMap
  url: capabilities/merchantflow-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/merchantflow-ai/agentic-access/merchantflow-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/merchantflow-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/merchantflow-ai/plans/merchantflow-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/merchantflow-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/merchantflow-ai/rules/merchantflow-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/merchantflow-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/merchantflow-ai/json-ld/merchantflow-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/merchantflow-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/merchantflow-ai/vocabulary/merchantflow-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/merchantflow-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/merchantflow-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/merchantflow-ai/data-model/merchantflow-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/merchantflow-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/merchantflow-ai/errors/merchantflow-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/merchantflow-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/merchantflow-ai/conformance/merchantflow-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/merchantflow-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/merchantflow-ai/llms/merchantflow-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/merchantflow-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/merchantflow-ai/well-known/merchantflow-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/merchantflow-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/merchantflow-ai/hosts/merchantflow-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/merchantflow-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/merchantflow-ai/vendors/merchantflow-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/merchantflow-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://merchantflow.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://merchantflow.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://merchantflow.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://merchantflow.ai/login
- group: company
  title: ''
  type: Blog
  url: https://merchantflow.ai/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.merchantflow.ai/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.merchantflow.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.merchantflow.ai\\\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.merchantflow.ai/docs/integrations/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MerchantFlow
- group: auth
  href: https://artifacts.apis.io/merchantflow-ai/scopes/merchantflow-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/merchantflow-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/merchantflow-ai/authentication/merchantflow-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/merchantflow-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/merchantflow-ai/security/merchantflow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merchantflow-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://merchantflow.ai/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/merchantflow/merchantflow-claude-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://merchantflow.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://dev.merchantflow.ai/.well-known/agent-skills/index.json
created: '2026-11-18'
description: MerchantFlow provides a real‑time profit dashboard for ecommerce merchants, integrating with Shopify, WooCommerce, and major advertising platforms. The SaaS platform aggregates sales, cost‑of‑goods‑sold, ad spend, and other financial data to deliver product‑level profitability analytics, automated data sync, and actionable insights. It supports AI assistants like Claude, ChatGPT, and Muse via MCP, and offers a free trial with enterprise‑grade valuation tools.
json_schemas:
- name: Account
  property_count: 4
  slug: merchantflow-ai-account
- name: MerMetric
  property_count: 5
  slug: merchantflow-ai-mer-metric
- name: Meta
  property_count: 8
  slug: merchantflow-ai-meta
- name: Order
  property_count: 22
  slug: merchantflow-ai-order
- name: ProfitabilityDay
  property_count: 24
  slug: merchantflow-ai-profitability-day
- name: ProfitabilitySummary
  property_count: 5
  slug: merchantflow-ai-profitability-summary
jsonld:
- class_count: 20
  name: Merchantflow Ai Context
  property_count: 117
  slug: merchantflow-ai-context
layout: provider
modified: '2026-11-18'
name: MerchantFlow
nav: Providers
network: true
overview: 'MerchantFlow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Metrics API, Orders API, Products API, and 2 more. Tagged areas include E-Commerce, Analytics, Software-as-a-Service, Profitability, and Shopify.


  The MerchantFlow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MerchantFlow''s developer surface includes pricing, engineering blog, getting-started guide, documentation, API reference, authentication, and 25 more developer resources.'
plans:
- name: MerchantFlow Plans Pricing
  plan_count: 4
  slug: merchantflow-ai-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: MerchantFlow API Rules
  rule_count: 65
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 1
  slug: merchantflow-ai-rules
scopes:
- name: MerchantFlow Scopes
  scope_count: 9
  slug: merchantflow-ai-scopes
  summary_line: 9 scopes · authorizationCode
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 52.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.24
  coverage:
    artifact_dirs: 26
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.4
    developer_ergonomics: 52.8
    discoverability: 80.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/merchantflow-ai/merchantflow-ai-2026-12-08T230808.png
security:
- kind: authentication
  name: MerchantFlow Authentication
  slug: merchantflow-ai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: MerchantFlow Domain Security
  slug: merchantflow-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: account
  slug: merchantflow-ai-account
  url: https://artifacts.apis.io/merchantflow-ai/skills/merchantflow-ai-account.md
slug: merchantflow-ai
tags:
- E-Commerce
- Analytics
- Software-as-a-Service
- Profitability
- Shopify
- WooCommerce
website: https://merchantflow.ai/
---

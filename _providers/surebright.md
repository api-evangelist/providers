---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: SureBright Agentic Access
  operation_count: 9
  slug: surebright-agentic-access
  summary_line: 9 operations · 4 acting
api_count: 1
apis:
- description: Hosted MCP server (beta) that lets Store Owners and Store Admins connect Claude or another MCP client with OAuth sign-in to their SureBright Merchant Portal account to look up sales, invoices, product
  name: SureBright Merchant admin MCP server
  slug: surebright-merchant-admin-mcp
- baseURL: https://api.surebright.com
  baseurl_source: declared
  description: The order API from SureBright, for order.
  name: SureBright Order API
  slug: surebright-order-api
- baseURL: https://api.surebright.com
  baseurl_source: declared
  description: The orders API from SureBright, for orders.
  name: SureBright Orders API
  slug: surebright-orders-api
- baseURL: https://api.surebright.com
  baseurl_source: declared
  description: The quotes API from SureBright, for quotes.
  name: SureBright Quotes API
  slug: surebright-quotes-api
- baseURL: https://api.surebright.com
  baseurl_source: declared
  description: The storeCategory API from SureBright, for storecategory.
  name: SureBright Store Category API
  slug: surebright-storecategory-api
artifact_total: 16
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.surebright.com`**
- group: agent
  href: https://artifacts.apis.io/surebright/agentic-access/surebright-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/surebright-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/surebright/rate-limits/surebright-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/surebright-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/surebright/plans/surebright-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/surebright-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/surebright/rules/surebright-rules.yml
  title: ''
  type: Spectral
  url: rules/surebright-rules.yml
- group: design
  href: https://artifacts.apis.io/surebright/vocabulary/surebright-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/surebright-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/surebright/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/surebright/components/surebright-components.yml
  title: ''
  type: Components
  url: components/surebright-components.yml
- group: operate
  href: https://artifacts.apis.io/surebright/changelog/surebright-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/surebright-changelog.yml
- group: design
  href: https://artifacts.apis.io/surebright/conventions/surebright-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/surebright-conventions.yml
- group: design
  href: https://artifacts.apis.io/surebright/conventions/surebright-conventions.yml
  title: ''
  type: Conventions
  url: conventions/surebright-conventions.yml
- group: start
  href: https://artifacts.apis.io/surebright/sandbox/surebright-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/surebright-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.surebright.com/ai-agents/merchant-connector.md
- group: auth
  href: https://artifacts.apis.io/surebright/security/surebright-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/surebright-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/surebright/scopes/surebright-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/surebright-scopes.yml
- group: design
  href: https://artifacts.apis.io/surebright/lifecycle/surebright-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/surebright-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/surebright/errors/surebright-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/surebright-problem-types.yml
- group: design
  href: https://artifacts.apis.io/surebright/conformance/surebright-conformance.yml
  title: ''
  type: Conformance
  url: conformance/surebright-conformance.yml
- group: agent
  href: https://artifacts.apis.io/surebright/llms/surebright-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/surebright-llms.txt
- group: build
  href: https://artifacts.apis.io/surebright/mcp/surebright-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/surebright-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/surebright/mcp/surebright-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/surebright-mcp.yml
- group: agent
  href: https://artifacts.apis.io/surebright/well-known/surebright-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/surebright-well-known.yml
- group: other
  href: https://artifacts.apis.io/surebright/hosts/surebright-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/surebright-hosts.yml
- group: build
  href: https://artifacts.apis.io/surebright/integrations/surebright-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/surebright-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/surebright/vendors/surebright-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/surebright-vendors.yml
- group: build
  href: https://artifacts.apis.io/surebright/packages/surebright-packages.yml
  title: ''
  type: SDKs
  url: packages/surebright-packages.yml
- group: build
  href: https://artifacts.apis.io/surebright/packages/surebright-packages.yml
  title: ''
  type: Packages
  url: packages/surebright-packages.yml
- group: auth
  href: https://artifacts.apis.io/surebright/authentication/surebright-authentication.yml
  title: ''
  type: Authentication
  url: authentication/surebright-authentication.yml
- group: auth
  href: https://artifacts.apis.io/surebright/security/surebright-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surebright-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.surebright.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.surebright.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.surebright.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.surebright.com/api-reference/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.surebright.com/help/whats-new
- group: commercial
  title: ''
  type: Pricing
  url: https://www.surebright.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.surebright.com/blogs
- group: company
  title: ''
  type: Newsroom
  url: https://www.surebright.com/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.surebright.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.surebright.com/termsofservice
- group: operate
  title: ''
  type: Support
  url: https://www.surebright.com/contactus
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.surebright.com/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.surebright.com/privacy-policy
created: '2026-12-23'
description: 'SureBright is a Y Combinator-backed product protection company that adds extended warranties, accidental protection, whole system warranties and shipping protection to a merchant''s online checkout and point of sale, and runs the program for the merchant: offers, contracts, customer claims and billing. Developers use the SureBright REST API to look up store categories, quote protection plans and create, update and cancel plan contracts from a custom storefront or back office, and merchants can connect Claude to their Merchant Portal through a hosted MCP server.'
image: https://www.surebright.com/favicon.ico
layout: provider
mcp_servers:
- description: Hosted MCP server for Store Owners and Store Admins that connects Claude or any MCP client with OAuth sign-in to a store's SureBright Merchant Portal account. Reads sales, analytics, invoices, product
  name: SureBright Merchant admin MCP server
  slug: surebright-merchant-admin-mcp-server
modified: '2026-12-24'
name: SureBright
nav: Providers
network: true
overview: 'SureBright publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Order API, Orders API, Quotes API, and 2 more. Tagged areas include Warranty, Product Protection, Extended Warranty, Shipping Protection, and E-Commerce.


  The SureBright catalog on APIs.io includes 1 Spectral governance ruleset.


  SureBright''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 35 more developer resources.'
plans:
- name: SureBright Plans Pricing
  plan_count: 1
  slug: surebright-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: SureBright Rate Limits
  slug: surebright-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: SureBright API Rules
  rule_count: 50
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 2
  slug: surebright-rules
scopes:
- name: SureBright Scopes
  scope_count: 3
  slug: surebright-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 58.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.43
      facet: regulatory
      mean: 16.6
      score: 39.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 54.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.36
  coverage:
    artifact_dirs: 26
    catalog_earned: 58.8
    catalog_earned_first_party: 16.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 59.6
    developer_ergonomics: 71.5
    discoverability: 86.7
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 39.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: SureBright Authentication
  slug: surebright-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SureBright Domain Security
  slug: surebright-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SureBright Vulnerability Disclosure
  slug: surebright-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: surebright-cancel-warranty
  slug: surebright-cancel-warranty
  url: https://artifacts.apis.io/surebright/skills/surebright-cancel-warranty.md
- name: surebright-create-update-warranty
  slug: surebright-create-update-warranty
  url: https://artifacts.apis.io/surebright/skills/surebright-create-update-warranty.md
slug: surebright
tags:
- Warranty
- Product Protection
- Extended Warranty
- Shipping Protection
- E-Commerce
- Point-of-Sale
- Insurance
- MCP
website: https://www.surebright.com/
---

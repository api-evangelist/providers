---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: NetLicensing Agentic Access
  operation_count: 58
  slug: netlicensing-io-agentic-access
  summary_line: 58 operations · 29 acting
api_count: 1
apis:
- description: Official open-source Model Context Protocol server for NetLicensing that wraps the REST API as MCP tools plus audit prompts. Runs locally over stdio (uvx, pip or Docker) or self-hosted over Streamable
  name: NetLicensing MCP Server
  slug: netlicensing-mcp-server
- baseURL: https://go.netlicensing.io/core/v2/rest
  baseurl_source: declared
  description: Bundles group several license templates so they can be sold and issued together.
  name: NetLicensing Bundle API
  slug: netlicensing-io-bundle-api
- baseURL: https://go.netlicensing.io/core/v2/rest
  baseurl_source: declared
  description: Licenses are issued to a licensee from a license template.
  name: NetLicensing License API
  slug: netlicensing-io-license-api
- baseURL: https://go.netlicensing.io/core/v2/rest
  baseurl_source: declared
  description: Licensees are your customers' installations or users. Includes license validation and transfer.
  name: NetLicensing Licensee API
  slug: netlicensing-io-licensee-api
- baseURL: https://go.netlicensing.io/core/v2/rest
  baseurl_source: declared
  description: License templates define what a license grants (type, price, currency) within a product module.
  name: NetLicensing License Template API
  slug: netlicensing-io-licensetemplate-api
- baseURL: https://go.netlicensing.io/core/v2/rest
  baseurl_source: declared
  description: Extra operations offered by specific licensing models.
  name: NetLicensing Licensing Model API
  slug: netlicensing-io-licensingmodel-api
- baseURL: https://go.netlicensing.io/core/v2/rest
  baseurl_source: declared
  description: Notifications send webhooks to your endpoint when selected events happen.
  name: NetLicensing Notification API
  slug: netlicensing-io-notification-api
- baseURL: https://go.netlicensing.io/core/v2/rest
  baseurl_source: declared
  description: Products are the top-level entities that hold your product modules, licensees and discounts.
  name: NetLicensing Product API
  slug: netlicensing-io-product-api
- baseURL: https://go.netlicensing.io/core/v2/rest
  baseurl_source: declared
  description: Product modules are the licensable parts of a product. Each module uses one licensing model.
  name: NetLicensing Product Module API
  slug: netlicensing-io-productmodule-api
- baseURL: https://go.netlicensing.io/core/v2/rest
  baseurl_source: declared
  description: Chart data for usage and revenue reports.
  name: NetLicensing Reporting API
  slug: netlicensing-io-reporting-api
- baseURL: https://go.netlicensing.io/core/v2/rest
  baseurl_source: declared
  description: Tokens grant temporary or API-key access, and create shop links for licensees.
  name: NetLicensing Token API
  slug: netlicensing-io-token-api
- baseURL: https://go.netlicensing.io/core/v2/rest
  baseurl_source: declared
  description: Transactions record purchases and automatic license changes.
  name: NetLicensing Transaction API
  slug: netlicensing-io-transaction-api
- baseURL: https://go.netlicensing.io/core/v2/rest
  baseurl_source: declared
  description: Reference data such as licensing models, license types, countries and currencies.
  name: NetLicensing Utility API
  slug: netlicensing-io-utility-api
- baseURL: https://go.netlicensing.io/core/v2/rest
  baseurl_source: declared
  description: Payment methods available in the NetLicensing shop.
  name: NetLicensing Payment Method API
  slug: netlicensing-io-payment-method-api
artifact_total: 34
asyncapis:
- description: ''
  name: Netlicensing Io Webhooks
  slug: netlicensing-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/netlicensing-io/asyncapi/netlicensing-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/netlicensing-io-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/netlicensing-io/agentic-access/netlicensing-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/netlicensing-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/netlicensing-io/rate-limits/netlicensing-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/netlicensing-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/netlicensing-io/plans/netlicensing-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netlicensing-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/netlicensing-io/rules/netlicensing-io-rules.yml
  title: ''
  type: Spectral
  url: rules/netlicensing-io-rules.yml
- group: design
  href: https://artifacts.apis.io/netlicensing-io/json-ld/netlicensing-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/netlicensing-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/netlicensing-io/vocabulary/netlicensing-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/netlicensing-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/netlicensing-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/netlicensing-io/data-model/netlicensing-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/netlicensing-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/netlicensing-io/changelog/netlicensing-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/netlicensing-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/netlicensing-io/conventions/netlicensing-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/netlicensing-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/netlicensing-io/sandbox/netlicensing-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/netlicensing-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/netlicensing-io/security/netlicensing-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/netlicensing-io-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://netlicensing.io/trust/#vulnerabilities
- group: design
  href: https://artifacts.apis.io/netlicensing-io/lifecycle/netlicensing-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/netlicensing-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/netlicensing-io/errors/netlicensing-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/netlicensing-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/netlicensing-io/conformance/netlicensing-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/netlicensing-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/netlicensing-io/llms/netlicensing-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/netlicensing-io-llms.txt
- group: build
  href: https://artifacts.apis.io/netlicensing-io/mcp/netlicensing-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/netlicensing-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/netlicensing-io/mcp/netlicensing-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/netlicensing-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/netlicensing-io/well-known/netlicensing-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/netlicensing-io-security.txt
- group: agent
  href: https://artifacts.apis.io/netlicensing-io/well-known/netlicensing-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netlicensing-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/netlicensing-io/hosts/netlicensing-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/netlicensing-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/netlicensing-io/integrations/netlicensing-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/netlicensing-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/netlicensing-io/vendors/netlicensing-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/netlicensing-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/netlicensing-io/packages/netlicensing-io-packages.yml
  title: ''
  type: Packages
  url: packages/netlicensing-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/netlicensing-io/authentication/netlicensing-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/netlicensing-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://netlicensing.io/
- group: docs
  title: ''
  type: Documentation
  url: https://netlicensing.io/documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://netlicensing.io/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://netlicensing.io/wiki/restful-api
- group: company
  title: ''
  type: Blog
  url: https://netlicensing.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://netlicensing.io/wiki/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Labs64/
- group: start
  title: ''
  type: Login
  url: https://ui.netlicensing.io
- group: start
  title: ''
  type: SignUp
  url: https://ui.netlicensing.io/#/register
- group: commercial
  title: ''
  type: Pricing
  url: https://netlicensing.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://netlicensing.io/wiki/privacy-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.labs64.com/legal/terms-of-service/netlicensing/
- group: operate
  title: ''
  type: Support
  url: https://netlicensing.io/contact/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.netlicensing.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://netlicensing.io/trust/
- group: build
  title: ''
  type: SDKs
  url: https://netlicensing.io/wiki/client-libraries
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/netlicensing/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCFKYN9Rh79JN8QlYt03ZrsA
- group: other
  title: ''
  type: X
  url: https://x.com/netlicensing
- group: auth
  href: https://artifacts.apis.io/netlicensing-io/security/netlicensing-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/netlicensing-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/netlicensing-io/security/netlicensing-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netlicensing-io-domain-security.yml
created: '2026-12-25'
description: NetLicensing is a cloud licensing-as-a-service platform from Labs64 GmbH (Germany) that lets software and device vendors define products, modules and license templates, manage licensees (customers), issue and validate licenses across licensing models such as Try & Buy, Subscription, Floating, Node-Locked, Quota, Pay-per-Use and Pricing Table, sell through the NetLicensing Shop, and receive webhook notifications. It exposes a RESTful API (XML or JSON) described by a published OpenAPI 3.1 document, official open-source client libraries, and an official MCP server that turns the REST API into agent tools. Deployment is available as shared cloud, managed environments or self-hosted enterprise.
image: https://netlicensing.io/img/netlicensing-twittercard.png
json_schemas:
- name: LicenseForm
  property_count: 15
  slug: netlicensing-io-license-form
- name: LicenseTemplateForm
  property_count: 22
  slug: netlicensing-io-license-template-form
- name: ProductForm
  property_count: 10
  slug: netlicensing-io-product-form
- name: ProductModuleForm
  property_count: 9
  slug: netlicensing-io-product-module-form
- name: TokenForm
  property_count: 16
  slug: netlicensing-io-token-form
- name: ValidationForm
  property_count: 12
  slug: netlicensing-io-validation-form
jsonld:
- class_count: 17
  name: Netlicensing Io Context
  property_count: 24
  slug: netlicensing-io-context
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 62 tools listed.
  name: NetLicensing MCP Server
  slug: netlicensing-mcp-server
modified: '2026-12-25'
name: NetLicensing
nav: Providers
network: true
overview: 'NetLicensing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Bundle API, License API, Licensee API, and 11 more. Tagged areas include Company, Software Licensing, Licensing as a Service, Entitlements, and Subscription.


  The NetLicensing catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  NetLicensing''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, API reference, engineering blog, and 41 more developer resources.'
plans:
- name: NetLicensing Plans Pricing
  plan_count: 4
  slug: netlicensing-io-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: NetLicensing Rate Limits
  slug: netlicensing-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: NetLicensing API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: netlicensing-io-rules
score:
  band: exemplar
  composite: 68.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.17
  coverage:
    artifact_dirs: 28
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 74.2
    developer_ergonomics: 62.2
    discoverability: 81.7
    operational_transparency: 78.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NetLicensing Authentication
  slug: netlicensing-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: NetLicensing Domain Security
  slug: netlicensing-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: NetLicensing Vulnerability Disclosure
  slug: netlicensing-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: NetLicensing Trust Center
  slug: netlicensing-io-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: netlicensing-provision-customer
  slug: netlicensing-io-provision-customer
  url: https://artifacts.apis.io/netlicensing-io/skills/netlicensing-io-provision-customer.md
- name: netlicensing-shop-checkout
  slug: netlicensing-io-shop-checkout
  url: https://artifacts.apis.io/netlicensing-io/skills/netlicensing-io-shop-checkout.md
- name: netlicensing-validate-licensee
  slug: netlicensing-io-validate-licensee
  url: https://artifacts.apis.io/netlicensing-io/skills/netlicensing-io-validate-licensee.md
slug: netlicensing-io
tags:
- Company
- Software Licensing
- Licensing as a Service
- Entitlements
- Subscription
- Monetization
- MCP
- Software-as-a-Service
website: https://netlicensing.io/
---

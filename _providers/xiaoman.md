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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 71
  human_in_the_loop: 0
  name: Xiaoman (OKKI) Agentic Access
  operation_count: 172
  slug: xiaoman-agentic-access
  summary_line: 172 operations · 71 acting
api_count: 1
apis:
- baseURL: https://go.okki.ai
  baseurl_source: declared
  description: The Companies API from OKKI Go (go.okki.ai) — 4 operations for B2B company search, unlock, profile and decision-maker email retrieval.
  name: OKKI Go Companies API
  phrasing_intents:
  - id: searchCompaniesAdvanced
    intent: Search companies by industry, product or type
    question: How do I find B2B companies in a given industry with a particular product?
  - id: unlockCompany
    intent: Resolve a company domain to a company hash ID
    question: How do I turn a company domain into a companyHashId for profile lookups?
  - id: getCompanyProfile
    intent: Get the profile of an unlocked company
    question: What firmographics and trade data come back for a company profile?
  - id: getCompanyProfileEmails
    intent: Get contact emails for an unlocked company
    question: How do I get the contact emails of a company I already unlocked?
  phrasing_ops: 4
  slug: xiaoman-companies-api
- baseURL: https://go.okki.ai
  baseurl_source: declared
  description: The Contacts API from OKKI Go (go.okki.ai) — 1 retired operation (POST /api/v1/contacts/search returns 410 Gone; use company unlock + profileEmails).
  name: OKKI Go Contacts API
  phrasing_intents:
  - id: searchContacts
    intent: Search contacts (retired)
    question: Is the old contact search endpoint still available?
  phrasing_ops: 1
  slug: xiaoman-contacts-api
- baseURL: https://go.okki.ai
  baseurl_source: declared
  description: The Credits API from OKKI Go (go.okki.ai) — 1 operation returning remaining company-search points and EDM email quota.
  name: OKKI Go Credits API
  phrasing_intents:
  - id: getCreditBalance
    intent: Check my search credit balance
    question: How many search credits and email credits do I have left?
  phrasing_ops: 1
  slug: xiaoman-credits-api
- baseURL: https://api-sandbox.xiaoman.cn
  baseurl_source: declared
  description: The 产品 (products and general CRM) module of the Xiaoman OKKI CRM Open API — 113 operations across products, customers, leads, opportunities, orders, quotations, payments, suppliers, inventory, users a
  name: Xiaoman (OKKI CRM) 产品 API
  slug: xiaoman-default-api
- baseURL: https://go.okki.ai
  baseurl_source: declared
  description: The Emails API from OKKI Go (go.okki.ai) — 6 operations for batch and personalized cold-outreach email sending and per-mail delivery tracking.
  name: OKKI Go Emails API
  phrasing_intents:
  - id: sendBatchEmails
    intent: Send one template to many recipients
    question: How do I send the same email template to a whole list of prospects at once?
  - id: sendPersonalizedEmails
    intent: Send each recipient a unique email
    question: Can I send each prospect their own personalized email body?
  - id: listEmailTasks
    intent: List email outreach tasks
    question: Which email tasks have I sent out?
  - id: getEmailTask
    intent: Get an email task's delivery status
    question: Did each email in my task get delivered?
  - id: listEmailMails
    intent: List sent mail records across tasks
    question: Which individual emails went out across my tasks?
  - id: getEmailMail
    intent: Get one sent email's body and delivery state
    question: What did a specific sent email actually say?
  phrasing_ops: 6
  slug: xiaoman-emails-api
- baseURL: https://api-sandbox.xiaoman.cn
  baseurl_source: declared
  description: The s7.1 release group of the Xiaoman OKKI CRM Open API — 35 operations covering customer detail/field dictionaries, follow-up trails, inventory, capital accounts and reporting.
  name: Xiaoman (OKKI CRM) s7.1 API
  phrasing_intents:
  - id: getV1CompanyInfo
    intent: Get a customer's details
    question: How do I look up a customer's details by company ID?
  - id: getV1DynamicTrailList
    intent: List follow-up activities
    question: What follow-up activities have been logged for a customer?
  - id: getV1CompanyFields
    intent: Get the customer data dictionary
    question: What field types are available for customers?
  - id: postV1CompanyPushCompanyAndCustomers
    intent: Create or edit a customer with contacts
    question: How do I add a new company and its contacts?
  - id: postV1CompanyRemoveCompanyAndCustomers
    intent: Delete a customer (only public pool)
    question: Can I delete a customer from the public pool?
  - id: getV1CompanyFieldsSelector
    intent: List values for customer fields
    question: What values can I pick for a customer's stage or group?
  - id: getV1OpportunityList
    intent: List opportunities
    question: What opportunities have been created recently?
  - id: getV1OpportunityFields
    intent: Get the opportunity data dictionary
    question: What field types are available for opportunities?
  phrasing_ops: 35
  slug: xiaoman-s7-1-api
- baseURL: https://go.okki.ai
  baseurl_source: declared
  description: The Dev Ops API from Xiaoman (OKKI) — 6 operation(s) for dev ops.
  name: Xiaoman (OKKI) Dev Ops API
  phrasing_intents:
  - id: postV1DingtalkWebhook
    intent: Send a DingTalk webhook
    question: How do I send a DingTalk webhook from my CI?
  - id: getV1TapdWebhook
    intent: Get the TAPD webhook
    question: What does the TAPD webhook return?
  - id: getApiInternalSobotGetsobottoken
    intent: Get a智齿 chatbot token
    question: How do I get a智齿 chatbot token for internal use?
  - id: getApiInternalSobotRefreshsobottoken
    intent: Refresh a智齿 chatbot token
    question: How do I refresh a智齿 chatbot token?
  - id: postApiInternalPrometheusCisaveappversion
    intent: Save an app version to Prometheus
    question: How do I record a new app version for Prometheus?
  - id: postApiDingtalkwriteDeletedingtalkmember
    intent: Delete a DingTalk user
    question: How do I remove a DingTalk user from the account?
  phrasing_ops: 6
  slug: xiaoman-dev-ops-api
artifact_total: 32
asyncapis:
- description: ''
  name: Xiaoman Crm Webhooks
  slug: xiaoman-crm-webhooks
collections:
- collection_type: postman
  name: OKKI Go Companies API
  slug: postman-xiaoman-companies-api
- collection_type: postman
  name: OKKI Go Companies Contacts API
  slug: postman-xiaoman-contacts-api
- collection_type: postman
  name: OKKI Go Companies Credits API
  slug: postman-xiaoman-credits-api
- collection_type: postman
  name: OKKI Go Companies 产品 API
  slug: postman-xiaoman-default-api
- collection_type: postman
  name: OKKI Go Companies devops相关 API
  slug: postman-xiaoman-devops-api
- collection_type: postman
  name: OKKI Go Companies Emails API
  slug: postman-xiaoman-emails-api
- collection_type: postman
  name: OKKI Go Companies s7.1 API
  slug: postman-xiaoman-s7-1-api
- collection_type: open
  name: OKKI Go Companies API
  slug: open-xiaoman-companies-api
- collection_type: open
  name: OKKI Go Contacts API
  slug: open-xiaoman-contacts-api
- collection_type: open
  name: OKKI Go Credits API
  slug: open-xiaoman-credits-api
- collection_type: open
  name: Xiaoman (OKKI CRM) 产品 API
  slug: open-xiaoman-default-api
- collection_type: open
  name: Xiaoman (OKKI CRM) devops相关 API
  slug: open-xiaoman-devops-api
- collection_type: open
  name: OKKI Go Emails API
  slug: open-xiaoman-emails-api
- collection_type: open
  name: Xiaoman (OKKI CRM) s7.1 API
  slug: open-xiaoman-s7-1-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/xiaoman-okki/overview
- group: agent
  href: https://artifacts.apis.io/xiaoman/agentic-access/xiaoman-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xiaoman-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xiaoman/security/xiaoman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xiaoman-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xiaoman.cn
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open.xiaoman.cn
- group: docs
  title: ''
  type: Documentation
  url: https://open.xiaoman.cn
- group: docs
  title: ''
  type: APIReference
  url: https://open.xiaoman.cn
- group: start
  title: ''
  type: GettingStarted
  url: https://open.xiaoman.cn/doc-338269
- group: operate
  title: ''
  type: Support
  url: https://www.yuque.com/help.xiaoman
- group: company
  title: ''
  type: Blog
  url: https://www.xiaoman.cn/knowledge/
- group: start
  title: ''
  type: Login
  url: https://login.xiaoman.cn/login?system_id=v5client
- group: start
  title: ''
  type: SignUp
  url: https://www.xiaoman.cn/register.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xiaoman.cn/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xiaoman.cn/authorization.html
- group: commercial
  title: ''
  type: Pricing
  url: https://go.okki.ai/pricing
- group: auth
  href: https://artifacts.apis.io/xiaoman/authentication/xiaoman-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xiaoman-authentication.yml
- group: auth
  href: https://artifacts.apis.io/xiaoman/scopes/xiaoman-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/xiaoman-scopes.yml
- group: design
  href: https://artifacts.apis.io/xiaoman/conventions/xiaoman-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xiaoman-conventions.yml
- group: design
  href: https://artifacts.apis.io/xiaoman/errors/xiaoman-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xiaoman-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xiaoman/conformance/xiaoman-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xiaoman-conformance.yml
- group: design
  href: https://artifacts.apis.io/xiaoman/lifecycle/xiaoman-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xiaoman-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/xiaoman/rate-limits/xiaoman-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xiaoman-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xiaoman/plans/xiaoman-plans.yml
  title: ''
  type: Plans
  url: plans/xiaoman-plans.yml
- group: design
  href: https://artifacts.apis.io/xiaoman/asyncapi/xiaoman-crm-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xiaoman-crm-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/xiaoman/mcp/xiaoman-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/xiaoman-mcp.yml
- group: build
  href: https://artifacts.apis.io/xiaoman/packages/xiaoman-packages.yml
  title: ''
  type: Packages
  url: packages/xiaoman-packages.yml
- group: build
  href: https://artifacts.apis.io/xiaoman/packages/xiaoman-packages.yml
  title: ''
  type: SDKs
  url: packages/xiaoman-packages.yml
- group: build
  href: https://artifacts.apis.io/xiaoman/cli/xiaoman-cli.yml
  title: ''
  type: CLI
  url: cli/xiaoman-cli.yml
- group: agent
  href: https://artifacts.apis.io/xiaoman/llms/xiaoman-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xiaoman-llms.txt
- group: agent
  href: https://artifacts.apis.io/xiaoman/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/xiaoman/skills/okki-go/SKILL.md
  title: ''
  type: AgentSkill
  url: skills/okki-go/SKILL.md
- group: other
  href: https://artifacts.apis.io/xiaoman/overlays/xiaoman-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xiaoman-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/xiaoman/mcp/xiaoman-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/xiaoman-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/xiaoman/data-model/xiaoman-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xiaoman-data-model.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/okki-op
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/okki-op/okki-go
- group: commercial
  href: https://artifacts.apis.io/xiaoman/terms/xiaoman-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xiaoman-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xiaoman/privacy/xiaoman-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xiaoman-privacy-policy.yml
created: '2026-07-17'
description: Xiaoman Technology (小满科技, OKKI) is an AI-powered foreign-trade sales platform under Alibaba International Station, serving Chinese B2B exporters with the OKKI CRM, OKKI AiReach multi-channel customer acquisition, OKKI Shops site building, and OKKI Go, a B2B prospecting engine built for AI agents. The OKKI CRM Open API (open.xiaoman.cn) exposes 119 OAuth2 module-scoped operations across customers, leads, opportunities, products, sales and purchase orders, quotations, payments, suppliers, inventory, users, and Pro-plan webhook message-push subscriptions. The OKKI Go API (go.okki.ai) provides company search, contact unlock, and cold-email outreach, shipped with a provider-published Agent Skill on npm (@okki-global/okki-go) that installs into Claude Code, Cursor, and other agent runtimes. Originally surfaced as a Qiming portfolio company.
finops:
- has_sources: true
  method: derived
  name: Xiaoman (OKKI) Finops
  primary_unit: 500 points + 2,500 edm
  service_category: ''
  slug: xiaoman-finops
  template: false
image: https://www.xiaoman.cn/favicon.ico
layout: provider
modified: '2026-08-13'
name: Xiaoman (OKKI)
nav: Providers
network: true
overview: 'Xiaoman (OKKI) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including OKKI Go Companies API, OKKI Go Contacts API, OKKI Go Credits API, and 4 more. Tagged areas include Company, CRM, Foreign Trade, B2B, and Sales.


  The Xiaoman (OKKI) catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Xiaoman (OKKI)''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, pricing, and 31 more developer resources.'
plans:
- name: Xiaoman (OKKI) Plans
  plan_count: 5
  slug: xiaoman-plans
- name: Xiaoman (OKKI) Price Estimates
  plan_count: 0
  slug: xiaoman-price-estimates
random_paper: 29
rate_limits:
- limit_count: 3
  name: Xiaoman (OKKI) Rate Limits
  slug: xiaoman-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Xiaoman (OKKI) API Rules
  rule_count: 56
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 9
  slug: xiaoman-rules
scopes:
- name: Xiaoman (OKKI) Scopes
  scope_count: 12
  slug: xiaoman-scopes
  summary_line: 12 scopes · password/clientCredentials
score:
  band: strong
  composite: 55.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.27
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 32.2
    developer_ergonomics: 79.5
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 62.5
      total: 8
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xiaoman/xiaoman-2026-08-17T083013.png
security:
- kind: authentication
  name: Xiaoman (OKKI) Authentication
  slug: xiaoman-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Xiaoman (OKKI) Domain Security
  slug: xiaoman-domain-security
  summary_line: TLSv1.2
skill_count: 1
skills:
- name: okki-go
  slug: okki-go
slug: xiaoman
tags:
- Company
- CRM
- Foreign Trade
- B2B
- Sales
- Prospecting
- Email Marketing
- AI Agents
- China
- Alibaba
website: https://xiaoman.cn
---

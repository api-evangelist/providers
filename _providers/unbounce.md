---
access_model:
  confidence: high
  label: Published pricing, API access on request
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://unbounce.com/pricing/
  - https://developer.unbounce.com/getting_started/
  - plans/unbounce-plans-pricing.yml
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 68.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Unbounce Agentic Access
  operation_count: 21
  slug: unbounce-agentic-access
  summary_line: 21 operations
api_count: 1
apis:
- description: REST API for Unbounce providing programmatic access to accounts, sub-accounts, domains, pages, page groups, and leads. Authentication uses OAuth 2.0 Authorization Code flow with Bearer access tokens a
  name: Unbounce REST API
  slug: rest-api
- description: Official hosted Model Context Protocol server for Unbounce. Exposes 37 tools that create, edit, publish, A/B-test and report on Unbounce landing pages and variants directly from an AI assistant. Autho
  name: Unbounce MCP Server
  slug: mcp-server
- baseURL: https://api.unbounce.com
  baseurl_source: declared
  description: Account and sub-account resources
  name: Unbounce Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List the accounts I can access
    question: Which Unbounce accounts does my API key have access to?
  - id: getAccount
    intent: Get details of one account
    question: What details can I look up for a single top-level account?
  - id: listSubAccountsForAccount
    intent: List an account's sub-accounts
    question: How do I see all the sub-accounts (clients) under my account?
  - id: getSubAccount
    intent: Get details of one sub-account
    question: Can I look up a single sub-account by its ID?
  phrasing_ops: 4
  slug: unbounce-accounts-api
- baseURL: https://api.unbounce.com
  baseurl_source: declared
  description: Domains attached to sub-accounts
  name: Unbounce Domains API
  phrasing_intents:
  - id: listDomainsForSubAccount
    intent: List a sub-account's domains
    question: Which custom domains are set up in a sub-account?
  - id: getDomain
    intent: Get details of one domain
    question: Can I look up a single custom domain by its ID?
  phrasing_ops: 2
  slug: unbounce-domains-api
- baseURL: https://api.unbounce.com
  baseurl_source: declared
  description: Lead submissions captured by pages
  name: Unbounce Leads API
  phrasing_intents:
  - id: listLeadsForPage
    intent: List the leads captured by a page
    question: How do I pull all the form submissions a landing page has collected?
  - id: getLeadForPage
    intent: Get one lead from a specific page
    question: Can I fetch a single lead scoped to the landing page it came from?
  - id: listLeadDeletionRequests
    intent: List lead deletion requests for a page
    question: How do I see which lead deletion requests have been made for a page?
  - id: getLeadDeletionRequest
    intent: Check one lead deletion request
    question: Has a particular lead deletion request finished processing?
  - id: getLead
    intent: Get a lead by its ID
    question: Can I look up a lead by its ID alone, without knowing which page it came from?
  phrasing_ops: 5
  slug: unbounce-leads-api
- baseURL: https://api.unbounce.com
  baseurl_source: declared
  description: API meta-information
  name: Unbounce Meta API
  phrasing_intents:
  - id: getApiMeta
    intent: Get API meta-information
    question: What version and top-level links does the Unbounce API root return?
  phrasing_ops: 1
  slug: unbounce-meta-api
- baseURL: https://api.unbounce.com
  baseurl_source: declared
  description: Logical page groupings
  name: Unbounce PageGroups API
  phrasing_intents:
  - id: listPageGroupsForSubAccount
    intent: List a sub-account's page groups
    question: How do I see the page groups (folders) in a sub-account?
  - id: listPagesForPageGroup
    intent: List the pages in a page group
    question: Which landing pages are filed under a particular page group?
  phrasing_ops: 2
  slug: unbounce-pagegroups-api
- baseURL: https://api.unbounce.com
  baseurl_source: declared
  description: Landing pages and form fields
  name: Unbounce Pages API
  phrasing_intents:
  - id: listAccountPages
    intent: List all pages in an account
    question: How do I list every landing page across a whole top-level account?
  - id: listSubAccountPages
    intent: List the pages in a sub-account
    question: Which landing pages belong to one client sub-account?
  - id: listPagesForDomain
    intent: List the pages published on a domain
    question: Which landing pages are published on a specific custom domain?
  - id: listPages
    intent: List every page I can access
    question: How do I get all the landing pages my credentials can see in Unbounce?
  - id: getPage
    intent: Get details of one landing page
    question: What details can I see for a single landing page, like its URL and state?
  - id: listFormFields
    intent: Get a page's form fields
    question: Which form fields does a landing page's lead form collect?
  phrasing_ops: 6
  slug: unbounce-pages-api
- baseURL: https://api.unbounce.com
  baseurl_source: declared
  description: Users in the account
  name: Unbounce Users API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: Which users can I see through the API?
  phrasing_ops: 1
  slug: unbounce-users-api
artifact_total: 69
asyncapis:
- description: ''
  name: Unbounce Webhooks
  slug: unbounce-webhooks
collections:
- collection_type: open
  name: Unbounce REST Accounts API
  slug: open-unbounce-accounts-api
- collection_type: open
  name: Unbounce REST Accounts Domains API
  slug: open-unbounce-domains-api
- collection_type: open
  name: Unbounce REST Accounts Leads API
  slug: open-unbounce-leads-api
- collection_type: open
  name: Unbounce REST Accounts Meta API
  slug: open-unbounce-meta-api
- collection_type: open
  name: Unbounce REST Accounts PageGroups API
  slug: open-unbounce-pagegroups-api
- collection_type: open
  name: Unbounce REST Accounts Pages API
  slug: open-unbounce-pages-api
- collection_type: open
  name: Unbounce REST Accounts Users API
  slug: open-unbounce-users-api
- collection_type: open
  name: Unbounce REST API
  slug: open-unbounce
common:
- group: other
  href: https://artifacts.apis.io/unbounce/capabilities/unbounce-capability-edges.yml
  title: Unbounce Business Capability Map
  type: CapabilityMap
  url: capabilities/unbounce-capability-edges.yml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/unbounce/agent-plugins/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/unbounce/agentic-access/unbounce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unbounce-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unbounce/security/unbounce-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unbounce-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/unbounce/security/unbounce-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unbounce-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unbounce/security/unbounce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unbounce-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unbounce/authentication/unbounce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unbounce-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unbounce/scopes/unbounce-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/unbounce-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unbounce
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unbounce
- group: company
  title: ''
  type: Website
  url: https://unbounce.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.unbounce.com/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.unbounce.com/
- group: docs
  title: ''
  type: API Documentation
  url: https://developer.unbounce.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://unbounce.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://unbounce.com/lp/free-trial/
- group: start
  title: ''
  type: Login
  url: https://app.unbounce.com/sign_in
- group: company
  title: ''
  type: Blog
  url: https://unbounce.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://documentation.unbounce.com/
- group: operate
  title: ''
  type: Community
  url: https://community.unbounce.com/
- group: other
  href: https://artifacts.apis.io/unbounce/raml/unbounce-api-v0.4.raml
  title: ''
  type: RAML
  url: raml/unbounce-api-v0.4.raml
- group: docs
  href: https://artifacts.apis.io/unbounce/json-schema/_index.yml
  title: ''
  type: JSONSchema
  url: json-schema/_index.yml
- group: build
  href: https://artifacts.apis.io/unbounce/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: agent
  href: https://artifacts.apis.io/unbounce/mcp/unbounce-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unbounce-mcp.yml
- group: build
  href: https://artifacts.apis.io/unbounce/mcp/unbounce-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/unbounce-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/unbounce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/unbounce/llms/unbounce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unbounce-llms.txt
- group: agent
  href: https://artifacts.apis.io/unbounce/well-known/unbounce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unbounce-well-known.yml
- group: build
  href: https://artifacts.apis.io/unbounce/packages/unbounce-packages.yml
  title: ''
  type: Packages
  url: packages/unbounce-packages.yml
- group: design
  href: https://artifacts.apis.io/unbounce/conventions/unbounce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unbounce-conventions.yml
- group: design
  href: https://artifacts.apis.io/unbounce/errors/unbounce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unbounce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unbounce/conformance/unbounce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unbounce-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://unbounce.com/security/
- group: auth
  title: ''
  type: Security
  url: https://unbounce.com/security/
- group: design
  href: https://artifacts.apis.io/unbounce/lifecycle/unbounce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unbounce-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unbounce.com
- group: operate
  href: https://artifacts.apis.io/unbounce/changelog/unbounce-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unbounce-changelog.yml
- group: design
  href: https://artifacts.apis.io/unbounce/data-model/unbounce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unbounce-data-model.yml
- group: design
  href: https://artifacts.apis.io/unbounce/asyncapi/unbounce-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/unbounce-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/unbounce/plans/unbounce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unbounce-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unbounce/rate-limits/unbounce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unbounce-rate-limits.yml
- group: start
  title: ''
  type: Console
  url: https://developer.unbounce.com/console.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.unbounce.com/getting_started/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.unbounce.com/api_reference/
- group: start
  title: ''
  type: SignUp
  url: https://unbounce.com/lp/free-trial/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unbounce.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unbounce.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/unbounce/terms/unbounce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unbounce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unbounce/privacy/unbounce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unbounce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unbounce/compliance/unbounce-compliance.yml
  title: ''
  type: Attestations
  url: compliance/unbounce-compliance.yml
- group: other
  href: https://artifacts.apis.io/unbounce/eligibility/unbounce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unbounce-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/unbounce/data-license/unbounce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unbounce-data-license.yml
created: '2026-05-11'
description: Unbounce is a landing page, popup, and sticky bar builder with conversion rate optimization features including drag-and-drop design, A/B testing, AI copywriting (Smart Copy), and AI traffic routing (Smart Traffic) for marketers, agencies, SaaS, and ecommerce. The platform integrates with HubSpot, Salesforce, Google Analytics, and other marketing platforms to capture, qualify, and route leads. The Unbounce REST API provides programmatic access to pages, leads, sub-accounts, and domains using an API key over HTTP Basic or OAuth 2.0 Authorization Code, described by a published RAML 0.8 definition. Unbounce also operates an official hosted Model Context Protocol server at mcp.unbounce.com with 37 tools — the only public write surface for pages, variants, publishing and traffic — plus three Agent Skills shipped in its own agent-plugin marketplace.
examples:
- key_count: 6
  name: Unbounce Accounts Account_Get
  slug: unbounce-accounts-account_get
- key_count: 2
  name: Unbounce Accounts Accounts_Get
  slug: unbounce-accounts-accounts_get
- key_count: 2
  name: Unbounce Accounts Pages_Get
  slug: unbounce-accounts-pages_get
- key_count: 2
  name: Unbounce Accounts Sub_Accounts_Get
  slug: unbounce-accounts-sub_accounts_get
- key_count: 4
  name: Unbounce Domains Domain_Get
  slug: unbounce-domains-domain_get
- key_count: 2
  name: Unbounce Domains Pages_Get
  slug: unbounce-domains-pages_get
- key_count: 9
  name: Unbounce Lead_Deletion_Request Lead_Deletion_Request_Get
  slug: unbounce-lead_deletion_request-lead_deletion_request_get
- key_count: 8
  name: Unbounce Leads Lead_Get
  slug: unbounce-leads-lead_get
- key_count: 2
  name: Unbounce Page_Groups Pages_Get
  slug: unbounce-page_groups-pages_get
- key_count: 2
  name: Unbounce Pages Form_Fields_Get
  slug: unbounce-pages-form_fields_get
- key_count: 2
  name: Unbounce Pages Leads_Get
  slug: unbounce-pages-leads_get
- key_count: 14
  name: Unbounce Pages Page_Get
  slug: unbounce-pages-page_get
- key_count: 2
  name: Unbounce Pages Pages_Get
  slug: unbounce-pages-pages_get
- key_count: 2
  name: Unbounce Sub_Accounts Domains_Get
  slug: unbounce-sub_accounts-domains_get
- key_count: 2
  name: Unbounce Sub_Accounts Page_Groups_Get
  slug: unbounce-sub_accounts-page_groups_get
- key_count: 2
  name: Unbounce Sub_Accounts Pages_Get
  slug: unbounce-sub_accounts-pages_get
- key_count: 6
  name: Unbounce Sub_Accounts Sub_Account_Get
  slug: unbounce-sub_accounts-sub_account_get
- key_count: 5
  name: Unbounce Users Self_Get
  slug: unbounce-users-self_get
finops:
- has_sources: true
  method: derived
  name: Unbounce Finops
  primary_unit: subscription
  service_category: ''
  slug: unbounce-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unbounce.png
json_schemas:
- name: Unbounce Account
  property_count: 5
  slug: unbounce-account
- name: Unbounce Accounts
  property_count: 2
  slug: unbounce-accounts
- name: Unbounce Api_Root
  property_count: 4
  slug: unbounce-api_root
- name: Unbounce Domain
  property_count: 3
  slug: unbounce-domain
- name: Unbounce Domains
  property_count: 2
  slug: unbounce-domains
- name: Unbounce Error_V3.1
  property_count: 0
  slug: unbounce-error_v3.1
- name: Unbounce Form_Fields
  property_count: 2
  slug: unbounce-form_fields
- name: Unbounce Lead
  property_count: 8
  slug: unbounce-lead
- name: Unbounce Lead_Deletion_Request
  property_count: 8
  slug: unbounce-lead_deletion_request
- name: Unbounce Lead_Deletion_Request_Query
  property_count: 4
  slug: unbounce-lead_deletion_request_query
- name: Unbounce Leads
  property_count: 2
  slug: unbounce-leads
- name: Unbounce New_Lead
  property_count: 3
  slug: unbounce-new_lead
- name: Unbounce Page
  property_count: 14
  slug: unbounce-page
- name: Unbounce Page_Groups
  property_count: 2
  slug: unbounce-page_groups
- name: Unbounce Pages
  property_count: 2
  slug: unbounce-pages
- name: Unbounce Sub_Account
  property_count: 7
  slug: unbounce-sub_account
- name: Unbounce Sub_Accounts
  property_count: 2
  slug: unbounce-sub_accounts
- name: Unbounce User
  property_count: 5
  slug: unbounce-user
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.unbounce.com over HTTP requiring OAuth; 37 tools listed.
  name: Unbounce MCP Server
  slug: unbounce
modified: '2026-08-13'
name: Unbounce
nav: Providers
network: true
overview: 'Unbounce publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Domains API, Leads API, and 6 more. Tagged areas include Landing Pages, Conversion Rate Optimization, Marketing, A/B Testing, and Lead Generation.


  The Unbounce catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Unbounce''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, support, code examples, and 45 more developer resources.'
plans:
- name: Unbounce Plans Pricing
  plan_count: 6
  slug: unbounce-plans-pricing
- name: Unbounce Price Estimates
  plan_count: 0
  slug: unbounce-price-estimates
random_paper: 23
rate_limits:
- limit_count: 1
  name: Unbounce Rate Limits
  slug: unbounce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Unbounce API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: unbounce-rules
scopes:
- name: Unbounce Scopes
  scope_count: 2
  slug: unbounce-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 72.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 67.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.33
  coverage:
    artifact_dirs: 44
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 58.2
    developer_ergonomics: 69.8
    discoverability: 68.3
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 72.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/unbounce/unbounce-2026-06-20T200015.png
security:
- kind: authentication
  name: Unbounce Authentication
  slug: unbounce-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Unbounce Domain Security
  slug: unbounce-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Unbounce Vulnerability Disclosure
  slug: unbounce-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Unbounce Trust Center
  slug: unbounce-trust-center
  summary_line: PCI DSS
skill_count: 3
skills:
- name: mcp-feedback
  slug: unbounce-mcp-feedback
  url: https://artifacts.apis.io/unbounce/skills/unbounce-mcp-feedback.md
- name: mcp-modernize
  slug: unbounce-mcp-modernize
  url: https://artifacts.apis.io/unbounce/skills/unbounce-mcp-modernize.md
- name: mcp-page-authoring
  slug: unbounce-mcp-page-authoring
  url: https://artifacts.apis.io/unbounce/skills/unbounce-mcp-page-authoring.md
slug: unbounce
tags:
- Landing Pages
- Conversion Rate Optimization
- Marketing
- A/B Testing
- Lead Generation
- Marketing Automation
website: https://unbounce.com
---

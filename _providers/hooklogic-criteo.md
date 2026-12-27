---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 2
  name: HookLogic (Criteo) Agentic Access
  operation_count: 103
  slug: hooklogic-criteo-agentic-access
  summary_line: 103 operations · 57 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.criteo.com
  baseurl_source: declared
  description: The Accounts API from HookLogic (Criteo) — 12 operation(s) for accounts.
  name: HookLogic (Criteo) Accounts API
  phrasing_intents:
  - id: AddBrands
    intent: Add brands to a Private Market account
    question: How do I add brands to a Private Market demand account?
  - id: RemoveBrands
    intent: Remove brands from a Private Market account
    question: How do I remove brands from a Private Market demand account?
  - id: CreatePrivateMarketDemandBrandAccount
    intent: Create a child demand brand account
    question: How do I create a child demand brand account under a parent Private Market account?
  - id: CreatePrivateMarketDemandSellerAccount
    intent: Create a Private Market Demand Seller account
    question: Can I create a child demand seller account under a private market account?
  - id: GetPrivateMarketChildAccountsByAccountId
    intent: List child accounts of a Private Market account
    question: Which child accounts belong to a Private Market parent account?
  - id: UpdateSellers
    intent: Replace the sellers on an account
    question: How do I replace the sellers mapped to a Private Market account?
  - id: GetAccounts
    intent: List accounts I can access
    question: Which Retail Media accounts can I access?
  - id: GrantConsent
    intent: Grant consent to a business app on a demand account
    question: How do I grant consent to a business application on a Private Market demand account?
  phrasing_ops: 12
  slug: hooklogic-criteo-accounts-api
- baseURL: https://api.criteo.com
  baseurl_source: declared
  description: The Analytics API from HookLogic (Criteo) — 12 operation(s) for analytics.
  name: HookLogic (Criteo) Analytics API
  phrasing_intents:
  - id: GetAsyncExportOutput
    intent: Download the output of a finished async report
    question: Where do I download the data from an async report once it finishes?
  - id: GetAsyncExportStatus
    intent: Check the status of an async report
    question: Has my Retail Media report finished processing yet?
  - id: GenerateAsyncAttributedTransactionsReport
    intent: Request an async attributed transactions report
    question: How do I request a Retail Media attributed transactions report that returns later?
  - id: GenerateAsyncFillRateReport
    intent: Request an async fill rate report
    question: Can I request a Retail Media fill rate report that comes back later?
  - id: GenerateAsyncMissedOpportunitiesReport
    intent: Request an async missed opportunities report
    question: How do I request a Retail Media missed opportunities report that returns later?
  - id: GenerateAsyncPerformanceReport
    intent: Request an async performance report
    question: How do I request a Retail Media performance report that returns later?
  - id: GenerateAsyncRevenueReport
    intent: Request an async revenue report
    question: How do I request a Retail Media revenue report that returns later?
  - id: GenerateSyncAttributedTransactionsReport
    intent: Request a synchronous attributed transactions report
    question: Can I get attributed transactions data back immediately instead of later?
  phrasing_ops: 12
  slug: hooklogic-criteo-analytics-api
- baseURL: https://api.criteo.com
  baseurl_source: declared
  description: The Audience API from HookLogic (Criteo) — 8 operation(s) for audience.
  name: HookLogic (Criteo) Audience API
  phrasing_intents:
  - id: bulkUpdateAudienceSegments
    intent: Update many audience segments at once
    question: How do I update several audience segments in one call?
  - id: getAudienceSegmentContactListStatistics
    intent: Get contact list stats for an audience segment
    question: How many contacts does a contact list audience segment have?
  - id: bulkCreateAudienceSegments
    intent: Create many audience segments at once
    question: How do I create several audience segments in one request?
  - id: bulkDeleteAudienceSegments
    intent: Delete several audience segments
    question: How do I delete multiple audience segments by ID?
  - id: searchAudienceSegments
    intent: Search audience segments
    question: Which audience segments match a given filter?
  - id: searchAudiences
    intent: Search retail media audiences
    question: Which retail media audiences match a filter?
  - id: AddRemoveContactListByAudienceSegment
    intent: Add or remove IDs from a contact list segment
    question: How do I add or remove identifiers from a contact list audience segment?
  - id: ClearContactListByAudienceSegment
    intent: Clear all IDs from a contact list segment
    question: How do I empty a contact list audience segment of all its identifiers?
  phrasing_ops: 8
  slug: hooklogic-criteo-audience-api
- baseURL: https://api.criteo.com
  baseurl_source: declared
  description: The Balance API from HookLogic (Criteo) — 6 operation(s) for balance.
  name: HookLogic (Criteo) Balance API
  phrasing_intents:
  - id: CreateBalanceByAccountId
    intent: Create a balance for an account
    question: How do I set up a new balance for a Retail Media account?
  - id: UpdateBalanceV1
    intent: Modify an existing balance
    question: Can I change the dates on a balance I already created?
  - id: GetBalanceByAccountAndBalanceId
    intent: Get a balance on an account
    question: What are the details of a balance on a Retail Media account?
  - id: AddFundsByAccountAndBalanceId
    intent: Add funds to a balance
    question: How do I top up the funds on a Retail Media balance?
  - id: ChangeDatesByAccountAndBalanceId
    intent: Change the dates of a balance
    question: Can I change the start and end dates on a Retail Media balance?
  - id: GetPageOfBalancesV1
    intent: List balances for an account
    question: What balances exist for a Retail Media account?
  - id: GetCampaignsByBalanceId
    intent: List campaigns using a balance
    question: Which campaigns are using a particular balance?
  - id: GetBalanceV1
    intent: Get a balance by ID
    question: Can I fetch a balance when I only have its ID?
  phrasing_ops: 9
  slug: hooklogic-criteo-balance-api
- baseURL: https://api.criteo.com
  baseurl_source: declared
  description: The Billing API from HookLogic (Criteo) — 3 operation(s) for billing.
  name: HookLogic (Criteo) Billing API
  phrasing_intents:
  - id: CreatePartnerBillingReportRequestV1
    intent: Request a partner billing report
    question: How do I get a partner billing report for my account?
  - id: GetPartnerBillingReportOutputV1
    intent: Get a partner billing report's output
    question: Where do I download the partner billing report after it's ready?
  - id: GetPartnerBillingReportStatusV1
    intent: Check a partner billing report request
    question: Is my partner billing report ready yet?
  phrasing_ops: 3
  slug: hooklogic-criteo-billing-api
- baseURL: https://api.criteo.com
  baseurl_source: declared
  description: The Campaign API from HookLogic (Criteo) — 54 operation(s) for campaign.
  name: HookLogic (Criteo) Campaign API
  phrasing_intents:
  - id: GetCampaignsByAccountId
    intent: List campaigns for an account
    question: Which campaigns are running in my account?
  - id: CreateCampaignsByAccountId
    intent: Create a campaign
    question: How do I create a new campaign for an account?
  - id: GetAccountCreatives
    intent: List an account's creatives
    question: What creatives have been uploaded to my account?
  - id: CreateCreative
    intent: Create a creative
    question: How do I upload a new creative for a retailer?
  - id: GetCreative
    intent: Get a creative
    question: What are the settings of a specific creative?
  - id: UpdateCreative
    intent: Update a creative
    question: How do I change the settings of an existing creative?
  - id: SearchAccountCreatives
    intent: Search an account's creatives
    question: Can I search creatives by ID?
  - id: GetKeywordInReviewReport
    intent: Get keyword review reports
    question: Which keywords in my account are in review?
  phrasing_ops: 56
  slug: hooklogic-criteo-campaign-api
- baseURL: https://api.criteo.com
  baseurl_source: declared
  description: The Catalog API from HookLogic (Criteo) — 2 operation(s) for catalog.
  name: HookLogic (Criteo) Catalog API
  phrasing_intents:
  - id: DeleteStoreInventoryPerMerchantId
    intent: Delete a merchant's store inventory
    question: How do I remove store inventory for a merchant?
  - id: UpsertStoreInventoryPerMerchantId
    intent: Upsert a merchant's store inventory
    question: How do I publish store inventory for a merchant?
  phrasing_ops: 2
  slug: hooklogic-criteo-catalog-api
- baseURL: https://api.criteo.com
  baseurl_source: declared
  description: The Gateway API from HookLogic (Criteo) — 1 operation(s) for gateway.
  name: HookLogic (Criteo) Gateway API
  phrasing_intents:
  - id: GetCurrentApplication
    intent: Get the current application
    question: Which Retail Media application am I logged in as?
  phrasing_ops: 1
  slug: hooklogic-criteo-gateway-api
artifact_total: 30
collections:
- collection_type: open
  name: Criteo Accounts API
  slug: open-hooklogic-criteo-accounts-api
- collection_type: open
  name: Criteo Accounts Analytics API
  slug: open-hooklogic-criteo-analytics-api
- collection_type: open
  name: Criteo Accounts Audience API
  slug: open-hooklogic-criteo-audience-api
- collection_type: open
  name: Criteo Accounts Balance API
  slug: open-hooklogic-criteo-balance-api
- collection_type: open
  name: Criteo Accounts Billing API
  slug: open-hooklogic-criteo-billing-api
- collection_type: open
  name: Criteo Accounts Campaign API
  slug: open-hooklogic-criteo-campaign-api
- collection_type: open
  name: Criteo Accounts Catalog API
  slug: open-hooklogic-criteo-catalog-api
- collection_type: open
  name: Criteo Accounts Gateway API
  slug: open-hooklogic-criteo-gateway-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.criteo.com/
- group: other
  href: https://artifacts.apis.io/hooklogic-criteo/capabilities/hooklogic-criteo-capability-edges.yml
  title: HookLogic (Criteo) Business Capability Map
  type: CapabilityMap
  url: capabilities/hooklogic-criteo-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/hooklogic-criteo/security/hooklogic-criteo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hooklogic-criteo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hooklogic-criteo/security/hooklogic-criteo-trust-center.yml
  title: ''
  type: Compliance
  url: security/hooklogic-criteo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hooklogic-criteo/scopes/hooklogic-criteo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hooklogic-criteo-scopes.yml
- group: other
  href: https://artifacts.apis.io/hooklogic-criteo/a2a/hooklogic-criteo-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/hooklogic-criteo-a2a.yml
- group: build
  href: https://artifacts.apis.io/hooklogic-criteo/mcp/hooklogic-criteo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hooklogic-criteo-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/hooklogic-criteo/plans/hooklogic-criteo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hooklogic-criteo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hooklogic-criteo/components/hooklogic-criteo-components.yml
  title: ''
  type: Components
  url: components/hooklogic-criteo-components.yml
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.criteo.com
- group: start
  title: ''
  type: Quickstart
  url: https://developers.criteo.com/criteo-apis/docs/connect-to-the-api
- group: other
  href: https://artifacts.apis.io/hooklogic-criteo/overlays/hooklogic-criteo-retailmedia-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hooklogic-criteo-retailmedia-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.criteo.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.criteo.com/retail-media/docs/welcome-to-criteo
- group: docs
  title: ''
  type: APIReference
  url: https://developers.criteo.com/criteo-apis/docs/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.criteo.com/criteo-apis/docs/connect-to-the-api
- group: operate
  title: ''
  type: Support
  url: https://developers.criteo.com/criteo-apis/docs/escalation-guidelines
- group: company
  title: ''
  type: Blog
  url: https://www.criteo.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/criteo
- group: start
  title: ''
  type: SignUp
  url: https://developers.criteo.com/criteo-apis/docs/create-your-partner-account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.criteo.com/criteo-apis/docs/criteo-api-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.criteo.com/privacy/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/realcriteo/workspace/criteo/overview
- group: auth
  href: https://artifacts.apis.io/hooklogic-criteo/authentication/hooklogic-criteo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hooklogic-criteo-authentication.yml
- group: design
  href: https://artifacts.apis.io/hooklogic-criteo/conventions/hooklogic-criteo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hooklogic-criteo-conventions.yml
- group: design
  href: https://artifacts.apis.io/hooklogic-criteo/errors/hooklogic-criteo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hooklogic-criteo-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/hooklogic-criteo/rate-limits/hooklogic-criteo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hooklogic-criteo-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hooklogic-criteo/lifecycle/hooklogic-criteo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hooklogic-criteo-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.criteo.com
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.criteo.com/criteo-apis/docs/versioning-policy
- group: operate
  href: https://artifacts.apis.io/hooklogic-criteo/changelog/hooklogic-criteo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hooklogic-criteo-changelog.yml
- group: build
  href: https://artifacts.apis.io/hooklogic-criteo/packages/hooklogic-criteo-packages.yml
  title: ''
  type: Packages
  url: packages/hooklogic-criteo-packages.yml
- group: build
  href: https://artifacts.apis.io/hooklogic-criteo/packages/hooklogic-criteo-packages.yml
  title: ''
  type: SDKs
  url: packages/hooklogic-criteo-packages.yml
- group: agent
  href: https://artifacts.apis.io/hooklogic-criteo/llms/hooklogic-criteo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hooklogic-criteo-llms.txt
- group: agent
  href: https://artifacts.apis.io/hooklogic-criteo/well-known/hooklogic-criteo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hooklogic-criteo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hooklogic-criteo/well-known/hooklogic-criteo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hooklogic-criteo-security.txt
- group: agent
  href: https://artifacts.apis.io/hooklogic-criteo/mcp/hooklogic-criteo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hooklogic-criteo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hooklogic-criteo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hooklogic-criteo/conformance/hooklogic-criteo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hooklogic-criteo-conformance.yml
- group: design
  href: https://artifacts.apis.io/hooklogic-criteo/data-model/hooklogic-criteo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hooklogic-criteo-data-model.yml
- group: auth
  href: https://artifacts.apis.io/hooklogic-criteo/security/hooklogic-criteo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hooklogic-criteo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hooklogic-criteo/security/hooklogic-criteo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hooklogic-criteo-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://api.criteo.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/hooklogic-criteo/agentic-access/hooklogic-criteo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hooklogic-criteo-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hooklogic-criteo/terms/hooklogic-criteo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hooklogic-criteo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hooklogic-criteo/privacy/hooklogic-criteo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hooklogic-criteo-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/hooklogic-criteo/deprecation/hooklogic-criteo-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/hooklogic-criteo-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/hooklogic-criteo/eligibility/hooklogic-criteo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hooklogic-criteo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hooklogic-criteo/data-license/hooklogic-criteo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hooklogic-criteo-data-license.yml
created: '2026-07-17'
description: HookLogic was a retail-media advertising exchange and ad server that let brands buy sponsored-product placements in retailer search results (Walmart, Target, Best Buy). Criteo acquired HookLogic for ~$250M in 2016, and the product line is now delivered as the Criteo Retail Media API — a REST API for retailers, brands, and agencies to programmatically create, launch, monitor, and report on retail-media campaigns. It uses OAuth 2.0 (client-credentials and authorization-code flows), RFC 7807 error bodies, date-based API versioning, and ships officially supported Python, PHP, and Java SDKs.
finops:
- has_sources: true
  method: derived
  name: HookLogic (Criteo) Finops
  primary_unit: ''
  service_category: ''
  slug: hooklogic-criteo-finops
  template: true
image: https://avatars.githubusercontent.com/u/1713646?v=4
layout: provider
mcp_servers:
- description: MCP server; 3 tools listed.
  name: Criteo Docs
  slug: criteo-docs
modified: '2026-08-13'
name: HookLogic (Criteo)
nav: Providers
network: true
overview: 'HookLogic (Criteo) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Accounts API, Analytics API, Audience API, and 5 more. Tagged areas include Company, Commerce, Retail Media, Advertising, and E-Commerce.


  The HookLogic (Criteo) catalog on APIs.io includes 1 Spectral governance ruleset.


  HookLogic (Criteo)''s developer surface includes quickstart, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 42 more developer resources.'
plans:
- name: HookLogic (Criteo) Plans Pricing
  plan_count: 0
  slug: hooklogic-criteo-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: HookLogic (Criteo) Rate Limits
  slug: hooklogic-criteo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: HookLogic (Criteo) API Rules
  rule_count: 60
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 12
  slug: hooklogic-criteo-rules
scopes:
- name: HookLogic (Criteo) Scopes
  scope_count: 11
  slug: hooklogic-criteo-scopes
  summary_line: 11 scopes · clientCredentials/authorizationCode
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.91
  coverage:
    artifact_dirs: 40
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 56.8
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/hooklogic-criteo/hooklogic-criteo-2026-07-25T221415.png
security:
- kind: authentication
  name: HookLogic (Criteo) Authentication
  slug: hooklogic-criteo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: HookLogic (Criteo) Domain Security
  slug: hooklogic-criteo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HookLogic (Criteo) Vulnerability Disclosure
  slug: hooklogic-criteo-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: HookLogic (Criteo) Trust Center
  slug: hooklogic-criteo-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Criteo
  slug: hooklogic-criteo-criteo-published-skill
  url: https://artifacts.apis.io/hooklogic-criteo/skills/hooklogic-criteo-criteo-published-skill.md
- name: Launch a Criteo Retail Media campaign
  slug: hooklogic-criteo-launch-campaign
  url: https://artifacts.apis.io/hooklogic-criteo/skills/hooklogic-criteo-launch-campaign.md
- name: Run a Criteo Retail Media async performance report
  slug: hooklogic-criteo-run-report
  url: https://artifacts.apis.io/hooklogic-criteo/skills/hooklogic-criteo-run-report.md
slug: hooklogic-criteo
tags:
- Company
- Commerce
- Retail Media
- Advertising
- E-Commerce
- Marketing
- Retail
- A2A
website: https://www.criteo.com/
---

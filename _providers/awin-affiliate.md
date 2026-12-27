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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Awin Agentic Access
  operation_count: 12
  slug: awin-affiliate-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://api.awin.com
  baseurl_source: declared
  description: Accounts the authenticated user can access.
  name: Awin Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List the accounts my user can access
    question: Which Awin publisher and advertiser accounts can my login access?
  phrasing_ops: 1
  slug: awin-affiliate-accounts-api
- baseURL: https://api.awin.com
  baseurl_source: declared
  description: Commission groups and rates for a programme.
  name: Awin Commission Groups API
  phrasing_intents:
  - id: getCommissionGroups
    intent: Get an advertiser's commission groups and rates
    question: What commission rates does an advertiser pay me as a publisher on Awin?
  phrasing_ops: 1
  slug: awin-affiliate-commission-groups-api
- baseURL: https://api.awin.com
  baseurl_source: declared
  description: Advertiser programmes and their details.
  name: Awin Programmes API
  phrasing_intents:
  - id: getProgrammes
    intent: List the advertiser programmes a publisher works with
    question: Which advertiser programmes have I joined as an Awin publisher?
  - id: getProgrammeDetails
    intent: Get details of one advertiser programme
    question: What are the valid domains, KPIs and commission range for one advertiser's programme?
  phrasing_ops: 2
  slug: awin-affiliate-programmes-api
- baseURL: https://api.awin.com
  baseurl_source: declared
  description: Aggregated performance reports.
  name: Awin Reports API
  phrasing_intents:
  - id: getPublisherAdvertiserReport
    intent: Report a publisher's performance by advertiser
    question: Which advertisers earned me the most as a publisher over a date range?
  - id: getPublisherCreativeReport
    intent: Report a publisher's performance by creative
    question: Which banners and creatives drove the most clicks and impressions on my publisher site?
  - id: getPublisherCampaignReport
    intent: Report a publisher's performance by campaign
    question: Which campaigns brought me the most clicks and sales as a publisher?
  - id: getAdvertiserPublisherReport
    intent: Report an advertiser's performance by publisher
    question: Which publishers drive the most sales for my advertiser programme?
  - id: getAdvertiserCreativeReport
    intent: Report an advertiser's performance by creative
    question: Which of my advertiser creatives get the most impressions across publishers?
  - id: getAdvertiserCampaignReport
    intent: Report an advertiser's performance by campaign
    question: Which of my advertiser campaigns drew the most clicks and sales from publishers?
  phrasing_ops: 6
  slug: awin-affiliate-reports-api
- baseURL: https://api.awin.com
  baseurl_source: declared
  description: Individual publisher and advertiser transactions.
  name: Awin Transactions API
  phrasing_intents:
  - id: getPublisherTransactions
    intent: List a publisher's individual transactions
    question: Which individual sales did I earn commission on as a publisher last week?
  - id: getAdvertiserTransactions
    intent: List an advertiser's individual transactions
    question: How do I export every affiliate sale tracked for my advertiser account in a date range?
  phrasing_ops: 2
  slug: awin-affiliate-transactions-api
artifact_total: 27
asyncapis:
- description: ''
  name: Awin Affiliate Webhooks
  slug: awin-affiliate-webhooks
collections:
- collection_type: open
  name: Awin Accounts API
  slug: open-awin-affiliate-accounts-api
- collection_type: open
  name: Awin Accounts Commission Groups API
  slug: open-awin-affiliate-commission-groups-api
- collection_type: open
  name: Awin Accounts Programmes API
  slug: open-awin-affiliate-programmes-api
- collection_type: open
  name: Awin Accounts Reports API
  slug: open-awin-affiliate-reports-api
- collection_type: open
  name: Awin Accounts Transactions API
  slug: open-awin-affiliate-transactions-api
- collection_type: open
  name: Awin API
  slug: open-awin-affiliate
common:
- group: other
  href: https://artifacts.apis.io/awin-affiliate/capabilities/awin-affiliate-capability-edges.yml
  title: Awin Business Capability Map
  type: CapabilityMap
  url: capabilities/awin-affiliate-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/awin-affiliate/agentic-access/awin-affiliate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/awin-affiliate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/awin-affiliate/security/awin-affiliate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/awin-affiliate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/awin-affiliate/security/awin-affiliate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awin-affiliate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/awin-affiliate/authentication/awin-affiliate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/awin-affiliate-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/awin
- group: company
  title: ''
  type: Website
  url: https://www.awin.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.awin.com/apidocs/introduction-1
- group: auth
  title: ''
  type: Authentication
  url: https://help.awin.com/apidocs/api-authentication
- group: commercial
  href: https://artifacts.apis.io/awin-affiliate/plans/awin-affiliate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/awin-affiliate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/awin-affiliate/rate-limits/awin-affiliate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/awin-affiliate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/awin-affiliate/finops/awin-affiliate-finops.yml
  title: ''
  type: FinOps
  url: finops/awin-affiliate-finops.yml
- group: build
  href: https://artifacts.apis.io/awin-affiliate/packages/awin-affiliate-packages.yml
  title: ''
  type: Packages
  url: packages/awin-affiliate-packages.yml
- group: agent
  href: https://artifacts.apis.io/awin-affiliate/well-known/awin-affiliate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/awin-affiliate-well-known.yml
- group: auth
  href: https://artifacts.apis.io/awin-affiliate/well-known/awin-affiliate-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/awin-affiliate-security.txt
- group: auth
  title: ''
  type: Security
  url: https://www.awin.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/awin-affiliate/security/awin-affiliate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/awin-affiliate-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.awin.com/gb/legal/information-security
- group: design
  href: https://artifacts.apis.io/awin-affiliate/conformance/awin-affiliate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/awin-affiliate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/awin-affiliate/llms/awin-affiliate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/awin-affiliate-llms.txt
- group: agent
  href: https://artifacts.apis.io/awin-affiliate/mcp/awin-affiliate-mcp.yml
  title: ''
  type: MCP
  url: mcp/awin-affiliate-mcp.yml
- group: design
  href: https://artifacts.apis.io/awin-affiliate/errors/awin-affiliate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/awin-affiliate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/awin-affiliate/lifecycle/awin-affiliate-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/awin-affiliate-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.awin.com
- group: design
  href: https://artifacts.apis.io/awin-affiliate/conventions/awin-affiliate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/awin-affiliate-conventions.yml
- group: operate
  href: https://artifacts.apis.io/awin-affiliate/changelog/awin-affiliate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/awin-affiliate-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.awin.com/gb/product-releases
- group: design
  href: https://artifacts.apis.io/awin-affiliate/data-model/awin-affiliate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/awin-affiliate-data-model.yml
- group: design
  href: https://artifacts.apis.io/awin-affiliate/asyncapi/awin-affiliate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/awin-affiliate-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/awin-affiliate/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: Console
  url: https://help.awin.com/apidocs/introduction-1
- group: build
  href: https://artifacts.apis.io/awin-affiliate/collections/awin-affiliate.postman_collection.json
  title: ''
  type: Postman
  url: collections/awin-affiliate.postman_collection.json
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.awin.com
- group: docs
  title: ''
  type: APIReference
  url: https://help.awin.com/apidocs
- group: start
  title: ''
  type: GettingStarted
  url: https://help.awin.com/apidocs/getting-started-1
- group: operate
  title: ''
  type: Support
  url: https://success.awin.com/s/contactsupport
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.awin.com
- group: company
  title: ''
  type: Blog
  url: https://www.awin.com/gb/market-insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/awin
- group: commercial
  title: ''
  type: Pricing
  url: https://www.awin.com/gb/pricing/advertisers
- group: start
  title: ''
  type: SignUp
  url: https://www.awin.com/gb/getting-started
- group: start
  title: ''
  type: Login
  url: https://ui.awin.com/idp/en/awin/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.awin.com/gb/publisher-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.awin.com/gb/privacy
- group: other
  href: https://artifacts.apis.io/awin-affiliate/privacy/awin-affiliate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/awin-affiliate-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/awin-affiliate/compliance/awin-affiliate-compliance.yml
  title: ''
  type: Attestations
  url: compliance/awin-affiliate-compliance.yml
- group: other
  href: https://artifacts.apis.io/awin-affiliate/eligibility/awin-affiliate-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/awin-affiliate-eligibility.yml
created: '2026-07-05'
description: Awin is a global affiliate marketing network connecting advertisers (brands) with publishers (content creators, cashback, voucher, and loyalty partners) across thousands of programmes worldwide. Awin exposes a documented public REST API at https://api.awin.com that lets both publishers and advertisers pull data such as individual transactions and aggregated performance reports, inspect commission groups and programme details, list the accounts a user can access, and generate tracking links and offers. All endpoints follow REST principles, return JSON, are served over HTTPS only, and authenticate with an OAuth 2.0 Bearer access token issued at the user level from the Awin UI (the Create Transactions API is the exception and uses an x-api-key). A platform-wide throttle limits requests to 20 API calls per minute per user.
finops:
- has_sources: true
  method: derived
  name: Awin Finops
  primary_unit: account
  service_category: ''
  slug: awin-affiliate-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/awin-affiliate.png
layout: provider
modified: '2026-08-13'
name: Awin
nav: Providers
network: true
overview: 'Awin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Commission Groups API, Programmes API, and 2 more. Tagged areas include Affiliate Marketing, Advertising, Publishers, Advertisers, and Transaction.


  The Awin catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Awin''s developer surface includes authentication, documentation, changelog, developer console, API reference, getting-started guide, support, and 40 more developer resources.'
plans:
- name: Awin Plans Pricing
  plan_count: 3
  slug: awin-affiliate-plans-pricing
- name: Awin Price Estimates
  plan_count: 0
  slug: awin-affiliate-price-estimates
random_paper: 9
rate_limits:
- limit_count: 6
  name: Awin Rate Limits
  slug: awin-affiliate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Awin API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: awin-affiliate-rules
score:
  band: exemplar
  composite: 69.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 65.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.05
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 55.2
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 73.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 69.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/awin-affiliate/awin-affiliate-2026-07-25T202025.png
security:
- kind: authentication
  name: Awin Authentication
  slug: awin-affiliate-authentication
  summary_line: http/apiKey · 3 schemes
- kind: domain-security
  name: Awin Domain Security
  slug: awin-affiliate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Awin Vulnerability Disclosure
  slug: awin-affiliate-vulnerability-disclosure
  summary_line: Intigriti · security.txt · contact published
- kind: trust-center
  name: Awin Trust Center
  slug: awin-affiliate-trust-center
  summary_line: ISO 27001, GDPR
skill_count: 5
skills:
- name: awin-advertiser-performance-reporting
  slug: awin-affiliate-advertiser-performance-reporting
  url: https://artifacts.apis.io/awin-affiliate/skills/awin-affiliate-advertiser-performance-reporting.md
- name: awin-advertiser-transaction-audit
  slug: awin-affiliate-advertiser-transaction-audit
  url: https://artifacts.apis.io/awin-affiliate/skills/awin-affiliate-advertiser-transaction-audit.md
- name: awin-programme-discovery
  slug: awin-affiliate-programme-discovery
  url: https://artifacts.apis.io/awin-affiliate/skills/awin-affiliate-programme-discovery.md
- name: awin-publisher-performance-reporting
  slug: awin-affiliate-publisher-performance-reporting
  url: https://artifacts.apis.io/awin-affiliate/skills/awin-affiliate-publisher-performance-reporting.md
- name: awin-publisher-transaction-reconciliation
  slug: awin-affiliate-publisher-transaction-reconciliation
  url: https://artifacts.apis.io/awin-affiliate/skills/awin-affiliate-publisher-transaction-reconciliation.md
slug: awin-affiliate
tags:
- Affiliate Marketing
- Advertising
- Publishers
- Advertisers
- Transaction
- Reporting
- Commissions
- Performance Marketing
website: https://www.awin.com
---

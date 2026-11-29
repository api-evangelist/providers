---
access_model:
  confidence: high
  label: Enterprise, partner-gated
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - https://platform.cardlytics.com/advertisers/docs/api-get-started
  - https://docs.cardlytics.com/ads/v2/integrations/sandbox-quickstart-guide.html
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: Cardlytics Agentic Access
  operation_count: 86
  slug: cardlytics-agentic-access
  summary_line: 86 operations · 34 acting
api_count: 4
apis:
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Ads API from Cardlytics — 10 operation(s) for ads.
  name: Cardlytics Ads API
  slug: cardlytics-ads-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The ads-controller API from Cardlytics — 1 operation(s) for ads-controller.
  name: Cardlytics Ads Controller API
  slug: cardlytics-ads-controller-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The AudienceReach API from Cardlytics — 1 operation(s) for audiencereach.
  name: Cardlytics Audience Reach API
  slug: cardlytics-audiencereach-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Audiences API from Cardlytics — 6 operation(s) for audiences.
  name: Cardlytics Audiences API
  slug: cardlytics-audiences-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Authentication API from Cardlytics — 1 operation(s) for authentication.
  name: Cardlytics Authentication API
  slug: cardlytics-authentication-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Campaigns API from Cardlytics — 14 operation(s) for campaigns.
  name: Cardlytics Campaigns API
  slug: cardlytics-campaigns-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The customer-controller API from Cardlytics — 3 operation(s) for customer-controller.
  name: Cardlytics Customer Controller API
  slug: cardlytics-customer-controller-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Geo API from Cardlytics — 6 operation(s) for geo.
  name: Cardlytics Geo API
  slug: cardlytics-geo-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Merchants API from Cardlytics — 1 operation(s) for merchants.
  name: Cardlytics Merchants API
  slug: cardlytics-merchants-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Offers API from Cardlytics — 1 operation(s) for offers.
  name: Cardlytics Offers API
  slug: cardlytics-offers-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The PricingModels API from Cardlytics — 3 operation(s) for pricingmodels.
  name: Cardlytics Pricing Models API
  slug: cardlytics-pricingmodels-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Redemptions API from Cardlytics — 1 operation(s) for redemptions.
  name: Cardlytics Redemptions API
  slug: cardlytics-redemptions-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Reports API from Cardlytics — 1 operation(s) for reports.
  name: Cardlytics Reports API
  slug: cardlytics-reports-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Rewards API from Cardlytics — 6 operation(s) for rewards.
  name: Cardlytics Rewards API
  slug: cardlytics-rewards-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The session-controller API from Cardlytics — 1 operation(s) for session-controller.
  name: Cardlytics Session Controller API
  slug: cardlytics-session-controller-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Ad Groups API from Cardlytics — 8 operation(s) for ad groups.
  name: Cardlytics Ad Groups API
  slug: cardlytics-ad-groups-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Audit Logs API from Cardlytics — 1 operation(s) for audit logs.
  name: Cardlytics Audit Logs API
  slug: cardlytics-audit-logs-api
- baseURL: https://api.cardlytics.com
  baseurl_source: declared
  description: The Purchase Categories API from Cardlytics — 2 operation(s) for purchase categories.
  name: Cardlytics Purchase Categories API
  slug: cardlytics-purchase-categories-api
artifact_total: 34
asyncapis:
- description: ''
  name: Cardlytics Publisher Webhooks
  slug: cardlytics-publisher-webhooks
collections:
- collection_type: open
  name: Campaign Build API
  slug: open-cardlytics-campaign-build-api
- collection_type: open
  name: partner-api
  slug: open-cardlytics-partner-api
- collection_type: open
  name: OpenAPI definition
  slug: open-cardlytics-publisher-api
common:
- group: other
  href: https://artifacts.apis.io/cardlytics/capabilities/cardlytics-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/cardlytics-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cardlytics/overlays/cardlytics-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cardlytics-partner-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cardlytics/overlays/cardlytics-campaign-build-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cardlytics-campaign-build-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cardlytics/overlays/cardlytics-publisher-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cardlytics-publisher-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cardlytics/agentic-access/cardlytics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cardlytics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cardlytics/scopes/cardlytics-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cardlytics-scopes.yml
- group: auth
  href: https://artifacts.apis.io/cardlytics/authentication/cardlytics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cardlytics-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cardlytics/security/cardlytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardlytics-domain-security.yml
- group: design
  href: https://artifacts.apis.io/cardlytics/conventions/cardlytics-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cardlytics-conventions.yml
- group: design
  href: https://artifacts.apis.io/cardlytics/errors/cardlytics-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cardlytics-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cardlytics/lifecycle/cardlytics-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cardlytics-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.cardlytics.com/sdk/unified-sdk-releases.html
- group: operate
  href: https://artifacts.apis.io/cardlytics/changelog/cardlytics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cardlytics-changelog.yml
- group: operate
  href: https://artifacts.apis.io/cardlytics/rate-limits/cardlytics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cardlytics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cardlytics/plans/cardlytics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cardlytics-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/cardlytics/sandbox/cardlytics-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cardlytics-sandbox.yml
- group: build
  href: https://artifacts.apis.io/cardlytics/packages/cardlytics-packages.yml
  title: ''
  type: Packages
  url: packages/cardlytics-packages.yml
- group: build
  href: https://artifacts.apis.io/cardlytics/packages/cardlytics-packages.yml
  title: ''
  type: SDKs
  url: packages/cardlytics-packages.yml
- group: design
  href: https://artifacts.apis.io/cardlytics/components/cardlytics-components.yml
  title: ''
  type: Components
  url: components/cardlytics-components.yml
- group: design
  href: https://artifacts.apis.io/cardlytics/data-model/cardlytics-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cardlytics-data-model.yml
- group: design
  href: https://artifacts.apis.io/cardlytics/conformance/cardlytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardlytics-conformance.yml
- group: design
  href: https://artifacts.apis.io/cardlytics/asyncapi/cardlytics-publisher-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cardlytics-publisher-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cardlytics/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cardlytics/llms/cardlytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardlytics-llms.txt
- group: agent
  href: https://artifacts.apis.io/cardlytics/well-known/cardlytics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cardlytics-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://platform.cardlytics.com/.well-known/api-catalog
- group: company
  title: ''
  type: Website
  url: https://www.cardlytics.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.cardlytics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://platform.cardlytics.com/
- group: docs
  title: ''
  type: APIReference
  url: https://platform.cardlytics.com/advertisers/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.cardlytics.com/advertisers/docs/api-get-started
- group: start
  title: ''
  type: Login
  url: https://platform.cardlytics.com/
- group: company
  title: ''
  type: Blog
  url: https://www.cardlytics.com/research-and-insights/browse-all-articles
- group: operate
  title: ''
  type: Support
  url: https://www.cardlytics.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cardlytics.com/master-advertiser-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cardlytics.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.cardlytics.com/trust-center
- group: auth
  title: ''
  type: Compliance
  url: https://www.cardlytics.com/trust-center
- group: other
  href: https://artifacts.apis.io/cardlytics/privacy/cardlytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardlytics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cardlytics/compliance/cardlytics-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cardlytics-compliance.yml
created: '2026-07-17'
description: 'Cardlytics is a commerce media platform that uses first-party purchase data from its financial-institution partners to help advertisers reach consumers inside banking apps with card-linked offers and measurable, closed-loop attribution. Advertisers plan, launch, and measure card-linked campaigns through Ads Manager and advertiser APIs, while banks and neobanks (publishers) embed Merchant Offers and the Cardlytics Rewards Platform into their digital channels via publisher APIs and SDKs. The company also operates the Dosh card-linked network and the Bridg offline purchase-intelligence business, giving advertisers person-level measurement across online and in-store spend. Cardlytics publishes three OpenAPI 3.0.1 definitions through its ReadMe developer hub — a Partner API for advertiser merchant and offer ingestion, reporting and a daily redemption feed; a Campaign Build API covering the Ads Manager campaign object model; and a Publisher API v2 for the bank-side rewards experience
  — alongside iOS, Android and web SDKs. Nothing is self-service: every credential is issued by an account manager under a partner agreement, and the API hosts answer 403 to anonymous callers. Cardlytics is a public company (NASDAQ: CDLX) and its platform is an enterprise, partnership-based product rather than a self-service developer API.'
finops:
- has_sources: true
  method: derived
  name: Cardlytics Finops
  primary_unit: ''
  service_category: ''
  slug: cardlytics-finops
  template: true
image: https://cdn.prod.website-files.com/647efc90c29ecb765fcd4f1a/6481aadd2b75cd4512df022a_cardlytics_open_graph_01.png
layout: provider
modified: '2026-08-12'
name: Cardlytics
nav: Providers
network: true
overview: 'Cardlytics publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Ads API, Ads Controller API, Audience Reach API, and 15 more. Tagged areas include Company, Advertising, Commerce Media, Card-Linked Offers, and Purchase Intelligence.


  The Cardlytics catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cardlytics'' developer surface includes authentication, changelog, sandbox, documentation, API reference, getting-started guide, engineering blog, and 33 more developer resources.'
plans:
- name: Cardlytics Plans Pricing
  plan_count: 0
  slug: cardlytics-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 4
  name: Cardlytics Rate Limits
  slug: cardlytics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Cardlytics API Rules
  rule_count: 49
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 8
  slug: cardlytics-rules
scopes:
- name: Cardlytics Scopes
  scope_count: 4
  slug: cardlytics-scopes
  summary_line: 4 scopes · clientCredentials/authorizationCode/custom
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 20.4
      score: 37.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.34
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 50.1
    developer_ergonomics: 57.7
    discoverability: 89.3
    operational_transparency: 50.0
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 44.4
      derived: 0
      marker_coverage: 0.0
      total: 18
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: sox
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 37.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/cardlytics/cardlytics-2026-07-25T204515.png
security:
- kind: authentication
  name: Cardlytics Authentication
  slug: cardlytics-authentication
  summary_line: oauth2/mutualTLS/http/custom-session-token · 6 schemes
- kind: domain-security
  name: Cardlytics Domain Security
  slug: cardlytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cardlytics Trust Center
  slug: cardlytics-trust-center
  summary_line: SOC 1, SOC 2, SOX
skill_count: 3
skills:
- name: Ingest merchants and offers into Cardlytics
  slug: cardlytics-ingest-merchants-and-offers
- name: Pull Cardlytics performance reports and reconcile daily redemptions
  slug: cardlytics-report-and-reconcile-redemptions
- name: Serve Cardlytics offers to a bank customer
  slug: cardlytics-serve-offers-to-a-customer
slug: cardlytics
tags:
- Company
- Advertising
- Commerce Media
- Card-Linked Offers
- Purchase Intelligence
- Financial Services
- Loyalty and Rewards
- Marketing
- Banking
- Retail Media
- Attribution
- Offers
website: https://www.cardlytics.com/
---

---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 3 published API entries'
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Schema-driven GraphQL access to CMG's live and historical ECM dataset. Per CMG's published FAQ the feed lets teams "query specific fields across deals, participants, terms and activity through a singl
  name: CMG DataLab Real-Time Feed (GraphQL API)
  slug: capital-markets-gateway-datalab-real-time-feed
- description: 'REST API for the CMG XC workflow platform. Per CMG''s published FAQ it provides "systemic support of the full ECM deal lifecycle from setup through allocation and post-trade" and "integrates with CRM, '
  name: CMG XC REST API
  slug: capital-markets-gateway-xc-rest-api
- description: Real-time event notification surface for CMG XC. Per CMG's published FAQ, "real-time event notifications are delivered via EventHub, enabling STP integration with internal trade processing and OMS pla
  name: CMG XC EventHub
  slug: capital-markets-gateway-eventhub
artifact_total: 5
asyncapis:
- description: ''
  name: Capital Markets Gateway Eventhub
  slug: capital-markets-gateway-eventhub
common:
- group: company
  title: ''
  type: Website
  url: https://cmgx.io/
- group: company
  title: ''
  type: Blog
  url: https://cmgx.io/news-insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://cmgx.io/feed/
- group: start
  title: ''
  type: SignUp
  url: https://cmgx.io/sign-up/
- group: operate
  title: ''
  type: Support
  url: https://cmgx.io/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cmgx.io/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cmgx.io/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/capital-markets-gateway
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cmg-capital-markets-gateway
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/cmgxio
- group: agent
  href: https://artifacts.apis.io/capital-markets-gateway/llms/capital-markets-gateway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/capital-markets-gateway-llms.txt
- group: design
  href: https://artifacts.apis.io/capital-markets-gateway/asyncapi/capital-markets-gateway-eventhub.yml
  title: ''
  type: Webhooks
  url: asyncapi/capital-markets-gateway-eventhub.yml
- group: design
  href: https://artifacts.apis.io/capital-markets-gateway/conformance/capital-markets-gateway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/capital-markets-gateway-conformance.yml
- group: auth
  href: https://artifacts.apis.io/capital-markets-gateway/security/capital-markets-gateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capital-markets-gateway-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/capital-markets-gateway/terms/capital-markets-gateway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/capital-markets-gateway-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/capital-markets-gateway/privacy/capital-markets-gateway-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capital-markets-gateway-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/capital-markets-gateway/eligibility/capital-markets-gateway-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/capital-markets-gateway-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/capital-markets-gateway/data-license/capital-markets-gateway-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/capital-markets-gateway-data-license.yml
coverage:
  checked: '2026-08-09'
  detail: CMG names three programmatic surfaces in its own public FAQs — a DataLab Real-Time Feed (GraphQL API), a CMG XC REST API and EventHub event notifications — but its documentation host docs.cmgx.io 302s to a Document360 knowledge base behind the id.cmgecm.com customer identity gate, so no endpoint, GraphQL SDL, OpenAPI or event catalog is reachable without an active tenant.
  evidence:
  - status: 302
    url: https://docs.cmgx.io/
  - status: 404
    url: https://cmgx.io/developers/
  - status: 404
    url: https://cmgx.io/openapi.json
  - status: 200
    url: https://cmgx.io/data-insights/
  reason: customer-only-docs
  state: gated
created: '2026-08-09'
description: Capital Markets Gateway (CMG) is a New York headquartered financial technology company that connects the buy side and the sell side across the equity capital markets (ECM) offering process. Its two products are CMG XC, a workflow-management platform carrying the full ECM deal lifecycle — offering setup, termsheet publication, a consolidated and de-duplicated order book, bookbuilding, allocations, designations and trade release — and CMG DataLab, an ECM data and analytics service spanning 20+ years and 60,000+ equity transactions across 50+ regions, with 550+ deal, structure and performance metrics per deal. CMG names three programmatic surfaces in its own public FAQs — a DataLab Real-Time Feed (GraphQL API), a CMG XC REST API covering setup through allocation and post-trade, and EventHub real-time event notifications for straight-through processing into OMS and trade-processing systems — but publishes no public API reference, endpoint or machine-readable contract for any of
  them. The documentation host redirects to a customer identity login.
image: https://cmgx.io/wp-content/uploads/2024/11/CMG_URLPreview_2024-11-06-min-1-scaled.jpg
layout: provider
modified: '2026-08-09'
name: Capital Markets Gateway
nav: Providers
network: true
overview: 'Capital Markets Gateway is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Capital Markets, Equity Capital Markets, and Market Data.


  The Capital Markets Gateway catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Capital Markets Gateway''s developer surface includes engineering blog, signup flow, support, and 15 more developer resources.'
random_paper: 17
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 20.6
      score: 18.8
      weight: 0.15
    base: 29.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.65
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 7.0
    discoverability: 69.6
    operational_transparency: 11.9
  previous_composite: 29.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/capital-markets-gateway/capital-markets-gateway-2026-10-11T184109.png
security:
- kind: domain-security
  name: Capital Markets Gateway Domain Security
  slug: capital-markets-gateway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: capital-markets-gateway
tags:
- Company
- Financial Services
- Capital Markets
- Equity Capital Markets
- Market Data
- Data Intelligence
- Workflow Management
- Investment Banking
- Fintech
website: https://cmgx.io/
---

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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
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
  score: 30.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Lighthouse Agentic Access
  operation_count: 14
  slug: lighthouse-travel-agentic-access
  summary_line: 14 operations
api_count: 1
apis:
- baseURL: https://api.mylighthouse.com/v3
  baseurl_source: declared
  description: Market demand predictions per arrival date.
  name: Lighthouse Demand API
  slug: lighthouse-travel-demand-api
- baseURL: https://api.mylighthouse.com/v3
  baseurl_source: declared
  description: List hotels, competitors, compsets, and subscribed features.
  name: Lighthouse Hotels API
  slug: lighthouse-travel-hotels-api
- baseURL: https://api.mylighthouse.com/v3
  baseurl_source: declared
  description: Forward-looking demand and search-volume insights.
  name: Lighthouse Market Insight API
  slug: lighthouse-travel-market-insight-api
- baseURL: https://api.mylighthouse.com/v3
  baseurl_source: declared
  description: List markets and linked subscriptions.
  name: Lighthouse Markets API
  slug: lighthouse-travel-markets-api
- baseURL: https://api.mylighthouse.com/v3
  baseurl_source: declared
  description: Rate parity comparisons across OTAs.
  name: Lighthouse Parity API
  slug: lighthouse-travel-parity-api
- baseURL: https://api.mylighthouse.com/v3
  baseurl_source: declared
  description: Hotel ranking positions across OTAs and ranking summaries.
  name: Lighthouse Ranking API
  slug: lighthouse-travel-ranking-api
- baseURL: https://api.mylighthouse.com/v3
  baseurl_source: declared
  description: Current and historic lowest rates, rates per room type, and raw rates across OTAs.
  name: Lighthouse Rates API
  slug: lighthouse-travel-rates-api
- baseURL: https://api.mylighthouse.com/v3
  baseurl_source: declared
  description: Aggregated review scores across OTAs.
  name: Lighthouse Reviews API
  slug: lighthouse-travel-reviews-api
artifact_total: 22
collections:
- collection_type: open
  name: Lighthouse Integration Demand API
  slug: open-lighthouse-travel-demand-api
- collection_type: open
  name: Lighthouse Integration Demand Hotels API
  slug: open-lighthouse-travel-hotels-api
- collection_type: open
  name: Lighthouse Integration API
  slug: open-lighthouse-travel-integration-api
- collection_type: open
  name: Lighthouse Integration Demand Market Insight API
  slug: open-lighthouse-travel-market-insight-api
- collection_type: open
  name: Lighthouse Integration Demand Markets API
  slug: open-lighthouse-travel-markets-api
- collection_type: open
  name: Lighthouse Integration Demand Parity API
  slug: open-lighthouse-travel-parity-api
- collection_type: open
  name: Lighthouse Integration Demand Ranking API
  slug: open-lighthouse-travel-ranking-api
- collection_type: open
  name: Lighthouse Integration Demand Rates API
  slug: open-lighthouse-travel-rates-api
common:
- group: agent
  href: https://artifacts.apis.io/lighthouse-travel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lighthouse-travel/rules/lighthouse-travel-rules.yml
  title: ''
  type: Spectral
  url: rules/lighthouse-travel-rules.yml
- group: design
  href: https://artifacts.apis.io/lighthouse-travel/vocabulary/lighthouse-travel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lighthouse-travel-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/lighthouse-travel/security/lighthouse-travel-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lighthouse-travel-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/lighthouse-travel/errors/lighthouse-travel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lighthouse-travel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lighthouse-travel/conformance/lighthouse-travel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lighthouse-travel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lighthouse-travel/llms/lighthouse-travel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lighthouse-travel-llms.txt
- group: auth
  href: https://artifacts.apis.io/lighthouse-travel/well-known/lighthouse-travel-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lighthouse-travel-help-security.txt
- group: agent
  href: https://artifacts.apis.io/lighthouse-travel/well-known/lighthouse-travel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lighthouse-travel-well-known.yml
- group: other
  href: https://artifacts.apis.io/lighthouse-travel/hosts/lighthouse-travel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lighthouse-travel-hosts.yml
- group: build
  href: https://artifacts.apis.io/lighthouse-travel/integrations/lighthouse-travel-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lighthouse-travel-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lighthouse-travel/vendors/lighthouse-travel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lighthouse-travel-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mylighthouse.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.mylighthouse.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mylighthouse.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mylighthouse.com/platform/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://dev.mylighthouse.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.to/llms.txt
- group: auth
  href: https://artifacts.apis.io/lighthouse-travel/security/lighthouse-travel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lighthouse-travel-trust-center.yml
- group: other
  href: https://artifacts.apis.io/lighthouse-travel/capabilities/lighthouse-travel-capability-edges.yml
  title: Lighthouse Business Capability Map
  type: CapabilityMap
  url: capabilities/lighthouse-travel-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lighthouse-travel/agentic-access/lighthouse-travel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lighthouse-travel-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lighthouse-travel/security/lighthouse-travel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lighthouse-travel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lighthouse-travel/security/lighthouse-travel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lighthouse-travel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lighthouse-travel/authentication/lighthouse-travel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lighthouse-travel-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.mylighthouse.com
- group: company
  title: ''
  type: About
  url: https://www.mylighthouse.com/company/about
- group: other
  title: ''
  type: DataSolutions
  url: https://www.mylighthouse.com/data-services/hotel-data-solutions
- group: other
  title: ''
  type: DeveloperSolutions
  url: https://www.mylighthouse.com/resources/blog/developer-solutions-suite-new-integration-api
- group: other
  title: ''
  type: API
  url: https://api.mylighthouse.com/
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.mylighthouse.com/
- group: company
  title: ''
  type: Partnerships
  url: https://www.mylighthouse.com/company/partnerships
- group: other
  title: ''
  type: Resources
  url: https://www.mylighthouse.com/resources
- group: company
  title: ''
  type: Blog
  url: https://www.mylighthouse.com/resources/blog
- group: other
  title: ''
  type: Insights
  url: https://www.mylighthouse.com/resources/insights
- group: other
  title: ''
  type: Events
  url: https://www.mylighthouse.com/resources/events
- group: other
  title: ''
  type: CustomerCare
  url: https://www.mylighthouse.com/company/customer-care
- group: auth
  title: ''
  type: Trust
  url: https://trust.mylighthouse.com
- group: company
  title: ''
  type: Careers
  url: https://www.mylighthouse.com/company/careers
- group: operate
  title: ''
  type: ContactSales
  url: https://www.mylighthouse.com/contact-sales
- group: start
  title: ''
  type: Login
  url: https://app.mylighthouse.com/login
- group: build
  title: ''
  type: GitHub
  url: https://github.com/OTA-Insight
- group: other
  title: ''
  type: DevTo
  url: https://dev.to/lighthouse-intelligence
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lighthouseintelligence/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@HotelRevenueManagement
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/lighthouse.intel/
- group: other
  href: https://artifacts.apis.io/lighthouse-travel/compliance/lighthouse-travel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lighthouse-travel-compliance.yml
coverage:
  checked: '2026-12-09'
  detail: Developer portal pages render via JavaScript -> no machine‑readable spec.
  evidence:
  - status: 200
    url: https://dev.mylighthouse.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25'
description: Lighthouse (formerly OTA Insight) is the commercial platform for the travel and hospitality industry, transforming data complexity into revenue growth for 80,000+ hotels across 185+ countries. Headquartered in London with offices across Europe, the Americas, and Asia-Pacific, Lighthouse combines market intelligence, business intelligence, and revenue management into a single SaaS suite. Core products include Rate Insight and Market Insight for competitive pricing and forward demand, Pricing Manager for automated revenue optimization, Benchmark Insight for Smart Compset competitive analysis, Business Intelligence for portfolio reporting, Parity Insight for distribution parity, Channel Manager for independent hotels, and newer AI products like KITT (AI receptionist) and Connect AI (ChatGPT direct-booking app). The platform processes 1.7 billion hotel rates per day across 300,000+ profiled competitor hotels. Lighthouse exposes a public, subscription-gated Integration API (api.mylighthouse.com,
  v3.1) for hotel customers and certified technology partners — covering Hotels, Markets, Rates, Demand, Ranking, Reviews, Parity, and Market Insight — and runs a partner program with 20+ named integrations including Mews, Infor, Duetto, Cendyn, Ideas, Atomize, SHR Group, and Cloudbeds. Revenue model is subscription SaaS sold by sales engagement; pricing is not published publicly.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lighthouse-travel.png
layout: provider
modified: '2026-05-25'
name: Lighthouse
nav: Providers
network: true
overview: 'Lighthouse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Demand API, Hotels API, Market Insight API, and 5 more. Tagged areas include Hospitality, Hotels, Travel, Revenue Management, and Market Intelligence.


  The Lighthouse catalog on APIs.io includes 1 Spectral governance ruleset.


  Lighthouse''s developer surface includes support, pricing, documentation, API reference, authentication, engineering blog, GitHub presence, and 39 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Lighthouse API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 1
  slug: lighthouse-travel-rules
score:
  band: developing
  composite: 47.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    base: 44.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.5
  coverage:
    artifact_dirs: 26
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 56.0
    developer_ergonomics: 41.2
    discoverability: 83.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 47.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lighthouse-travel/lighthouse-travel-2026-06-20T184520.png
security:
- kind: authentication
  name: Lighthouse Authentication
  slug: lighthouse-travel-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Lighthouse Domain Security
  slug: lighthouse-travel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lighthouse Vulnerability Disclosure
  slug: lighthouse-travel-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Lighthouse Trust Center
  slug: lighthouse-travel-trust-center
  summary_line: trust center published
slug: lighthouse-travel
tags:
- Hospitality
- Hotels
- Travel
- Revenue Management
- Market Intelligence
- Business Intelligence
- Pricing
- Rate Shopping
- Competitive Intelligence
- Distribution
- Parity
- Channel Manager
- Demand Forecasting
- Software-as-a-Service
- Artificial Intelligence
website: https://www.mylighthouse.com
---

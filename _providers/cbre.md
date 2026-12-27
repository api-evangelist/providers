---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: CBRE Agentic Access
  operation_count: 1
  slug: cbre-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.cbre.com
  baseurl_source: declared
  description: Real Estate operations
  name: CBRE Real Estate API
  slug: cbre-real-estate-api
artifact_total: 29
collections:
- collection_type: open
  name: CBRE API
  slug: open-cbre-cbre-api
- collection_type: open
  name: CBRE Real Estate API
  slug: open-cbre-real-estate-api
common:
- group: commercial
  href: https://artifacts.apis.io/cbre/plans/cbre-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cbre-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cbre/rate-limits/cbre-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cbre-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cbre/finops/cbre-finops.yml
  title: ''
  type: FinOps
  url: finops/cbre-finops.yml
- group: agent
  href: https://artifacts.apis.io/cbre/agentic-access/cbre-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cbre-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cbre/security/cbre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cbre-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cbre/authentication/cbre-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cbre-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CBRE
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cbre
- group: company
  title: ''
  type: Website
  url: https://www.cbre.com
- group: company
  title: ''
  type: About
  url: https://www.cbre.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.cbre.com/careers
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.cbre.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.cbre.com/about-us/newsroom
- group: operate
  title: ''
  type: PressReleases
  url: https://www.cbre.com/about-us/newsroom
- group: other
  title: ''
  type: Research
  url: https://www.cbre.com/insights
- group: other
  title: ''
  type: Sustainability
  url: https://www.cbre.com/services/energy-and-sustainability-solutions
- group: operate
  title: ''
  type: Contact
  url: https://www.cbre.com/about-us/culture-and-history/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cbre.com/about-us/disclaimer-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cbre.com/about-us/global-privacy-and-cookie-notice
- group: start
  title: ''
  type: Portal
  url: https://developer.cbre.com/
- group: commercial
  href: https://artifacts.apis.io/cbre/terms/cbre-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cbre-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cbre/privacy/cbre-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cbre-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cbre/eligibility/cbre-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cbre-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cbre/ai-preferences/cbre-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cbre-ai-preferences.yml
created: '2026-03-21'
description: 'CBRE Group, Inc. (NYSE: CBRE) is the world''s largest commercial real estate services and investment firm, with 155,000 professionals across 500+ offices in 100+ countries. CBRE provides advisory and transaction, project management, property management, valuation, investment management, and consulting services. Its technology arm publishes developer APIs through developer.cbre.com that expose property, analytics, and facilities data to partners.'
features:
- name: Property Search
- name: Listing Management
- name: Lease Administration
- name: Market Analytics
- name: Valuation
- name: Facilities Management
- name: Work Order Management
- name: Space Utilization
- name: Investment Management
- name: Transaction Services
- name: Portfolio Reporting
- name: Sustainability Metrics
finops:
- has_sources: true
  method: generated
  name: CBRE Finops
  primary_unit: ''
  service_category: Commercial Real Estate Services
  slug: cbre-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cbre.png
layout: provider
modified: '2026-05-19'
name: CBRE
nav: Providers
network: true
overview: 'CBRE publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Real Estate API. Tagged areas include Analytics, Commercial Real Estate, Facilities Management, Fortune 500, and Investment Management.


  The CBRE catalog on APIs.io includes 1 Spectral governance ruleset.


  CBRE''s developer surface includes authentication, developer portal, and 22 more developer resources.'
plans:
- name: CBRE Plans Pricing
  plan_count: 1
  slug: cbre-plans-pricing
press:
- date: ''
  title: CBRE chooses AI veteran to fill new C-suite role
  url: https://www.costar.com/article/401170000/cbre-creates-c-level-role-adds-leader-with-ai-history
- date: ''
  title: Investment in artificial intelligence is fueling office demand ...
  url: https://www.facebook.com/foxsanantonio/posts/investment-in-artificial-intelligence-is-fueling-office-demand-in-a-handful-of-t/1383861323789368/
- date: ''
  title: CBRE Investment Management's AI-Enhanced Data ...
  url: https://www.cbreim.com/press-releases/cbreim-ai-enhanced-data-collection-global-real-estate-secondaries-excess-us23-billion-annually
- date: ''
  title: CBRE Deepens AI And Data Center Push As Valuation ...
  url: https://finance.yahoo.com/news/cbre-deepens-ai-data-center-210925799.html
- date: ''
  title: Companies Add Artificial Intelligence Expertise with ...
  url: https://www.cbre.com/press-releases/companies-add-artificial-intelligence-expertise-with-specialized-jobs-skills-amid-slower-tech-talent
random_paper: 12
rate_limits:
- limit_count: 1
  name: CBRE Rate Limits
  slug: cbre-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: CBRE API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: cbre-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 36.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.97
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/cbre/cbre-2026-06-20T174059.png
security:
- kind: authentication
  name: CBRE Authentication
  slug: cbre-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CBRE Domain Security
  slug: cbre-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cbre
tags:
- Analytics
- Commercial Real Estate
- Facilities Management
- Fortune 500
- Investment Management
- Property Management
- Real Estate
- Valuation
use_cases:
- name: Corporate Real Estate Portfolio Management
- name: Commercial Property Marketing
- name: Facilities Operations
- name: Lease Accounting (ASC 842 / IFRS 16)
- name: Investment Fund Reporting
- name: Workplace Occupancy Analytics
- name: Market Research and Forecasting
website: https://www.cbre.com
---

---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Access Bloomberg ESG scores, environmental metrics, social indicators, and governance data for thousands of publicly listed companies globally. Data sourced directly from company disclosures and stand
  name: Bloomberg ESG Data API
  slug: esg-data-api
- description: Access physical and transition climate risk data, carbon emissions data, TCFD-aligned metrics, and scenario analysis tools through Bloomberg's climate data solutions.
  name: Bloomberg Climate Data API
  slug: climate-data-api
- description: Comprehensive data on green, social, sustainability, and sustainability-linked bonds including use of proceeds, certifications, and post-issuance reporting aligned to ICMA principles.
  name: Bloomberg Green Bond Data
  slug: green-bond-data
artifact_total: 19
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-esg-products/well-known/bloomberg-esg-products-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-esg-products-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-esg-products/well-known/bloomberg-esg-products-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-esg-products-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-esg-products/well-known/bloomberg-esg-products-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-esg-products-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-esg-products/hosts/bloomberg-esg-products-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-esg-products-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-esg-products/vendors/bloomberg-esg-products-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-esg-products-vendors.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-esg-products/packages/bloomberg-esg-products-packages.yml
  title: ''
  type: SDKs
  url: packages/bloomberg-esg-products-packages.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-esg-products/packages/bloomberg-esg-products-packages.yml
  title: ''
  type: Packages
  url: packages/bloomberg-esg-products-packages.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-esg-products/security/bloomberg-esg-products-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-esg-products-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-esg-products/plans/bloomberg-esg-products-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-esg-products-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-esg-products/rate-limits/bloomberg-esg-products-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-esg-products-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-esg-products/finops/bloomberg-esg-products-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-esg-products-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: auth
  href: https://artifacts.apis.io/bloomberg-esg-products/security/bloomberg-esg-products-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-esg-products-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bloomberg.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-esg-products/terms/bloomberg-esg-products-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-esg-products-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-esg-products/eligibility/bloomberg-esg-products-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-esg-products-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-esg-products/ai-preferences/bloomberg-esg-products-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-esg-products-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-esg-products/data-license/bloomberg-esg-products-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-esg-products-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: developer.bloomberg.com renders only a WISP "Log In" link and data.bloomberg.com is the login-only Bloomberg Enterprise Access Point, so the BLPAPI/Data License reference behind ESG data is readable only by licensed customers; www.bloomberg.com product pages also answered our crawler with an "Are you a robot?" 403.
  evidence:
  - status: 200
    url: https://developer.bloomberg.com/
  - status: 200
    url: https://data.bloomberg.com/
  - status: 401
    url: https://api.bloomberg.com/mcp
  - status: 403
    url: https://www.bloomberg.com/professional/solution/esg-data/
  reason: customer-only-docs
  state: gated
created: '2024-01-01'
description: Bloomberg ESG Products provide environmental, social, and governance data, analytics, and scores to help investors assess sustainability risks and opportunities. Bloomberg collects ESG data from thousands of companies globally, offering ESG scores, climate data, green bond data, and sustainable finance analytics through the Bloomberg Terminal and API.
features:
- description: Standardized ESG scores for thousands of companies based on disclosed data.
  name: ESG Scores
- description: Carbon emissions, water usage, energy consumption, and waste data.
  name: Environmental Metrics
- description: Employee relations, diversity metrics, health and safety, and community data.
  name: Social Indicators
- description: Board composition, executive compensation, shareholder rights, and audit data.
  name: Governance Data
- description: Physical and transition climate risk metrics aligned to TCFD framework.
  name: Climate Risk Analytics
- description: Green bond, social bond, and sustainability-linked loan data.
  name: Sustainable Finance Data
finops:
- has_sources: false
  method: generated
  name: Bloomberg ESG Products Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-esg-products-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-esg-products.png
layout: provider
modified: '2026-09-16'
name: Bloomberg ESG Products
nav: Providers
network: true
overview: 'Bloomberg ESG Products is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include ESG, Sustainability, Environmental Data, Social Data, and Governance Data.


  Bloomberg ESG Products'' developer surface includes developer portal, documentation, support, and 21 more developer resources.'
plans:
- name: Bloomberg ESG Products Plans Pricing
  plan_count: 3
  slug: bloomberg-esg-products-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Bloomberg ESG Products Rate Limits
  slug: bloomberg-esg-products-rate-limits
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 22.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.18
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 24.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-esg-products/bloomberg-esg-products-2026-06-20T173426.png
security:
- kind: domain-security
  name: Bloomberg ESG Products Domain Security
  slug: bloomberg-esg-products-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg ESG Products Vulnerability Disclosure
  slug: bloomberg-esg-products-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-esg-products
tags:
- ESG
- Sustainability
- Environmental Data
- Social Data
- Governance Data
- Climate Data
- Bloomberg
use_cases:
- description: Integrate ESG factors into investment analysis and portfolio construction.
  name: ESG Integration
- description: Support SFDR, EU Taxonomy, and other ESG regulatory reporting requirements.
  name: Regulatory Reporting
- description: Use ESG data to support shareholder engagement and proxy voting decisions.
  name: Stewardship and Engagement
- description: Develop ESG-linked financial products and indices.
  name: Sustainable Product Development
- description: Assess and disclose climate-related financial risks in portfolios.
  name: Climate Risk Assessment
website: https://bloomberg.com
---

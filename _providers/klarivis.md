---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/klarivis/security/klarivis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/klarivis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://klarivis.com/
- group: other
  title: ''
  type: ProductOverview
  url: https://klarivis.com/klarivis-advantage/
- group: operate
  title: ''
  type: Support
  url: https://support.klarivis.com/support/home
- group: company
  title: ''
  type: Blog
  url: https://klarivis.com/insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://klarivis.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://klarivis.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://klarivis.com/cookie-policy/
- group: operate
  title: ''
  type: Contact
  url: https://klarivis.com/contact/
- group: start
  title: ''
  type: Demo
  url: https://klarivis.com/schedule-a-demo/
- group: company
  title: ''
  type: Careers
  url: https://klarivis.com/careers/
- group: company
  title: ''
  type: About
  url: https://klarivis.com/company/
- group: other
  title: ''
  type: Leadership
  url: https://klarivis.com/our-leadership/
- group: other
  title: ''
  type: CaseStudies
  url: https://klarivis.com/success-stories/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/klarivis
- group: auth
  href: https://artifacts.apis.io/klarivis/security/klarivis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/klarivis-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/klarivis/security/klarivis-trust-center.yml
  title: ''
  type: Compliance
  url: security/klarivis-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/klarivis/llms/klarivis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/klarivis-llms.txt
- group: commercial
  href: https://artifacts.apis.io/klarivis/plans/klarivis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/klarivis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/klarivis/rate-limits/klarivis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/klarivis-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/klarivis/privacy/klarivis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/klarivis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/klarivis/compliance/klarivis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/klarivis-compliance.yml
coverage:
  checked: '2026-08-23'
  detail: KlariVis sells a login-only banking analytics dashboard to community banks and credit unions and publishes no developer surface at all — api., docs. and developer.klarivis.com are NXDOMAIN, the WordPress site's own page sitemap lists no API or integrations page, and core-system integration is done by the KlariVis implementation team during onboarding rather than through published credentials.
  evidence:
  - status: 404
    url: https://klarivis.com/openapi.json
  - status: 404
    url: https://klarivis.com/.well-known/api-catalog
  - status: 200
    url: https://klarivis.com/page-sitemap.xml
  - status: 200
    url: https://support.klarivis.com/support/solutions
  reason: no-developer-program
  state: none
created: '2026-08-23'
description: 'KlariVis is an enterprise data analytics platform built for community banks and credit unions by former community bankers. It ingests data nightly from a financial institution''s core and ancillary systems into a secure Microsoft Azure data warehouse, then aggregates and visualizes it through role-based interactive dashboards covering deposits, loans, transactional intelligence, profitability and funds transfer pricing, plus a Report Builder for bespoke charts and reports. The company was founded in 2019 in Roanoke, Virginia by Kim Snyder, raised an $11M Series B led by Blueprint Equity in January 2024, and serves 100+ financial institutions. KlariVis is a consumer of core banking APIs rather than a publisher of one: it operates no public developer program, publishes no API documentation or machine-readable contract, and integration work is handled through its implementation team.'
image: https://klarivis.com/wp-content/uploads/2024/05/Klarivis_logo_color_w_partial-K-KO.png
layout: provider
modified: '2026-08-23'
name: KlariVis
nav: Providers
network: true
overview: 'KlariVis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Financial Services, Data Analytics, and Business Intelligence.


  KlariVis'' developer surface includes support, engineering blog, and 20 more developer resources.'
plans:
- name: KlariVis Plans Pricing
  plan_count: 0
  slug: klarivis-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: KlariVis Rate Limits
  slug: klarivis-rate-limits
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 20.4
      score: 8.6
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.59
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/klarivis/klarivis-2026-09-02T150107.png
security:
- kind: domain-security
  name: KlariVis Domain Security
  slug: klarivis-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: KlariVis Vulnerability Disclosure
  slug: klarivis-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: KlariVis Trust Center
  slug: klarivis-trust-center
  summary_line: SOC 2 Type 2
slug: klarivis
tags:
- Company
- Banking
- Financial Services
- Data Analytics
- Business Intelligence
- Community Banking
- Credit Union
- Dashboards
- Reporting
- Data Warehouse
website: https://klarivis.com/
---

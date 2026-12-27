---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    markdown_negotiation: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/fractal-analytics/security/fractal-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fractal-analytics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fractal-analytics/llms/fractal-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fractal-analytics-llms.txt
- group: company
  title: ''
  type: Website
  url: https://fractal.ai/
- group: company
  title: ''
  type: About
  url: https://fractal.ai/about-us/
- group: other
  title: ''
  type: Products
  url: https://fractal.ai/products/
- group: other
  title: ''
  type: Solutions
  url: https://fractal.ai/solutions/
- group: company
  title: ''
  type: Blog
  url: https://fractal.ai/blog/
- group: company
  title: ''
  type: Press
  url: https://fractal.ai/about-us/media/
- group: company
  title: ''
  type: Partners
  url: https://fractal.ai/partnerships-and-alliances/
- group: other
  title: ''
  type: Team
  url: https://fractal.ai/about-us/leadership-team/
- group: company
  title: ''
  type: Careers
  url: https://fractal.ai/careers/
- group: company
  title: ''
  type: Investors
  url: https://fractal.ai/investor-relations/
- group: operate
  title: ''
  type: Contact
  url: https://fractal.ai/contact-us/
- group: operate
  title: ''
  type: Support
  url: https://fractal.ai/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fractal.ai/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://fractal.ai/policy/termsofuse/
- group: learn
  title: ''
  type: Youtube
  url: https://www.youtube.com/@fractalai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fractal-analytics/
- group: commercial
  href: https://artifacts.apis.io/fractal-analytics/terms/fractal-analytics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fractal-analytics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fractal-analytics/privacy/fractal-analytics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fractal-analytics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fractal-analytics/eligibility/fractal-analytics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fractal-analytics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fractal-analytics/data-license/fractal-analytics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fractal-analytics-data-license.yml
created: '2026-08-04'
description: 'Fractal Analytics Limited (fractal.ai) is an enterprise artificial intelligence services and products company founded in 2000, headquartered in New York with a large delivery footprint in India and roughly 5,000 employees across 18 global locations. Fractal sells AI consulting, data engineering, decision-science and design services to Fortune 500 clients in consumer packaged goods, retail, healthcare and life sciences, technology/media/telecom, financial services, insurance and industrials, and builds products on top of that practice — most notably Cogentiq, its enterprise agentic AI platform (with MCP and agent gateways, low-code agent builder and pre-built domain agents), LLM Studio, and consumer/vertical brands including Flyfish, Asper.ai, Kalaido.ai, Vaidya.ai and iqigai. The company listed on the NSE and BSE under the symbol FRACTAL in February 2026. Its API surface is delivered inside client engagements and gated product tenants rather than through a public developer
  program: as of this profiling pass Fractal publishes no public developer portal, no OpenAPI or other machine-readable API contract, and no hosted MCP server or A2A agent card.'
image: https://fractal.ai/docs/Logos/fractal-analytics-logo.png
layout: provider
modified: '2026-08-04'
name: Fractal Analytics
nav: Providers
network: true
overview: 'Fractal Analytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Analytics, Data Engineering, and Consulting.


  Fractal Analytics'' developer surface includes engineering blog, support, YouTube channel, and 19 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 12.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.6
  coverage:
    artifact_dirs: 11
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
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fractal-analytics/fractal-analytics-2026-08-07T165431.png
security:
- kind: domain-security
  name: Fractal Analytics Domain Security
  slug: fractal-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fractal-analytics
tags:
- Company
- Artificial Intelligence
- Analytics
- Data Engineering
- Consulting
- AI Agents
- Enterprise AI
- Machine Learning
- Decision Intelligence
- Professional Services
website: https://fractal.ai/
---

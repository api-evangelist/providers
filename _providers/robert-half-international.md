---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/robert-half-international/security/robert-half-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robert-half-international-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.roberthalf.com
- group: company
  title: ''
  type: Jobs
  url: https://www.roberthalf.com/us/en/jobs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.roberthalf.com/us/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.roberthalf.com/us/en/terms-of-use
- group: company
  title: ''
  type: Blog
  url: https://www.roberthalf.com/us/en/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/robert-half-international
- group: other
  title: ''
  type: Protiviti
  url: https://www.protiviti.com
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/robert-half-international/refs/heads/main/json-ld/robert-half-international-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/robert-half-international/refs/heads/main/vocabulary/robert-half-international-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/robert-half-international/privacy/robert-half-international-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/robert-half-international-privacy-policy.yml
created: '2026-03-24'
description: Robert Half International is the world's first and largest specialized staffing and talent solutions firm. Founded in 1948, it provides contract, temporary, and permanent placement solutions across finance and accounting, technology, marketing, legal, and administrative fields. The company is the parent of Protiviti, a global consulting firm. Robert Half does not publicly expose a developer API; integration is available through partner programs and ATS ecosystem connectors. Listed in the Fortune 500.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/robert-half-international.png
jsonld:
- class_count: 27
  name: Robert Half International Context
  property_count: 0
  slug: robert-half-international-context
layout: provider
modified: '2026-05-02'
name: Robert Half International
nav: Providers
network: true
overview: 'Robert Half International is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Staffing, Recruiting, Human Resources, Talent Acquisition, and Finance.


  The Robert Half International catalog on APIs.io includes 1 JSON-LD context.


  Robert Half International''s developer surface includes engineering blog and 10 more developer resources.'
press:
- date: ''
  title: Robert Half International (NYSE:RHI) Stock Price News
  url: https://stocklight.com/stocks/us/nyse-rhi/robert-half-international
- date: ''
  title: 'Earnings call transcript: Robert Half Q1 2026 beats EPS ...'
  url: https://ca.investing.com/news/stock-market-news/earnings-call-transcript-robert-half-q1-2026-beats-eps-forecast-stock-dips-93CH-4584595
- date: ''
  title: Robert Half News and Press Releases
  url: https://www.prnewswire.com/news/robert-half/?page=26
- date: ''
  title: 2025 Annual Report
  url: https://www.roberthalf.com/content/dam/roberthalf/documents/us/en/indexed/investor-center/2025-robert-half-annual-report-0426.pdf
- date: ''
  title: Annual Report
  url: https://www.roberthalf.com/content/dam/roberthalf/documents/us/en/indexed/investor-center/Robert%20Half_2023%20Annual%20Report.pdf
random_paper: 35
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 18.8
      score: 10.6
      weight: 0.15
    base: 12.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.96
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/robert-half-international/robert-half-international-2026-06-20T193138.png
security:
- kind: domain-security
  name: Robert Half International Domain Security
  slug: robert-half-international-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: robert-half-international
tags:
- Staffing
- Recruiting
- Human Resources
- Talent Acquisition
- Finance
- Technology
- Fortune 1000
website: https://www.roberthalf.com
---

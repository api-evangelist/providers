---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: distinct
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
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Prudential Financial Agentic Access
  operation_count: 3
  slug: prudential-financial-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://developer.apis.prudential.com
  baseurl_source: declared
  description: Financial account operations
  name: Prudential Financial Accounts API
  slug: prudential-financial-accounts-api
- baseURL: https://developer.apis.prudential.com
  baseurl_source: declared
  description: Retirement plan operations
  name: Prudential Financial Retirement API
  slug: prudential-financial-retirement-api
artifact_total: 11
collections:
- collection_type: open
  name: Prudential Financial Developer Accounts API
  slug: open-prudential-financial-accounts-api
- collection_type: open
  name: Prudential Financial Developer API
  slug: open-prudential-financial-developer-api
- collection_type: open
  name: Prudential Financial Developer Accounts Retirement API
  slug: open-prudential-financial-retirement-api
common:
- group: commercial
  href: https://artifacts.apis.io/prudential-financial/plans/prudential-financial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prudential-financial-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prudential-financial/rate-limits/prudential-financial-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prudential-financial-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prudential-financial/finops/prudential-financial-finops.yml
  title: ''
  type: FinOps
  url: finops/prudential-financial-finops.yml
- group: agent
  href: https://artifacts.apis.io/prudential-financial/agentic-access/prudential-financial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prudential-financial-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/prudential-financial/security/prudential-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prudential-financial-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/prudential-financial
- group: company
  title: ''
  type: Website
  url: https://www.prudential.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.prudential.com/llms.txt
created: '2026-03-21'
description: Prudential Financial, Inc. is a global financial services company offering insurance, retirement planning, investment management, and other financial products and services. Founded in 1875 and headquartered in Newark, New Jersey, the company serves individual and institutional customers worldwide.
finops:
- has_sources: true
  method: generated
  name: Prudential Financial Finops
  primary_unit: ''
  service_category: Insurance
  slug: prudential-financial-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prudential-financial.png
layout: provider
modified: '2026-05-19'
name: Prudential Financial
nav: Providers
network: true
overview: 'Prudential Financial publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Accounts API and Retirement API. Tagged areas include Annuities, Financial Services, Insurance, Retirement, and Fortune 100.


  The Prudential Financial catalog on APIs.io includes 1 Spectral governance ruleset.'
plans:
- name: Prudential Financial Plans Pricing
  plan_count: 1
  slug: prudential-financial-plans-pricing
press:
- date: ''
  title: 'AI in Action: Five questions to help employers cut through ...'
  url: https://www.prudential.com/employers/group-insurance/industry-insights/ai-in-action-five-questions
- date: ''
  title: Prudential Advisors Enhances Advisor Leads Program with ...
  url: https://www.prnewswire.com/news-releases/prudential-advisors-enhances-advisor-leads-program-with-ai-and-data-science-302663778.html
- date: ''
  title: Prudential Financial Leverages AI for Customer Acquisition
  url: https://www.linkedin.com/posts/jamiecuffe_ai-agents-are-handling-hundreds-of-thousands-activity-7402343553928024066-H01B
- date: ''
  title: AI at Prudential Amplifying human potential to better serve ...
  url: https://news.prudential.com/us-en/latest-news/prudential-news/2026/q2/AI-at-Prudential-Amplifying-human-potential-to-better-serve-our-customers
- date: ''
  title: Artificial Intelligence at Prudential - Two Use Cases
  url: https://emerj.com/artificial-intelligence-at-prudential/
random_paper: 18
rate_limits:
- limit_count: 1
  name: Prudential Financial Rate Limits
  slug: prudential-financial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Prudential Financial API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: prudential-financial-rules
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 25.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.11
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/prudential-financial/prudential-financial-2026-10-11T192229.png
security:
- kind: domain-security
  name: Prudential Financial Domain Security
  slug: prudential-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prudential-financial
tags:
- Annuities
- Financial Services
- Insurance
- Retirement
- Fortune 100
website: https://www.prudential.com/
---

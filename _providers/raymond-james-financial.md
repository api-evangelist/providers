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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/raymond-james-financial/security/raymond-james-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raymond-james-financial-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/raymond-james-financial-inc-
- group: company
  title: ''
  type: Website
  url: https://www.raymondjames.com
- group: start
  title: ''
  type: Portal
  url: https://clientaccess.rjf.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.raymondjames.com/legal-notices/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.raymondjames.com/legal-notices/website-terms-of-use
created: '2026-03-21'
description: Raymond James Financial is a diversified financial services holding company headquartered in St. Petersburg, Florida, providing investment banking, wealth management, capital markets, asset management, and banking services to individuals, corporations, and municipalities. With more than 7,100 financial advisors serving approximately 3 million client accounts and total client assets exceeding $637 billion, Raymond James is a Fortune 500 firm and one of the largest independent broker-dealers in the United States. The company offers client-facing portals and mobile apps for account management and reporting but does not publish a general-purpose public developer API or machine-readable specification at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/raymond-james-financial.png
layout: provider
modified: '2026-05-02'
name: Raymond James Financial
nav: Providers
network: true
overview: 'Raymond James Financial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Asset Management, Banking, Brokerage, Capital Markets, and Financial Services.


  Raymond James Financial''s developer surface includes developer portal and 5 more developer resources.'
press:
- date: ''
  title: Raymond James hires David Solganik as head of AI strategy
  url: https://www.raymondjames.com/advisor-opportunities/press-releases/2025/09/08/raymond-james-hires-david-solganik-as-head-of-ai-strategy
- date: ''
  title: '* - Washington, DC Branch of Raymond James'
  url: https://www.raymondjames.com/washington-dc-branch/about-us/press-releases/2025/05/15/raymond-james-expands-service-focused-technology-investment-with-zoom-ai-companion
- date: ''
  title: AI Search
  url: https://www.raymondjames.com/advisor-opportunities/press-releases/2025/04/17/raymond-james-invests-in-service-excellence-with-proprietary-generative-ai-search
- date: ''
  title: Raymond James launches proprietary digital AI agent ...
  url: https://www.raymondjames.com/news-and-media/press-releases/2026/01/27/raymond-james-launches-proprietary-digital-ai-agent-to-bolster-operational-excellence
- date: ''
  title: A proprietary artificial intelligence (AI) agent, dubbed Rai ...
  url: https://www.facebook.com/RaymondJames/posts/a-proprietary-artificial-intelligence-ai-agent-dubbed-rai-will-deliver-enhanced-/1312009590958420/
random_paper: 33
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    base: 8.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.18
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/raymond-james-financial/raymond-james-financial-2026-06-20T192618.png
security:
- kind: domain-security
  name: Raymond James Financial Domain Security
  slug: raymond-james-financial-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: raymond-james-financial
tags:
- Asset Management
- Banking
- Brokerage
- Capital Markets
- Financial Services
- Fortune 500
- Investment Banking
- Investment Management
- Wealth Management
website: https://www.raymondjames.com
---

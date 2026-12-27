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
  href: https://artifacts.apis.io/atb-financial/security/atb-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atb-financial-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/atb-financial/llms/atb-financial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atb-financial-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.atb.com
- group: company
  title: ''
  type: About
  url: https://www.atb.com/about/
- group: company
  title: ''
  type: Blog
  url: https://www.atb.com/personal/good-advice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atb.com/company/privacy-and-security/
- group: operate
  title: ''
  type: Support
  url: https://www.atb.com/resources/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ATBFinancial
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atb-financial
- group: other
  href: https://artifacts.apis.io/atb-financial/privacy/atb-financial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atb-financial-privacy-policy.yml
created: '2026-07-23'
description: ATB Financial (formerly Alberta Treasury Branches) is a financial institution and Crown corporation wholly owned by the Government of Alberta, established in 1938 and operating under the provincial ATB Financial Act rather than the federal Bank Act. Headquartered in Edmonton, it is Alberta's largest home-grown financial institution and the largest public bank in North America, with roughly C$64 billion in assets, more than 800,000 customers, about 5,000 team members, and 300+ branches and agencies across the province; deposits are guaranteed by the Province of Alberta rather than covered by CDIC. On the open-finance front, ATB does NOT operate a public first-party developer portal or documented public API surface (developer.atb.com returns HTTP 404), and Canada's federal Consumer-Driven Banking framework (legislated in Budget 2024 and the Fall Economic Statement 2024, with the FCAC as overseer) is not yet operational. Consumer financial-data access to ATB today is therefore
  voluntary and aggregator-mediated — reached through third-party aggregators such as Finicity (by Mastercard) and Flinks rather than a direct bank API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: ATB Financial
nav: Providers
network: true
overview: 'ATB Financial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Alberta, and Crown Corporation.


  ATB Financial''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 20.4
      score: 6.6
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.05
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atb-financial/atb-financial-2026-07-25T201528.png
security:
- kind: domain-security
  name: ATB Financial Domain Security
  slug: atb-financial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atb-financial
tags:
- Financial Services
- Banking
- Canada
- Alberta
- Crown Corporation
- Public Bank
- Open Banking
- Consumer-Driven Banking
website: https://www.atb.com
---

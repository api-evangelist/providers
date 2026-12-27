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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.standard.com/
- group: auth
  href: https://artifacts.apis.io/stancorp-financial-group/security/stancorp-financial-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stancorp-financial-group-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.standard.com/
- group: company
  title: ''
  type: About
  url: https://www.standard.com/get-to-know-standard/our-story
- group: company
  title: ''
  type: Investor Relations
  url: https://www.standard.com/get-to-know-standard/investor-relations/corporate-profile
- group: company
  title: ''
  type: Blog
  url: https://www.standard.com/get-to-know-standard/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://www.standard.com/group-benefits
- group: docs
  title: ''
  type: Documentation
  url: https://www.standard.com/retirement-plans
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-standard/
created: '2026-03-24'
description: StanCorp Financial Group, Inc. (doing business as The Standard) is an insurance and financial services company headquartered in Portland, Oregon, and a wholly-owned subsidiary of Meiji Yasuda Life Insurance Company since 2016. Founded in 1906, The Standard offers group and individual disability insurance, group life and accidental death and dismemberment insurance, group dental and group vision insurance, absence management services, retirement plans, individual annuities, and commercial mortgage loan origination. The Standard does not offer a public developer API. Employer and benefits administrator integrations are managed through EDI and proprietary data exchange channels.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stancorp-financial-group.png
jsonld:
- class_count: 24
  name: Stancorp Financial Group Context
  property_count: 2
  slug: stancorp-financial-group-context
layout: provider
modified: '2026-05-02'
name: StanCorp Financial Group
nav: Providers
network: true
overview: 'StanCorp Financial Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Benefits Administration, Disability Insurance, Employee Benefits, Financial Services, and Insurance.


  The StanCorp Financial Group catalog on APIs.io includes 1 JSON-LD context.


  StanCorp Financial Group''s developer surface includes developer portal, engineering blog, documentation, and 6 more developer resources.'
press:
- date: ''
  title: The Standard Names Porter Orr Second Vice President ...
  url: https://www.standard.com/get-to-know-standard/newsroom/press-releases/standard-names-porter-orr-second-vice-president-artificial-intelligence
- date: ''
  title: The Standard – Funding, Valuation, Investors, News
  url: https://o.parsers.vc/startup/standard.com/
- date: ''
  title: The Standard Names Porter Orr Second Vice President ...
  url: https://www.businesswire.com/news/home/20240429261921/en/The-Standard-Names-Porter-Orr-Second-Vice-President-of-Artificial-Intelligence-Strategy-and-Development
- date: ''
  title: The Standard
  url: https://www.reinsurancene.ws/tag/the-standard/
- date: ''
  title: Artificial Intelligence at The Standard
  url: https://www.standard.com/get-to-know-standard/legal-privacy/artificial-intelligence
random_paper: 14
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 16.6
      score: 7.2
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stancorp-financial-group/stancorp-financial-group-2026-10-11T192840.png
security:
- kind: domain-security
  name: StanCorp Financial Group Domain Security
  slug: stancorp-financial-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stancorp-financial-group
tags:
- Benefits Administration
- Disability Insurance
- Employee Benefits
- Financial Services
- Insurance
- Life Insurance
- Retirement Plans
website: https://www.standard.com/
---

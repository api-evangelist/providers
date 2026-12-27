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
- group: auth
  href: https://artifacts.apis.io/trueblue/security/trueblue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trueblue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trueblue.com/
- group: other
  title: ''
  type: Workforce Solutions
  url: https://www.trueblue.com/workforce-solutions/
- group: company
  title: ''
  type: Investor Relations
  url: https://investor.trueblue.com/
- group: other
  title: ''
  type: PeopleReady
  url: https://www.peopleready.com/
- group: other
  title: ''
  type: PeopleScout
  url: https://www.peoplescout.com/
- group: operate
  title: ''
  type: JobStack App
  url: https://www.peopleready.com/jobstack/
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/trueblue/refs/heads/main/json-ld/trueblue-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/trueblue/refs/heads/main/vocabulary/trueblue-vocabulary.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trueblue-inc
- group: company
  title: ''
  type: Blog
  url: https://www.trueblue.com/feed/
created: '2026-03-16'
description: 'TrueBlue (NYSE: TBI) is a leading provider of workforce solutions and specialized talent services. TrueBlue connects people and work through three operating segments: PeopleReady (industrial staffing), PeopleScout (RPO and talent advisory), and Staff Management | SMX (managed staffing). TrueBlue''s digital platforms include JobStack for on-demand industrial staffing and Affinix for recruitment process outsourcing.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trueblue.png
jsonld:
- class_count: 19
  name: Trueblue Context
  property_count: 3
  slug: trueblue-context
layout: provider
modified: '2026-05-03'
name: TrueBlue
nav: Providers
network: true
overview: 'TrueBlue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Human Resources, Staffing, Talent Acquisition, Workforce Management, and Workforce Solutions.


  The TrueBlue catalog on APIs.io includes 1 JSON-LD context.


  TrueBlue''s developer surface includes engineering blog and 10 more developer resources.'
press:
- date: ''
  title: TrueBlue's PeopleReady Launches AI-Enabled Bill Rate ...
  url: https://www.businesswire.com/news/home/20251210186906/en/TrueBlues-PeopleReady-Launches-AI-Enabled-Bill-Rate-Feature-in-JobStack-App-for-Faster-Smarter-Staffing-Decisions
- date: ''
  title: EHS Announces Three Highly Qualified Director Nominees ...
  url: https://www.prnewswire.com/news-releases/ehs-announces-three-highly-qualified-director-nominees-for-election-to-trueblue-board-302655746.html
- date: ''
  title: FORM 8-K - TrueBlue Investors
  url: https://investor.trueblue.com/sec-filings/all-sec-filings/content/0000768899-25-000041/0000768899-25-000041.pdf
- date: ''
  title: AI Software Pharma & Life Science News
  url: https://truebluecorp.com/en/the-traibe/p4
- date: ''
  title: TrueBlue's PeopleScout Advances Proprietary Talent Tech ...
  url: https://investor.trueblue.com/news-events/press-releases/detail/403/trueblues-peoplescout-advances-proprietary-talent-tech
random_paper: 32
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 18.8
      score: 8.0
      weight: 0.15
    base: 8.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.84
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trueblue/trueblue-2026-06-20T195751.png
security:
- kind: domain-security
  name: TrueBlue Domain Security
  slug: trueblue-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trueblue
tags:
- Human Resources
- Staffing
- Talent Acquisition
- Workforce Management
- Workforce Solutions
- Fortune 1000
website: https://www.trueblue.com/
---

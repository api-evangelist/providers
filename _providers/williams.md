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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Transco Nominations API enables natural gas shippers to submit, modify, and track pipeline transportation nominations on the Transco pipeline system via the 1Line electronic bulletin board portal.
  name: Transco Nominations API
  slug: transco-nominations
- description: 'Northwest Pipeline is a major interstate natural gas pipeline operated by Williams, providing electronic bulletin board access for nominations and capacity management on the Northwest Pipeline system '
  name: Northwest Pipeline EBB
  slug: northwest-pipeline
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/williams/plans/williams-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/williams-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/williams/rate-limits/williams-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/williams-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/williams/finops/williams-finops.yml
  title: ''
  type: FinOps
  url: finops/williams-finops.yml
- group: auth
  href: https://artifacts.apis.io/williams/security/williams-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/williams-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.williams.com
- group: start
  title: ''
  type: Portal
  url: https://www.williams.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.williams.com/pipeline/transco/
- group: start
  title: ''
  type: CustomerPortal
  url: https://www.1line.williams.com/Transco/index.html
- group: other
  title: ''
  type: ElectronicBulletinBoard
  url: https://www.williams.com/our-company/customer-electronic-bulletin-boards/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.williams.com
- group: other
  title: ''
  type: Sustainability
  url: https://www.williams.com/sustainability/
- group: other
  title: ''
  type: PowerInnovation
  url: https://www.williams.com/power-innovation/
- group: other
  title: ''
  type: Operations
  url: https://www.williams.com/our-company/operations/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/williams-company
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.williams.com
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/williams/refs/heads/main/json-ld/williams-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/williams/refs/heads/main/vocabulary/williams-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://www.williams.com/feed/
- group: start
  title: ''
  type: Portal
  url: https://www.williams.com/customers/
created: '2026-05-03'
description: Williams Companies is a Fortune 500 energy infrastructure company that operates approximately 33,000 miles of natural gas pipeline infrastructure, moving roughly one-third of the nation's natural gas. The company's flagship Transco pipeline system spans 10,000 miles from south Texas to New York City and is the nation's largest-volume natural gas pipeline. Williams provides pipeline transportation, gathering, processing, and storage services across key natural gas supply basins and serves utilities, power generators, industrial customers, and local distribution companies across the United States.
finops:
- has_sources: true
  method: generated
  name: Williams Companies Finops
  primary_unit: ''
  service_category: Energy Infrastructure
  slug: williams-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/williams.png
jsonld:
- class_count: 14
  name: Williams Context
  property_count: 16
  slug: williams-context
layout: provider
modified: '2026-05-03'
name: Williams Companies
nav: Providers
network: true
overview: 'Williams Companies is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Natural Gas, Pipelines, Infrastructure, and Fortune 500.


  The Williams Companies catalog on APIs.io includes 1 JSON-LD context.


  Williams Companies'' developer surface includes developer portal, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Williams Companies Plans Pricing
  plan_count: 1
  slug: williams-plans-pricing
press:
- date: ''
  title: AI's future depends on energy decisions today
  url: https://www.williams.com/2026/02/12/ais-future-depends-on-energy-decisions-today/
- date: ''
  title: Sherwin-Williams Positions Itself as the One Partner for ...
  url: https://www.prnewswire.com/news-releases/sherwin-williams-positions-itself-as-the-one-partner-for-data-center-construction-302764452.html
- date: ''
  title: Exploring AI
  url: https://www.williams.edu/ai/
- date: ''
  title: 'Williams Companies'' AI Strategy: Analysis of Dominance in ...'
  url: https://www.klover.ai/williams-companies-ai-strategy-analysis-of-dominance-in-energy-infrastructure-ai/
- date: ''
  title: Senator Lindsey M. Williams to Introduce Legislation ...
  url: https://senatorlindseywilliams.com/senator-lindsey-m-williams-to-introduce-legislation-requiring-disclosure-of-ai-in-political-advertisements/
random_paper: 26
rate_limits:
- limit_count: 2
  name: Williams Companies Rate Limits
  slug: williams-rate-limits
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 13.2
      score: 8.9
      weight: 0.15
    base: 18.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.7
  coverage:
    artifact_dirs: 12
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/williams/williams-2026-06-20T201501.png
security:
- kind: domain-security
  name: Williams Companies Domain Security
  slug: williams-domain-security
  summary_line: TLSv1.3 · DMARC
slug: williams
tags:
- Energy
- Natural Gas
- Pipelines
- Infrastructure
- Fortune 500
- Midstream
- Utilities
- Oil and Gas
website: https://www.williams.com
---

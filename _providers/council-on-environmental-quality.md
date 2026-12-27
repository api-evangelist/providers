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
- group: company
  title: ''
  type: Blog
  url: https://www.whitehouse.gov/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.whitehouse.gov/news/feed/
- group: auth
  href: https://artifacts.apis.io/council-on-environmental-quality/security/council-on-environmental-quality-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/council-on-environmental-quality-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/white-house-council-on-environmental-quality-
- group: company
  title: ''
  type: Website
  url: https://www.whitehouse.gov/ceq/
- group: company
  title: ''
  type: AboutUs
  url: https://www.whitehouse.gov/ceq/about/
- group: other
  title: ''
  type: NEPA
  url: https://ceq.doe.gov/
- group: other
  title: ''
  type: NEPARegulations
  url: https://ceq.doe.gov/laws-regulations/regulations.html
- group: other
  title: ''
  type: NEPAGuidance
  url: https://ceq.doe.gov/guidance/guidance.html
- group: other
  title: ''
  type: PermittingDashboard
  url: https://www.permits.performance.gov/
- group: other
  title: ''
  type: EJScreen
  url: https://www.epa.gov/ejscreen
- group: other
  title: ''
  type: CEJST
  url: https://screeningtool.geoplatform.gov/
- group: other
  title: ''
  type: RegulationsDotGov
  url: https://www.regulations.gov/
- group: start
  title: ''
  type: FederalRegister
  url: https://www.federalregister.gov/agencies/council-on-environmental-quality
- group: company
  title: ''
  type: News
  url: https://www.whitehouse.gov/ceq/news-updates/
- group: operate
  title: ''
  type: Contact
  url: https://www.whitehouse.gov/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.whitehouse.gov/privacy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/WhiteHouseCEQ
created: '2024-12-03'
description: The Council on Environmental Quality (CEQ) is an office within the Executive Office of the President of the United States that coordinates federal environmental policy, advises the President on environmental and natural resource policies, and oversees the implementation of the National Environmental Policy Act (NEPA). CEQ does not publish a public developer API. Federal NEPA documents and related environmental data are surfaced through partner federal agencies and platforms (NEPAtool, the Federal Permitting Dashboard, regulations.gov, EPA EJScreen, and the Climate and Economic Justice Screening Tool).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/council-on-environmental-quality.png
layout: provider
modified: '2026-10-06'
name: Council on Environmental Quality
nav: Providers
network: true
overview: 'Council on Environmental Quality is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include CEQ, Climate, Environment, Environmental Justice, and Environmental Policy.


  Council on Environmental Quality''s developer surface includes engineering blog, product news, and 16 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 13.3
      score: 8.1
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.38
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/council-on-environmental-quality/council-on-environmental-quality-2026-06-20T175055.png
security:
- kind: domain-security
  name: Council on Environmental Quality Domain Security
  slug: council-on-environmental-quality-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: council-on-environmental-quality
tags:
- CEQ
- Climate
- Environment
- Environmental Justice
- Environmental Policy
- Executive Office of the President
- Federal Government
- Government
- NEPA
- Permitting
- Public Data
- White House
website: https://www.whitehouse.gov/ceq/
---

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
  href: https://artifacts.apis.io/alan-com/security/alan-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alan-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alan-com/security/alan-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alan-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alan.com/en
- group: company
  title: ''
  type: Website
  url: https://alan.com
- group: other
  title: ''
  type: BusinessModel
  url: https://alan.com/en/business-model
- group: other
  title: ''
  type: LeadershipPrinciples
  url: https://alan.com/en/leadership-principles
- group: other
  title: ''
  type: ESG
  url: https://alan.com/en/esg
- group: company
  title: ''
  type: PressRoom
  url: https://alan.com/en/about/press-room
- group: company
  title: ''
  type: Blog
  url: https://medium.com/alan
- group: build
  title: ''
  type: GitHub
  url: https://github.com/alan-eu
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/alan
- group: operate
  title: ''
  type: Contact
  url: mailto:contact@alan.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alan-assurances
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/avec_alan
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/withalan
- group: agent
  href: https://artifacts.apis.io/alan-com/well-known/alan-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alan-com-well-known.yml
- group: auth
  href: https://artifacts.apis.io/alan-com/well-known/alan-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alan-com-security.txt
- group: auth
  title: ''
  type: Security
  url: https://alan.com/.well-known/security.txt
created: '2026-05-25'
description: Alan is a Paris-based digital health insurance and wellness company founded in 2016 by Jean-Charles Samuelian-Werve and Charles Gorintin. It was the first independent health insurance provider licensed in France in over fifty years and offers an integrated product combining complementary health insurance ("mutuelle"), prevention, and care delivery through a single mobile and web experience. Alan's product surface includes group and individual health plans (Alan Santé), retirement plans (Alan Dolce Vita), public-sector and self-employed offerings, an HR/benefits admin dashboard for employers, an in-house telehealth and chat-care service (Clinique Alan) staffed by salaried clinicians, a gamified prevention and step-tracking program (Alan Play / Alan Mind), and vision/optical benefits with zero out-of-pocket pricing. The company reports over one million members and roughly 33,000 client businesses, operates in France, Belgium, and Spain, and reached a reported €5B valuation in
  its 2026 Series F round. Engineering and product practice is documented publicly on the Alan Product and Technical Blog at medium.com/alan, and a small portfolio of internal-tools and design assets (most notably react-native-fast-shadow and the Alan Sans typeface) is open-sourced on github.com/alan-eu. Alan does not publish a public-facing developer API, OpenAPI specification, or SDK; all member and employer interactions happen through Alan's first-party apps and the HR/benefits dashboard.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alan-com.png
layout: provider
modified: '2026-08-08'
name: Alan
nav: Providers
network: true
overview: 'Alan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health Insurance, Digital Health, Health Tech, Insurance, and Mutuelle.


  Alan''s developer surface includes engineering blog, GitHub presence, and 16 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 16.6
      score: 14.0
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.85
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alan-com/alan-com-2026-07-25T195537.png
security:
- kind: domain-security
  name: Alan Domain Security
  slug: alan-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Alan Vulnerability Disclosure
  slug: alan-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: alan-com
tags:
- Health Insurance
- Digital Health
- Health Tech
- Insurance
- Mutuelle
- Employee Benefits
- Telehealth
- Prevention
- Wellness
- Mental Health
- France
- Europe
website: https://alan.com/en
---

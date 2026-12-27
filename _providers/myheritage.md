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
- group: other
  href: https://artifacts.apis.io/myheritage/hosts/myheritage-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myheritage-hosts.yml
- group: build
  href: https://artifacts.apis.io/myheritage/integrations/myheritage-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/myheritage-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/myheritage/vendors/myheritage-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myheritage-vendors.yml
- group: auth
  href: https://artifacts.apis.io/myheritage/security/myheritage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myheritage-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.myheritage.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.myheritage.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.myheritage.com/
- group: operate
  title: ''
  type: Support
  url: https://www.myheritage.com/help-center
- group: commercial
  title: ''
  type: Pricing
  url: https://www.myheritage.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.myheritage.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myheritage.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myheritage.com/terms-and-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/myheritage
coverage:
  checked: '2026-12-12'
  detail: API host https://api.myheritage.com returns 403 bot protection, and no public docs or OpenAPI spec are available.
  evidence:
  - status: 403
    url: https://api.myheritage.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'MyHeritage is an online genealogy and consumer DNA platform that lets families build and explore their family trees, take at-home DNA tests for ancestry and genetic ethnicity, and search more than 40 billion historical records for genealogy research. Founded in 2003 and headquartered in Israel, the company also offers photo tools such as colorization, enhancement and the AI-based Deep Nostalgia animation feature, alongside DNA matching that connects relatives worldwide. MyHeritage previously operated a public FamilyGraph developer API, but that program has been retired: the developers.myheritage.com and developer.myheritage.com hosts now 301-redirect to the company homepage and familygraph.com no longer resolves to documentation, so there is no current public API surface to catalog. This profile therefore captures the company identity and its published web properties.'
image: https://cf.mhcache.com/FP/Assets/Images/Social/mh_logo_350x350.png
layout: provider
modified: '2026-10-06'
name: MyHeritage
nav: Providers
network: true
overview: 'MyHeritage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Genealogy, DNA, and Family Tree.


  MyHeritage''s developer surface includes engineering blog, support, pricing, signup flow, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/myheritage/myheritage-2026-08-07T184527.png
security:
- kind: domain-security
  name: MyHeritage Domain Security
  slug: myheritage-domain-security
  summary_line: TLSv1.3 · DMARC
slug: myheritage
tags:
- Company
- Consumer
- Genealogy
- DNA
- Family Tree
- Ancestry
- Historical Records
- Photos
website: https://www.myheritage.com/
---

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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/varinos/well-known/varinos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/varinos-well-known.yml
- group: other
  href: https://artifacts.apis.io/varinos/hosts/varinos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/varinos-hosts.yml
- group: auth
  href: https://artifacts.apis.io/varinos/security/varinos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/varinos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://varinos.com/
- group: company
  title: Website (English)
  type: Website
  url: https://varinos.com/en/
- group: company
  title: ''
  type: About
  url: https://varinos.com/about/
- group: operate
  title: Contact
  type: Support
  url: https://varinos.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://varinos.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://varinos.com/security/
- group: company
  title: ''
  type: News
  url: https://varinos.com/news/
- group: company
  title: ''
  type: Blog
  url: https://note.com/varinos/
- group: company
  title: ''
  type: Careers
  url: https://varinos.com/recruit/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/varinosinc
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/varinos
coverage:
  checked: '2026-12-24'
  detail: varinos.com is a WordPress corporate site for a Japanese fertility genetic-testing company whose homepage and sitemap index link no developer, API or documentation page; the only API on its host is the generic WordPress REST discovery link (api.w.org), and pre-flight contract discovery found no OpenAPI, AsyncAPI, GraphQL or MCP surface on varinos.com.
  evidence:
  - status: 200
    url: https://varinos.com/
  - status: 200
    url: https://varinos.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Varinos Inc. (Varinos株式会社 / バリノス株式会社) is a Japanese healthcare venture that develops genetic tests built on genome technology and puts them into clinical use, mainly for fertility treatment and reproductive medicine. Its products include the Endometrial Microbiome Test (子宮内フローラ検査), which it developed itself to detect very small amounts of bacteria in the uterus, as well as PGT-A, a next-generation POC (products of conception) genomic test, contract genome analysis services for clinics, and lactoferrin supplements sold to patients. The company publishes no public developer API.
image: https://varinos.com/wp-content/themes/varinos/img/apple-touch-icon-180x180.png
layout: provider
modified: '2026-12-24'
name: Varinos
nav: Providers
network: true
overview: 'Varinos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Genomics, Genetic Testing, and Fertility.


  Varinos'' developer surface includes support, product news, engineering blog, and 11 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.11
      facet: regulatory
      mean: 12.1
      score: 12.8
      weight: 0.15
    base: 9.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Varinos Domain Security
  slug: varinos-domain-security
  summary_line: TLSv1.3 · DMARC
slug: varinos
tags:
- Company
- Healthcare
- Genomics
- Genetic Testing
- Fertility
- Reproductive Medicine
- Microbiome
- Japan
website: https://varinos.com/
---

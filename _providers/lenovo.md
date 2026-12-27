---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Lenovo Agentic Access
  operation_count: 8
  slug: lenovo-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- description: The Lenovo XClarity Administrator REST API provides programmatic access to XClarity Administrator data and services from applications running outside of the XClarity Administrator framework. It suppor
  name: Lenovo XClarity Administrator REST API
  slug: lenovo-xclarity-administrator-rest-api
- baseURL_template: https://{xclarityHost}
  baseurl_source: spec_template
  description: Query inventory of managed devices.
  name: Lenovo Inventory API
  slug: lenovo-inventory-api
- baseURL_template: https://{xclarityHost}
  baseurl_source: spec_template
  description: Authenticate and manage XClarity Administrator sessions.
  name: Lenovo Sessions API
  slug: lenovo-sessions-api
artifact_total: 10
collections:
- collection_type: open
  name: Lenovo XClarity Administrator REST Inventory API
  slug: open-lenovo-inventory-api
- collection_type: open
  name: Lenovo XClarity Administrator REST Inventory Sessions API
  slug: open-lenovo-sessions-api
- collection_type: open
  name: Lenovo XClarity Administrator REST API
  slug: open-lenovo
common:
- group: agent
  href: https://artifacts.apis.io/lenovo/agentic-access/lenovo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lenovo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lenovo/security/lenovo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lenovo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lenovo/authentication/lenovo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lenovo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lenovo
- group: company
  title: ''
  type: Website
  url: https://www.lenovo.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.lenovo.com/us/en/about/
- group: other
  title: ''
  type: Products
  url: https://www.lenovo.com/us/en/d/sale/all-products/
- group: operate
  title: ''
  type: DataCenterSupport
  url: https://datacentersupport.lenovo.com/
- group: company
  title: ''
  type: PartnerHub
  url: https://www.lenovopartnerhub.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lenovo
- group: company
  title: ''
  type: InvestorRelations
  url: https://investor.lenovo.com/
- group: company
  title: ''
  type: News
  url: https://news.lenovo.com/
- group: company
  title: ''
  type: Careers
  url: https://www.lenovo.com/us/en/about/careers/
- group: company
  title: ''
  type: Blog
  url: https://news.lenovo.com/feed/
created: '2026-05-05'
description: Lenovo Group is a Chinese multinational technology company and one of the world's largest personal computer vendors by unit sales. Lenovo designs, manufactures, and sells PCs, tablets, smartphones, workstations, servers, storage, and data center infrastructure solutions globally. Lenovo exposes a REST API for its XClarity Administrator data center management platform and publishes open-source projects through its GitHub organization, but does not operate a general-purpose consumer or partner developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lenovo.png
layout: provider
modified: '2026-05-16'
name: Lenovo
nav: Providers
network: true
overview: 'Lenovo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Inventory API, Sessions API, and 1 more. Tagged areas include Data Center, Hardware, Infrastructure, Personal Computers, and Servers.


  The Lenovo catalog on APIs.io includes 1 Spectral governance ruleset.


  Lenovo''s developer surface includes authentication, product news, engineering blog, and 11 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Lenovo API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: lenovo-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.88
  coverage:
    artifact_dirs: 13
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 30.2
    discoverability: 58.9
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 25.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lenovo/lenovo-2026-06-20T184423.png
security:
- kind: authentication
  name: Lenovo Authentication
  slug: lenovo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Lenovo Domain Security
  slug: lenovo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lenovo
tags:
- Data Center
- Hardware
- Infrastructure
- Personal Computers
- Servers
- Technology
website: https://www.lenovo.com/
---

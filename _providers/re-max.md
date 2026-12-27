---
access_model:
  confidence: high
  label: Partner-only · Franchise/vendor credentials required
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - collections
  - authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.datahub.remax.eu/external
  baseurl_source: declared
  description: The RE/MAX Europe Datahub API is the franchise-operations API behind the RE/MAX EU Datahub application. It exposes offices, persons, RE/MAX Titles (the agent/broker role records), teams, regions and m
  name: RE/MAX Europe Datahub API
  slug: re-max-eu-datahub-api
- baseURL: https://listing-api-remaxeu.bwscloud.tech/api/v1
  baseurl_source: declared
  description: The RE/MAX Europe Listings API is used in conjunction with the RE/MAX EU Datahub application to add, update, retrieve and delete property listing data and listing images across RE/MAX European regions
  name: RE/MAX Europe Listings API
  slug: re-max-eu-listings-api
- description: The RE/MAX Europe marketing site at remax.eu runs WordPress and exposes the WordPress REST API anonymously at /wp-json/. The route descriptor published there is the only self-describing, machine-reada
  name: RE/MAX Europe Site API (WordPress REST)
  slug: re-max-eu-site-api
artifact_total: 8
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://news.remax.com/feed
- group: auth
  href: https://artifacts.apis.io/re-max/security/re-max-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/re-max-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.datahub.remax.eu/
- group: build
  title: ''
  type: Postman
  url: https://apidocs.datahub.remax.eu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.remax.eu/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/re-max/authentication/re-max-authentication.yml
  title: ''
  type: Authentication
  url: authentication/re-max-authentication.yml
- group: design
  href: https://artifacts.apis.io/re-max/conventions/re-max-conventions.yml
  title: ''
  type: Conventions
  url: conventions/re-max-conventions.yml
- group: design
  href: https://artifacts.apis.io/re-max/errors/re-max-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/re-max-error-codes.yml
- group: design
  href: https://artifacts.apis.io/re-max/lifecycle/re-max-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/re-max-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/re-max/conformance/re-max-conformance.yml
  title: ''
  type: Conformance
  url: conformance/re-max-conformance.yml
- group: design
  href: https://artifacts.apis.io/re-max/data-model/re-max-data-model.yml
  title: ''
  type: DataModel
  url: data-model/re-max-data-model.yml
- group: build
  href: https://artifacts.apis.io/re-max/packages/re-max-packages.yml
  title: ''
  type: Packages
  url: packages/re-max-packages.yml
- group: start
  href: https://artifacts.apis.io/re-max/sandbox/re-max-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/re-max-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/re-max/mcp/re-max-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/re-max-mcp.yml
- group: agent
  href: https://artifacts.apis.io/re-max/well-known/re-max-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/re-max-well-known.yml
- group: other
  href: https://artifacts.apis.io/re-max/well-known/re-max-eu-wp-json.json
  title: ''
  type: APICatalog
  url: well-known/re-max-eu-wp-json.json
- group: agent
  href: https://artifacts.apis.io/re-max/llms/re-max-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/re-max-llms.txt
- group: agent
  href: https://artifacts.apis.io/re-max/llms/re-max-eu-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/re-max-eu-site-llms.txt
- group: agent
  href: https://artifacts.apis.io/re-max/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.remax.com/
- group: company
  title: ''
  type: Website
  url: https://www.remax.eu/
- group: company
  title: ''
  type: Blog
  url: https://news.remax.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.remaxholdings.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/remax
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.datahub.remax.eu/
- group: auth
  title: ''
  type: Authentication
  url: https://oauth.datahub.remax.eu/token
- group: other
  href: https://artifacts.apis.io/re-max/privacy/re-max-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/re-max-privacy-policy.yml
created: '2026-07-26'
description: 'RE/MAX Holdings, Inc. (NYSE: RMAX, SIC 6531, Denver, Colorado) is one of the world''s largest real estate brokerage franchisors, licensing the RE/MAX brand to independently owned and operated brokerages across more than 110 countries and territories, and franchising mortgage brokerages in the United States under the Motto Mortgage brand with loan processing through wemlo. Its home market is the United States, where it sits in the value chain as a franchisor and consumer portal operator rather than as a data owner: the listing content behind remax.com is licensed from roughly 500 local Multiple Listing Services under IDX and syndication agreements, so RE/MAX is a consumer of MLS data, not a publisher of it. Its API posture reflects that position honestly. RE/MAX is a RESO Class D member (Brokers, Agents and Appraisers) and holds a seat on the RESO Board of Directors, but it does not appear in the RESO certification directory of certified data providers and publishes no RESO
  Web API, no OData $metadata document and no Universal Property Identifier surface. In the United States there is no developer portal, no published API program and no machine-readable contract of any kind; developer.remax.com, developers.remax.com and docs.remax.com are only wildcard DNS entries pointing at the kvCORE agent website platform, and api.remax.com is a dangling CNAME to a decommissioned booj host that no longer resolves. The only real, publicly documented RE/MAX API surface belongs to RE/MAX Europe, whose Datahub franchise-operations API and Listings API are published as public Postman documentation with OAuth 2.0 authentication, but whose credentials are issued only to RE/MAX regional master franchisees, offices and their vendors — documented, but not self-serve. The only anonymously callable, self-describing RE/MAX endpoint family found anywhere in the estate is the WordPress REST API on the RE/MAX Europe marketing site (remax.eu/wp-json, 42 namespaces and 791 routes), which
  also exposes an auth-gated Model Context Protocol endpoint via the WordPress MCP Adapter — a CMS surface rather than an API product, but the closest thing to agent-accessible RE/MAX infrastructure that exists today.'
image: https://remax.eu/wp-content/uploads/2026/03/REMAX-Balloon-RGB.svg
layout: provider
mcp_servers:
- description: Remote MCP server at www.remax.eu over HTTP.
  name: RE/MAX MCP Server
  slug: remax-eu-wordpress-mcp
modified: '2026-10-06'
name: RE/MAX
nav: Providers
network: true
overview: 'RE/MAX is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Europe Datahub API, Europe Listings API, and 1 more. Tagged areas include Real Estate, United States, Brokerage, Property Listings, and MLS.


  RE/MAX''s developer surface includes authentication, sandbox, engineering blog, documentation, and 23 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 20.6
      score: 13.5
      weight: 0.15
    base: 21.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.0
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 45.9
    discoverability: 80.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.0
  provenance:
    conformance: first-party
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/re-max/re-max-2026-09-02T152939.png
security:
- kind: authentication
  name: RE/MAX Authentication
  slug: re-max-authentication
  summary_line: oauth2 · 3 schemes
- kind: domain-security
  name: RE/MAX Domain Security
  slug: re-max-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: RE/MAX Europe agent lifecycle (person, title, team)
  slug: re-max-datahub-agent-lifecycle
  url: https://artifacts.apis.io/re-max/skills/re-max-datahub-agent-lifecycle.md
- name: Publish a RE/MAX Europe listing with images
  slug: re-max-publish-listing
  url: https://artifacts.apis.io/re-max/skills/re-max-publish-listing.md
slug: re-max
tags:
- Real Estate
- United States
- Brokerage
- Property Listings
- MLS
- RESO
- IDX
- PropTech
- Franchising
- Mortgage
- Rentals
website: https://www.remax.com/
---

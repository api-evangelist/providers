---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.speedata.io/
- group: company
  title: ''
  type: Blog
  url: https://www.speedata.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.speedata.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Speedata-io
- group: agent
  href: https://artifacts.apis.io/speedata/llms/speedata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/speedata-llms.txt
- group: agent
  href: https://artifacts.apis.io/speedata/mcp/speedata-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/speedata-mcp.yml
- group: build
  href: https://artifacts.apis.io/speedata/packages/speedata-packages.yml
  title: ''
  type: Packages
  url: packages/speedata-packages.yml
- group: commercial
  href: https://artifacts.apis.io/speedata/plans/speedata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/speedata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/speedata/rate-limits/speedata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/speedata-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/speedata/lifecycle/speedata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/speedata-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/speedata/conformance/speedata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/speedata-conformance.yml
- group: auth
  href: https://artifacts.apis.io/speedata/security/speedata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speedata-domain-security.yml
- group: other
  href: https://artifacts.apis.io/speedata/privacy/speedata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/speedata-privacy-policy.yml
coverage:
  checked: '2026-08-28'
  detail: Speedata is a fabless semiconductor company whose only programmatic surface is a Spark plugin JAR (speedata-dash-0.8.1-spark_2.12.jar, com.speedata.spark.DashPlugin) handed to Early Access customers — there is no api.speedata.io, no docs. or developer. host (both NXDOMAIN), no /pricing or /docs route in the full Wix pages sitemap, and the only live machine endpoint on the domain is the platform-authored Wix Site MCP server that every Wix tenant gets by default.
  evidence:
  - status: 0
    url: https://api.speedata.io/
  - status: 0
    url: https://docs.speedata.io/
  - status: 200
    url: https://www.speedata.io/pages-sitemap.xml
  - status: 404
    url: https://workloadanalyzer.speedata.io/openapi.json
  - status: 200
    url: https://www.speedata.io/_api/mcp
  reason: no-developer-program
  state: none
created: '2026-08-28'
description: Speedata is a Tel Aviv-based semiconductor company that builds the APU (Analytics Processing Unit), a processor purpose-built for accelerating Apache Spark SQL, batch ETL and AI data-preparation workloads rather than graphics or model training. The APU ships as the C200 PCIe Gen5 accelerator card powered by the company's Callisto ASIC, paired with a software layer called Dash that plugs into the Spark Catalyst optimizer and offloads compute-intensive stages to the card with no application code changes. Founded in 2019 by researchers in multi-threaded coarse-grained reconfigurable architecture, the company raised a $44M Series B in June 2025 (total funding ~$114M) from Walden Catalyst Ventures, 83North and Koch Disruptive. Speedata publishes no public web API, developer portal or machine-readable API contract; its programmatic surface is a Spark plugin JAR distributed under an early-access program, plus a free browser/CLI Workload Analyzer for estimating acceleration on a customer's
  own Spark workloads.
image: https://static.wixstatic.com/media/443c60_bb2144681e7648e5b1e6d9ddb3b51102~mv2.jpeg/v1/fill/w_2500,h_1381,al_c/443c60_bb2144681e7648e5b1e6d9ddb3b51102~mv2.jpeg
layout: provider
mcp_servers:
- description: A live, anonymous Model Context Protocol endpoint served on Speedata's own host (www.speedata.io). It is the Wix Site MCP server, exposed automatically because speedata.io is built on Wix — the tool s
  name: Speedata Site MCP Server
  slug: speedata-site-mcp-server
modified: '2026-08-28'
name: Speedata
nav: Providers
network: true
overview: 'Speedata is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Hardware Acceleration, Analytics, and Big Data.


  Speedata''s developer surface includes engineering blog and 12 more developer resources.'
plans:
- name: Speedata Plans Pricing
  plan_count: 0
  slug: speedata-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Speedata Rate Limits
  slug: speedata-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.86
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 10.9
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/speedata/speedata-2026-09-02T160358.png
security:
- kind: domain-security
  name: Speedata Domain Security
  slug: speedata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: speedata
tags:
- Company
- Semiconductors
- Hardware Acceleration
- Analytics
- Big Data
- Apache Spark
- Data Engineering
- Artificial Intelligence
- Data Infrastructure
- Israel
website: https://www.speedata.io/
---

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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Humio (Falcon LogScale) REST + GraphQL API. The REST API covers streaming ingest (structured, unstructured, Splunk HEC, and Elastic bulk endpoints) and search/query jobs against repositories; the Grap
  name: Humio API
  slug: humio-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/humio/hosts/humio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/humio-hosts.yml
- group: build
  href: https://artifacts.apis.io/humio/integrations/humio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/humio-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/humio/vendors/humio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/humio-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.humio.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.humio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crowdstrike.com/privacy-notice/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.crowdstrike.com/en-us/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.crowdstrike.com/en-us/news/
- group: start
  title: ''
  type: Login
  url: https://www.crowdstrike.com/en-us/login/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.crowdstrike.com/
- group: other
  title: CrowdStrike
  type: ParentCompany
  url: https://apis.io/providers/crowdstrike/
- group: auth
  href: https://artifacts.apis.io/humio/security/humio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.humio.com
- group: other
  title: ''
  type: Product
  url: https://www.crowdstrike.com/products/next-gen-siem/falcon-logscale/
- group: docs
  title: ''
  type: Documentation
  url: https://library.humio.com/stable/
- group: docs
  title: ''
  type: APIReference
  url: https://library.humio.com/stable/docs/api/
- group: company
  title: ''
  type: Blog
  url: https://www.crowdstrike.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/humio
- group: build
  href: https://artifacts.apis.io/humio/packages/humio-packages.yml
  title: ''
  type: SDKs
  url: packages/humio-packages.yml
- group: build
  href: https://artifacts.apis.io/humio/packages/humio-packages.yml
  title: ''
  type: Packages
  url: packages/humio-packages.yml
- group: build
  href: https://artifacts.apis.io/humio/cli/humio-cli.yml
  title: ''
  type: CLI
  url: cli/humio-cli.yml
- group: agent
  href: https://artifacts.apis.io/humio/well-known/humio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/humio-well-known.yml
- group: auth
  href: https://artifacts.apis.io/humio/security/humio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/humio-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.crowdstrike.com/report-a-security-bug/
created: '2026-07-17'
description: Humio is a log management and observability platform built for ingesting, storing, and searching machine data in real time at scale. Backed by Accel and acquired by CrowdStrike in 2021, Humio is now delivered as CrowdStrike Falcon LogScale. It provides high-throughput streaming ingest (including Splunk HEC and Elastic bulk compatible endpoints), a live query language for dashboards and alerts, and index-free retention. Developers integrate through a REST API for ingest and search plus a GraphQL API for administration (repositories, parsers, users, ingest tokens), with official client libraries for Python, Node.js, Go, and JavaScript and the humioctl command-line client.
image: https://avatars.githubusercontent.com/u/16662354?v=4
layout: provider
modified: '2026-07-19'
name: Humio
nav: Providers
network: true
overview: 'Humio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Big Data, Log Management, Observability, and Logging.


  Humio''s developer surface includes support, pricing, documentation, API reference, engineering blog, CLI, and 18 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 25.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.05
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 26.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/humio/humio-2026-07-25T221712.png
security:
- kind: domain-security
  name: Humio Domain Security
  slug: humio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Humio Vulnerability Disclosure
  slug: humio-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: humio
tags:
- Company
- Big Data
- Log Management
- Observability
- Logging
- SIEM
- Monitoring
- Security
website: https://www.humio.com
---

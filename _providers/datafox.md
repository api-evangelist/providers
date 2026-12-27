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
  href: https://artifacts.apis.io/datafox/hosts/datafox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datafox-hosts.yml
- group: other
  href: https://artifacts.apis.io/datafox/vendors/datafox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datafox-vendors.yml
- group: build
  href: https://artifacts.apis.io/datafox/packages/datafox-packages.yml
  title: ''
  type: SDKs
  url: packages/datafox-packages.yml
- group: build
  href: https://artifacts.apis.io/datafox/packages/datafox-packages.yml
  title: ''
  type: Packages
  url: packages/datafox-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com/signin
- group: auth
  title: ''
  type: Security
  url: https://www.oracle.com/security/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.oracle.com/mysql/roadmap/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/cloud/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.oracle.com/news/announcement/oracle-ai-agents-help-marketing-sales-and-service-leaders-enhance-cx-2026-02-10/
- group: start
  title: ''
  type: Login
  url: https://www.oracle.com/human-capital-management/taleo/signin/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.oracle.com/database/free/get-started/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.oracle.com/health/developer/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.oracle.com/health/whats-new/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.oracle.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: auth
  href: https://artifacts.apis.io/datafox/security/datafox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datafox-domain-security.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: company
  title: DataFox (www.datafox.com 301-redirects here)
  type: Website
  url: https://www.oracle.com/cx/marketing/
- group: auth
  href: https://artifacts.apis.io/datafox/security/datafox-domain-security.yml
  title: DataFox domain security probe
  type: DomainSecurity
  url: security/datafox-domain-security.yml
coverage:
  checked: '2026-11-25'
  detail: DataFox was acquired by Oracle; www.datafox.com, datafox.com and api.datafox.com accepted no HTTPS connection on 2026-11-25 and no DataFox developer portal, docs or spec survives.
  evidence:
  - status: 0
    url: https://www.datafox.com/
  - status: 0
    url: https://api.datafox.com/
  reason: defunct
  state: none
created: '2026-07-17'
description: 'DataFox was a San Francisco company-intelligence and sales-prospecting startup, backed by GV among others, that used machine learning to collect and score signals about private and public companies (funding rounds, hiring, news, growth signals) and delivered them to sales and marketing teams through a web application, CRM integrations, and a company-data API. Oracle acquired DataFox and folded its company-and-signals data into the Oracle Cloud CX / Oracle Fusion Marketing stack. The independent product has been fully retired: as of this profile the datafox.com apex and www hosts are served from Oracle infrastructure and every path under www.datafox.com issues a blanket HTTP 301 to Oracle marketing pages, while api.datafox.com and app.datafox.com resolve to a parked Oracle address that accepts no connections. There is no surviving DataFox developer portal, documentation, API reference, or specification to harvest, so this profile is retained as a historical/acquired company
  record rather than an active API provider.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datafox.png
layout: provider
modified: '2026-08-21'
name: DataFox
nav: Providers
network: true
overview: 'DataFox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Company Data, Sales Intelligence, and Data Enrichment.


  DataFox''s developer surface includes support, pricing, getting-started guide, changelog, documentation, and 16 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 24.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.11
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
    developer_ergonomics: 41.9
    discoverability: 50.0
    operational_transparency: 33.3
  previous_composite: 25.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datafox/datafox-2026-07-25T211315.png
security:
- kind: domain-security
  name: DataFox Domain Security
  slug: datafox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datafox
tags:
- Company
- Enterprise
- Company Data
- Sales Intelligence
- Data Enrichment
- Machine Learning
- Acquired
- Oracle
website: https://www.oracle.com/cx/marketing/
---

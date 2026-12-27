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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oracle.com/careers/terms-conditions/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.oracle.com/mysql/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.oracle.com/cloud/pricing/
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
- group: other
  href: https://artifacts.apis.io/timesten/hosts/timesten-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timesten-hosts.yml
- group: other
  href: https://artifacts.apis.io/timesten/vendors/timesten-vendors.yml
  title: ''
  type: Vendors
  url: vendors/timesten-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.oracle.com/signin
- group: auth
  title: ''
  type: Security
  url: https://www.oracle.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oracle.com/legal/privacy/
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: auth
  href: https://artifacts.apis.io/timesten/security/timesten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timesten-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://www.oracle.com/database/technologies/related/timesten
- group: docs
  title: Documentation
  type: Documentation
  url: https://docs.oracle.com/en/database/other-databases/timesten/
- group: operate
  title: Release Notes
  type: ChangeLog
  url: https://docs.oracle.com/en/database/other-databases/timesten/26.1/release-notes/index.html
- group: build
  title: TimesTen Samples on GitHub
  type: GitHub
  url: https://github.com/oracle-samples/oracle-timesten-samples
- group: agent
  href: https://artifacts.apis.io/timesten/llms/timesten-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/timesten-llms.txt
coverage:
  checked: '2026-11-25'
  detail: TimesTen was acquired by Oracle in 2005; Oracle TimesTen In-Memory Database is accessed via SQL/ODBC/JDBC drivers documented on docs.oracle.com, with no web API, spec or MCP surface on any probed oracle.com host.
  evidence:
  - status: 200
    url: https://www.oracle.com/database/technologies/related/timesten/
  - status: 200
    url: https://docs.oracle.com/en/database/other-databases/timesten/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: TimesTen is an in-memory relational database company that spun out of Hewlett-Packard Labs in Palo Alto in 1996 as TimesTen Performance Software, taking venture backing that included Lightspeed Venture Partners, and was acquired by Oracle Corporation in 2005. The product lives on as Oracle TimesTen In-Memory Database, a persistent, ACID-compliant OLTP database with SQL support, replication, JSON support, and a Kubernetes operator, documented today under Oracle Help Center with releases 11.2.2, 18.1, 22.1, and 26.1. The company no longer operates independently and publishes no standalone web API; timesten.com redirects into oracle.com.
layout: provider
modified: '2026-11-25'
name: TimesTen
nav: Providers
network: true
overview: 'TimesTen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Database, In-Memory Database, Relational Databases, and Caching.


  TimesTen''s developer surface includes pricing, getting-started guide, support, documentation, changelog, GitHub presence, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 23.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.07
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 51.8
    operational_transparency: 33.3
  previous_composite: 24.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/timesten/timesten-2026-09-02T163803.png
security:
- kind: domain-security
  name: TimesTen Domain Security
  slug: timesten-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: timesten
tags:
- Company
- Database
- In-Memory Database
- Relational Databases
- Caching
- Oracle
- Acquired
website: https://www.oracle.com/database/technologies/related/timesten
---

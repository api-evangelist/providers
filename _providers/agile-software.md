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
- group: build
  href: https://artifacts.apis.io/agile-software/packages/agile-software-packages.yml
  title: ''
  type: SDKs
  url: packages/agile-software-packages.yml
- group: build
  href: https://artifacts.apis.io/agile-software/packages/agile-software-packages.yml
  title: ''
  type: Packages
  url: packages/agile-software-packages.yml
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
- group: other
  href: https://artifacts.apis.io/agile-software/hosts/agile-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agile-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/agile-software/vendors/agile-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agile-software-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agile-software/security/agile-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agile-software-domain-security.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/agile/
- group: other
  title: ''
  type: CompanyHistory
  url: https://en.wikipedia.org/wiki/Agile_Software_Corporation
- group: other
  title: Digital Market
  type: Subsidiary
  url: https://apis.io/providers/digital-market/
coverage:
  checked: '2026-11-25'
  detail: Agile Software was acquired by Oracle in 2007 and agilesoft.com now redirects to Oracle's product-lifecycle-management page; the surviving product is Oracle Agile PLM, profiled under Oracle.
  evidence:
  - status: 200
    url: http://www.agilesoft.com/
  - status: 200
    url: https://www.oracle.com/agile/
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Agile Software Corporation was an American product lifecycle management (PLM) software company founded in 1995 and headquartered in San Jose, California. Backed by Accel, it IPO''d on the NASDAQ in 1999 and built enterprise software that helped manufacturers manage product records, bills of materials, engineering change orders, quality, compliance, and supply-chain data across a product''s development and production lifecycle. Oracle Corporation acquired Agile Software in July 2007 for approximately US$495 million; its products were rebranded as Oracle Agile PLM and folded into Oracle''s supply-chain and applications suite. The company no longer operates independently: agilesoft.com now redirects to Oracle, and the only surviving developer surface is the legacy Oracle Agile PLM SDK (a Java API set) hosted on docs.oracle.com. This profile is retained as an acquired/historical record; there is no live, independent public API surface to enrich.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agile-software.png
layout: provider
modified: '2026-11-25'
name: Agile Software
nav: Providers
network: true
overview: 'Agile Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PLM, Manufacturing, Supply Chain, and Enterprise Software.


  Agile Software''s developer surface includes support, pricing, getting-started guide, changelog, documentation, and 16 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 24.77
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
    discoverability: 48.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.1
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
screenshot: https://apis.io/screenshots/agile-software/agile-software-2026-07-25T195306.png
security:
- kind: domain-security
  name: Agile Software Domain Security
  slug: agile-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agile-software
tags:
- Company
- PLM
- Manufacturing
- Supply Chain
- Enterprise Software
- Acquired
- Oracle
website: https://www.oracle.com/agile/
---

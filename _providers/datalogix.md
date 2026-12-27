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
  href: https://artifacts.apis.io/datalogix/packages/datalogix-packages.yml
  title: ''
  type: SDKs
  url: packages/datalogix-packages.yml
- group: build
  href: https://artifacts.apis.io/datalogix/packages/datalogix-packages.yml
  title: ''
  type: Packages
  url: packages/datalogix-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oracle
- group: other
  href: https://artifacts.apis.io/datalogix/hosts/datalogix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datalogix-hosts.yml
- group: other
  href: https://artifacts.apis.io/datalogix/vendors/datalogix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datalogix-vendors.yml
- group: auth
  href: https://artifacts.apis.io/datalogix/security/datalogix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datalogix-domain-security.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: company
  title: ''
  type: Website
  url: https://www.oracle.com/corporate/acquisitions/datalogix/index.html
coverage:
  checked: '2026-11-25'
  detail: Datalogix was absorbed into Oracle Data Cloud in 2014; datalogix.com and www.datalogix.com 301-redirect to an Oracle acquisitions page that itself now redirects to the oracle.com homepage, and no Datalogix developer surface remains.
  evidence:
  - status: 301
    url: https://www.datalogix.com/
  - status: 301
    url: https://www.oracle.com/corporate/acquisitions/datalogix/index.html
  reason: defunct
  state: none
created: '2026-07-17'
description: Datalogix was a consumer-purchase and marketing data company that connected offline buying behavior to digital advertising audiences, enabling measurement and targeting for brands and ad platforms. Backed by General Catalyst and IVP, it was acquired by Oracle in 2014 and folded into the Oracle Data Cloud. The datalogix.com domain now 301-redirects to Oracle's acquisitions page, and no standalone Datalogix developer portal, API, or documentation remains publicly available.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datalogix.png
layout: provider
modified: '2026-08-21'
name: Datalogix
nav: Providers
network: true
overview: Datalogix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Advertising, Marketing, and Analytics.
random_paper: 37
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datalogix/datalogix-2026-07-25T211337.png
security:
- kind: domain-security
  name: Datalogix Domain Security
  slug: datalogix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datalogix
tags:
- Company
- Data
- Advertising
- Marketing
- Analytics
- Consumer Data
- Acquired
- Defunct
website: https://www.oracle.com/corporate/acquisitions/datalogix/index.html
---

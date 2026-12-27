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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/sybase-com/security/sybase-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sybase-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sybase-com/well-known/sybase-com-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sybase-com-www-security.txt
- group: auth
  href: https://artifacts.apis.io/sybase-com/well-known/sybase-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sybase-com-security.txt
- group: agent
  href: https://artifacts.apis.io/sybase-com/well-known/sybase-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sybase-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sybase-com/hosts/sybase-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sybase-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sybase-com/vendors/sybase-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sybase-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sap.com/about/legal/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sap.com/about/legal/privacy.html
- group: auth
  href: https://artifacts.apis.io/sybase-com/security/sybase-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sybase-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sybase-com/security/sybase-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sybase-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sap.com/products/acquired-brands/what-is-sybase.html
- group: other
  title: ''
  type: Successor
  url: https://www.sap.com/
coverage:
  checked: '2026-12-24'
  detail: 'Sybase, Inc. was absorbed by SAP in 2010: www.sybase.com redirects to SAP''s ''What is Sybase?'' page, which lists every Sybase product as renamed to SAP ASE, SAP IQ, SAP SQL Anywhere, SAP Replication Server and SAP PowerDesigner, so no Sybase-operated API surface or developer program remains.'
  evidence:
  - status: 200
    url: http://www.sybase.com/
  - status: 200
    url: https://www.sap.com/products/acquired-brands/what-is-sybase.html
  - status: 200
    url: https://www.sybase.com/docs
  reason: defunct
  state: none
created: '2026-12-23'
description: Sybase, Inc. was an enterprise software and services company that produced relational database and data-management software, including Adaptive Server Enterprise (ASE), Sybase IQ, SQL Anywhere, Replication Server and PowerDesigner. SAP acquired Sybase in 2010 and the products were renamed SAP ASE, SAP IQ, SAP SQL Anywhere, SAP Replication Server and SAP PowerDesigner; sybase.com now redirects to SAP's 'What is Sybase?' page. Sybase no longer operates as an independent company or developer program.
image: http://www.sap.com/dam/application/shared/logos/sap_logo_rgb_onwhite_0300_0300.png.adapt.png/1656382976488.png
layout: provider
modified: '2026-12-24'
name: Sybase
nav: Providers
network: true
overview: Sybase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Database, Relational Databases, Data Management, and Acquired.
random_paper: 11
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sybase Domain Security
  slug: sybase-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Sybase Vulnerability Disclosure
  slug: sybase-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sybase-com
tags:
- Company
- Database
- Relational Databases
- Data Management
- Acquired
- Defunct
website: https://www.sap.com/products/acquired-brands/what-is-sybase.html
---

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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Declarative REST API of the AMD Pensando Policy and Services Manager, served by each customer-hosted PSM cluster, covering cluster and DPU management, networking, security policy, monitoring, audit, f
  name: AMD Pensando Policy and Services Manager (PSM) API
  slug: psm-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/pensando-io/conventions/pensando-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pensando-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pensando-io/authentication/pensando-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pensando-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/pensando-io/errors/pensando-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/pensando-io-error-codes.yml
- group: other
  href: https://artifacts.apis.io/pensando-io/hosts/pensando-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pensando-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/pensando-io/vendors/pensando-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pensando-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/pensando-io/packages/pensando-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pensando-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pensando-io/packages/pensando-io-packages.yml
  title: ''
  type: Packages
  url: packages/pensando-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/pensando-io/security/pensando-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pensando-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amd.com/en/products/data-processing-units/pensando.html
- group: operate
  title: ''
  type: Support
  url: https://www.amd.com/en/support/accelerators/pensando.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pensando
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/pensando/pypi/blob/main/docs/PSMAPI.md
created: '2026-12-23'
description: Pensando Systems built programmable data processing units (DPUs) and the Policy and Services Manager (PSM) software that centrally manages network, security and storage policy across DPU-equipped servers; the business is now part of AMD and continues as the AMD Pensando product line. PSM exposes a Kubernetes-style declarative REST API on each customer-hosted PSM appliance, with first-party Python bindings published to PyPI from the AMD Pensando GitHub organization. The original pensando.io site no longer serves content.
image: https://www.amd.com/content/dam/amd/en/images/products/data-centers/3491150-pensando-dpu-teaser.jpg
layout: provider
modified: '2026-12-23'
name: AMD Pensando
nav: Providers
network: true
overview: 'AMD Pensando is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Processing Units, Networking, Network Security, and Software Defined Networking.


  AMD Pensando''s developer surface includes authentication, support, documentation, and 9 more developer resources.'
plans:
- name: AMD Pensando Plans Pricing
  plan_count: 0
  slug: pensando-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: AMD Pensando Rate Limits
  slug: pensando-io-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 15.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.04
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AMD Pensando Authentication
  slug: pensando-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AMD Pensando Domain Security
  slug: pensando-io-domain-security
  summary_line: DMARC
slug: pensando-io
tags:
- Company
- Data Processing Units
- Networking
- Network Security
- Software Defined Networking
- Data Center
- Policy Management
website: https://www.amd.com/en/products/data-processing-units/pensando.html
---

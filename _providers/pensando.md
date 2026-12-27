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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the AMD Pensando Policy and Services Manager control plane — manage clusters, networks, security policy, and services on Pensando DPUs. The API is served per-appliance; live interactive d
  name: AMD Pensando Policy and Services Manager (PSM) REST API
  slug: amd-pensando-policy-and-services-manager-psm-rest-api
artifact_total: 3
common:
- group: other
  title: AMD
  type: ParentCompany
  url: https://apis.io/providers/amd/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/pensando/pypi/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/pensando/pypi/releases
- group: company
  title: ''
  type: Website
  url: https://amd.com/pensando
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pensando
- group: build
  href: https://artifacts.apis.io/pensando/packages/pensando-packages.yml
  title: ''
  type: SDKs
  url: packages/pensando-packages.yml
- group: build
  href: https://artifacts.apis.io/pensando/packages/pensando-packages.yml
  title: ''
  type: Packages
  url: packages/pensando-packages.yml
- group: auth
  href: https://artifacts.apis.io/pensando/security/pensando-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pensando-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pensando/authentication/pensando-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pensando-authentication.yml
- group: design
  href: https://artifacts.apis.io/pensando/conventions/pensando-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pensando-conventions.yml
- group: design
  href: https://artifacts.apis.io/pensando/errors/pensando-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pensando-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pensando/lifecycle/pensando-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pensando-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pensando/data-model/pensando-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pensando-data-model.yml
- group: agent
  href: https://artifacts.apis.io/pensando/llms/pensando-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pensando-llms.txt
created: '2026-07-17'
description: AMD Pensando (formerly Pensando Systems, acquired by AMD in 2022) builds programmable Distributed Services Cards (DPUs) and the Policy and Services Manager (PSM) control plane that operates them across cloud, distributed services switch, and enterprise deployments. PSM exposes a REST API — surfaced through auto-generated, first-party Python bindings on PyPI (pensando-cloud, pensando-dss, pensando-ent) and a Terraform provider — for managing clusters, networks, security policy, and services on Pensando infrastructure. Originally surfaced as a portfolio company of GV and Lightspeed Venture Partners and added to the API Evangelist network for enrichment.
image: https://avatars.githubusercontent.com/u/24572811
layout: provider
modified: '2026-07-21'
name: Pensando *
nav: Providers
network: true
overview: 'Pensando * is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Networking, DPU, and Infrastructure.


  Pensando *''s developer surface includes authentication and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 14.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 13.6
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pensando/pensando-2026-09-02T151004.png
security:
- kind: authentication
  name: Pensando * Authentication
  slug: pensando-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pensando * Domain Security
  slug: pensando-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pensando
tags:
- Company
- Enterprise
- Networking
- DPU
- Infrastructure
- Cloud
- Security
- AMD
website: https://amd.com/pensando
---

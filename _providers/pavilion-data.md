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
  title: ''
  type: GitHubOrganization
  url: https://github.com/paviliondata
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pavilion-hyperparallel-flash-array
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/pavilion-data_stock/
- group: design
  href: https://artifacts.apis.io/pavilion-data/lifecycle/pavilion-data-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pavilion-data-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pavilion-data/conformance/pavilion-data-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pavilion-data-conformance.yml
- group: build
  href: https://artifacts.apis.io/pavilion-data/packages/pavilion-data-packages.yml
  title: ''
  type: Packages
  url: packages/pavilion-data-packages.yml
- group: auth
  href: https://artifacts.apis.io/pavilion-data/security/pavilion-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pavilion-data-domain-security.yml
coverage:
  checked: '2026-08-26'
  detail: Pavilion Data Systems ceased operations on 2022-10-12; pavilion.io still resolves to two AWS addresses and publishes SPF/DMARC, but both A records refuse TCP 80 and 443 and every developer subdomain (docs, api, developer, portal, support, status) is NXDOMAIN.
  evidence:
  - status: 0
    url: https://pavilion.io/
  - status: 0
    url: https://pavilion.io/.well-known/agent-card.json
  - status: 0
    url: https://pavilion.io/openapi.json
  - status: 200
    url: https://github.com/paviliondata
  reason: defunct
  state: none
created: '2026-08-26'
description: Pavilion Data Systems was a San Jose, California storage company founded in 2014 by Kiran Malwankar, Sundar Kanthadai and VR Satish. It built the Pavilion HyperParallel Flash Array (HFA) — a rack-scale NVMe-over-Fabrics array with up to 20 controllers and 72 SSDs in a 4U chassis — running its own HyperOS storage operating system, later extended with the HyperParallel File System for AI, analytics and HPC workloads. The product datasheet advertised flexible management through a RESTful API, DMTF Redfish and SNIA Swordfish, a web GUI and a CLI, plus vCenter, Kubernetes and OpenStack integrations, but that management reference shipped with the appliance and was never published at a public developer URL. The company ceased operations on 12 October 2022 after attempts to sell the business and to raise a further round both failed, and pavilion.io no longer serves HTTP.
layout: provider
modified: '2026-09-15'
name: Pavilion
nav: Providers
network: true
overview: Pavilion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Flash Storage, NVMe, and NVMe over Fabrics.
random_paper: 1
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pavilion-data/pavilion-data-2026-10-11T191617.png
security:
- kind: domain-security
  name: Pavilion Domain Security
  slug: pavilion-data-domain-security
  summary_line: HSTS
slug: pavilion-data
tags:
- Company
- Storage
- Flash Storage
- NVMe
- NVMe over Fabrics
- Data Infrastructure
- Enterprise Hardware
- High Performance Computing
- Defunct
---

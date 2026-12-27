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
  band: human-only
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API served on each Nimble Storage array (NimbleOS 5.x) for managing arrays, pools, volumes, snapshots, volume/snapshot collections, protection templates, initiator groups, access control records,
  name: NimbleOS REST API
  slug: nimbleos-rest-api
artifact_total: 3
common:
- group: other
  title: Hewlett Packard Enterprise
  type: ParentCompany
  url: https://apis.io/providers/hewlett-packard-enterprise/
- group: company
  title: ''
  type: Website
  url: http://www.nimblestorage.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hpe.com/platform/hpe-nimble-storage/home/
- group: docs
  title: ''
  type: Documentation
  url: https://infosight.hpe.com/InfoSight/media/cms/active/public/pubs_REST_API_Reference_NOS_51x.whz/jun1455055569904.html
- group: docs
  title: ''
  type: APIReference
  url: https://infosight.hpe.com/InfoSight/media/cms/active/public/pubs_REST_API_Reference_NOS_51x.whz/omq1488160167637.html
- group: company
  title: ''
  type: Blog
  url: https://developer.hpe.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NimbleStorage
- group: build
  href: https://artifacts.apis.io/nimble-storage/packages/nimble-storage-packages.yml
  title: ''
  type: Packages
  url: packages/nimble-storage-packages.yml
- group: build
  href: https://artifacts.apis.io/nimble-storage/packages/nimble-storage-packages.yml
  title: ''
  type: SDKs
  url: packages/nimble-storage-packages.yml
- group: auth
  href: https://artifacts.apis.io/nimble-storage/authentication/nimble-storage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nimble-storage-authentication.yml
- group: design
  href: https://artifacts.apis.io/nimble-storage/conventions/nimble-storage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nimble-storage-conventions.yml
- group: design
  href: https://artifacts.apis.io/nimble-storage/data-model/nimble-storage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nimble-storage-data-model.yml
- group: design
  href: https://artifacts.apis.io/nimble-storage/conformance/nimble-storage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nimble-storage-conformance.yml
- group: design
  href: https://artifacts.apis.io/nimble-storage/lifecycle/nimble-storage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nimble-storage-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/nimble-storage/mcp/nimble-storage-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nimble-storage-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nimble-storage/llms/nimble-storage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nimble-storage-llms.txt
- group: auth
  href: https://artifacts.apis.io/nimble-storage/security/nimble-storage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nimble-storage-domain-security.yml
created: '2026-07-17'
description: Nimble Storage is an enterprise flash and adaptive-flash storage platform, acquired by Hewlett Packard Enterprise in 2017 and now part of the HPE Nimble Storage / HPE Alletra 6000 product line. Its NimbleOS software exposes a REST API for programmatic management of arrays, storage pools, volumes, snapshots, initiator groups, and data-protection policies. The API is served per-array at https://<array>:5392/v1/ using session-token (X-Auth-Token) authentication, and HPE publishes first-party Python, Go, and Ansible client libraries for it. Originally venture-backed by Accel and Lightspeed Venture Partners, the company was added to the API Evangelist network and enriched from its public developer surface.
image: https://avatars.githubusercontent.com/u/9436637
layout: provider
modified: '2026-07-20'
name: Nimble Storage
nav: Providers
network: true
overview: 'Nimble Storage is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Big Data, Storage, Data Storage, and Infrastructure.


  Nimble Storage''s developer surface includes documentation, API reference, engineering blog, authentication, and 13 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.21
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 17.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nimble-storage/nimble-storage-2026-08-07T185308.png
security:
- kind: authentication
  name: Nimble Storage Authentication
  slug: nimble-storage-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Nimble Storage Domain Security
  slug: nimble-storage-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: nimble-storage
tags:
- Company
- Big Data
- Storage
- Data Storage
- Infrastructure
- Enterprise
- HPE
website: http://www.nimblestorage.com
---

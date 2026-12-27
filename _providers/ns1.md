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
  - '{''url'': ''https://ns1.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.ibm.com/products/ns1-connect — a different registrable domain (ns1.com -> ibm.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: half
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST/JSON API for managing NS1 (IBM NS1 Connect) authoritative DNS: zones, records, answers and filter chains, monitoring jobs, notification lists, data sources and feeds, account/team/user/API-key ma'
  name: NS1 Connect API
  slug: ns1-connect-api
artifact_total: 3
common:
- group: other
  title: IBM
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: auth
  href: https://artifacts.apis.io/ns1/security/ns1-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ns1-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ns1.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ibm.com/apis/catalog/ns1--ibm-ns1-connect-api/Introduction
- group: docs
  title: ''
  type: Documentation
  url: https://www.ibm.com/docs/en/ns1-connect
- group: docs
  title: ''
  type: APIReference
  url: https://developer.ibm.com/apis/catalog/ns1--ibm-ns1-connect-api/Introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ns1
- group: auth
  href: https://artifacts.apis.io/ns1/authentication/ns1-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ns1-authentication.yml
- group: design
  href: https://artifacts.apis.io/ns1/conventions/ns1-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ns1-conventions.yml
- group: design
  href: https://artifacts.apis.io/ns1/errors/ns1-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/ns1-error-codes.yml
- group: design
  href: https://artifacts.apis.io/ns1/lifecycle/ns1-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ns1-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/ns1/packages/ns1-packages.yml
  title: ''
  type: Packages
  url: packages/ns1-packages.yml
- group: build
  href: https://artifacts.apis.io/ns1/packages/ns1-packages.yml
  title: ''
  type: SDKs
  url: packages/ns1-packages.yml
- group: build
  href: https://artifacts.apis.io/ns1/cli/ns1-cli.yml
  title: ''
  type: CLI
  url: cli/ns1-cli.yml
- group: other
  href: https://artifacts.apis.io/ns1/grpc/ns1-bulkbeacon.proto
  title: ''
  type: Protobuf
  url: grpc/ns1-bulkbeacon.proto
- group: agent
  href: https://artifacts.apis.io/ns1/well-known/ns1-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ns1-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ns1/llms/ns1-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ns1-llms.txt
created: '2026-07-17'
description: NS1 (now IBM NS1 Connect) is a managed authoritative DNS, traffic management, and DDI platform. Its data-driven DNS steers traffic with real-time telemetry (Pulsar RUM), health-check monitoring, filter-chain traffic-steering policies, GeoDNS, and dedicated DNS. Everything is programmable through the NS1 REST API at api.nsone.net/v1, authenticated with an X-NSONE-Key API key, and supported by first-party SDKs (Python, Go, JavaScript, PHP), an Ansible module set, a Terraform provider, and a command-line interface. NS1 was acquired by IBM in 2022 and is delivered as IBM NS1 Connect; the api.nsone.net API host and v1 contract remain unchanged.
image: https://github.com/ns1.png
layout: provider
modified: '2026-07-20'
name: NS1
nav: Providers
network: true
overview: 'NS1 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Networking, DNS, Managed DNS, and Traffic Management.


  NS1''s developer surface includes documentation, API reference, authentication, CLI, and 13 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 25.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.03
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 25.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ns1/ns1-2026-08-07T185658.png
security:
- kind: authentication
  name: NS1 Authentication
  slug: ns1-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: NS1 Domain Security
  slug: ns1-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ns1
tags:
- Company
- Networking
- DNS
- Managed DNS
- Traffic Management
- DDI
- Infrastructure
website: https://ns1.com/
---

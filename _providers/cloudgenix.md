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
    cli: half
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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for the CloudGenix AppFabric / Cloud Controller — manage sites, elements (ION devices), WAN networks, application policies, and telemetry. Token-authenticated via the X-Auth-Token header.
  name: CloudGenix Cloud Controller API
  slug: cloudgenix-cloud-controller-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/cloudgenix/security/cloudgenix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudgenix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudgenix.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cloudgenix.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CloudGenix
- group: build
  href: https://artifacts.apis.io/cloudgenix/packages/cloudgenix-packages.yml
  title: ''
  type: Packages
  url: packages/cloudgenix-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudgenix/packages/cloudgenix-packages.yml
  title: ''
  type: SDKs
  url: packages/cloudgenix-packages.yml
- group: build
  href: https://artifacts.apis.io/cloudgenix/cli/cloudgenix-cli.yml
  title: ''
  type: CLI
  url: cli/cloudgenix-cli.yml
- group: auth
  href: https://artifacts.apis.io/cloudgenix/authentication/cloudgenix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudgenix-authentication.yml
created: '2026-07-17'
description: CloudGenix was a cloud-native SD-WAN (software-defined wide area network) company founded in 2013 and backed by Mayfield. Its AppFabric platform let enterprises build application-defined, policy-driven WANs managed from a cloud controller, with a full REST API (the CloudGenix Cloud Controller / AppFabric API) and first-party SDKs in Python, C#, Java, and JavaScript plus a CI-capable configuration CLI. Palo Alto Networks acquired CloudGenix in April 2020 for more than $420M and rebranded the product as Prisma SD-WAN, now part of the Prisma SASE portfolio. The public developer tooling remains published under the official CloudGenix GitHub organization.
image: https://avatars.githubusercontent.com/CloudGenix
layout: provider
modified: '2026-09-16'
name: Cloudgenix
nav: Providers
network: true
overview: 'Cloudgenix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SD-WAN, Networking, Cloud, and Software Defined Networking.


  Cloudgenix''s developer surface includes documentation, CLI, authentication, and 5 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 14.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.0
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudgenix/cloudgenix-2026-07-25T205705.png
security:
- kind: authentication
  name: Cloudgenix Authentication
  slug: cloudgenix-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cloudgenix Domain Security
  slug: cloudgenix-domain-security
  summary_line: TLSv1.2 · DMARC
slug: cloudgenix
tags:
- Company
- SD-WAN
- Networking
- Cloud
- Software Defined Networking
- Network Automation
- SASE
- Infrastructure
website: https://cloudgenix.com
---

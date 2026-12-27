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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 5
  name: Ukama Agentic Access
  operation_count: 27
  slug: ukama-agentic-access
  summary_line: 27 operations · 6 acting · 5 human-in-the-loop
api_count: 8
apis:
- description: 'Protocol Buffers service definitions for the Ukama cloud ''system of systems'': registry (networks, sites, nodes, members, invitations), subscriber (registry, SIM manager, SIM pool), data-plan (packages'
  name: Ukama Systems gRPC Services
  slug: systems-grpc
- description: GraphQL schema behind the Ukama operator console (served by the console backend-for-frontend), covering networks, sites, nodes, subscribers, SIMs, packages, billing, members, invitations, notification
  name: Ukama Console GraphQL API
  slug: console-graphql
- baseURL: http://localhost:18001
  baseurl_source: declared
  description: The Exec API from Ukama, for exec.
  name: Ukama Exec API
  slug: ukama-exec-api
- baseURL: http://localhost:18001
  baseurl_source: declared
  description: The Level API from Ukama, for level.
  name: Ukama Level API
  slug: ukama-level-api
- baseURL: http://localhost:18001
  baseurl_source: declared
  description: The Nodeinfo API from Ukama, for nodeinfo.
  name: Ukama NodeInfo API
  slug: ukama-nodeinfo-api
- baseURL: http://localhost:18001
  baseurl_source: declared
  description: The Ready API from Ukama, for ready.
  name: Ukama Ready API
  slug: ukama-ready-api
- baseURL: http://localhost:18001
  baseurl_source: declared
  description: The Terminate API from Ukama, for terminate.
  name: Ukama Terminate API
  slug: ukama-terminate-api
- baseURL: http://localhost:18001
  baseurl_source: declared
  description: The Update API from Ukama, for update.
  name: Ukama Update API
  slug: ukama-update-api
- baseURL: http://localhost:18001
  baseurl_source: declared
  description: The Ping API from Ukama, for ping.
  name: Ukama Ping API
  slug: ukama-ping-api
- baseURL: http://localhost:18001
  baseurl_source: declared
  description: The Reboot API from Ukama, for reboot.
  name: Ukama Reboot API
  slug: ukama-reboot-api
- baseURL: http://localhost:18001
  baseurl_source: declared
  description: The Status API from Ukama, for status.
  name: Ukama Status API
  slug: ukama-status-api
- baseURL: http://localhost:18001
  baseurl_source: declared
  description: The Version API from Ukama, for version.
  name: Ukama Version API
  slug: ukama-version-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/ukama/agentic-access/ukama-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ukama-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ukama/rules/ukama-rules.yml
  title: ''
  type: Spectral
  url: rules/ukama-rules.yml
- group: design
  href: https://artifacts.apis.io/ukama/data-model/ukama-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ukama-data-model.yml
- group: build
  href: https://artifacts.apis.io/ukama/cli/ukama-cli.yml
  title: ''
  type: CLI
  url: cli/ukama-cli.yml
- group: operate
  href: https://artifacts.apis.io/ukama/changelog/ukama-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ukama-changelog.yml
- group: design
  href: https://artifacts.apis.io/ukama/errors/ukama-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ukama-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ukama/conformance/ukama-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ukama-conformance.yml
- group: other
  href: https://artifacts.apis.io/ukama/hosts/ukama-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ukama-hosts.yml
- group: other
  href: https://artifacts.apis.io/ukama/vendors/ukama-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ukama-vendors.yml
- group: build
  href: https://artifacts.apis.io/ukama/packages/ukama-packages.yml
  title: ''
  type: SDKs
  url: packages/ukama-packages.yml
- group: build
  href: https://artifacts.apis.io/ukama/packages/ukama-packages.yml
  title: ''
  type: Packages
  url: packages/ukama-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.ukama.com/
- group: auth
  href: https://artifacts.apis.io/ukama/security/ukama-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ukama-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ukama
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ukama/ukama
- group: commercial
  title: ''
  type: License
  url: https://github.com/ukama/ukama/blob/main/LICENSE
- group: operate
  title: ''
  type: ContactUs
  url: https://www.ukama.com/company/contact-us/
created: '2026-12-24'
description: 'Ukama is a Y Combinator-backed company building an open-source cellular network platform for Micro-Operators: local organizations (power companies, ISPs and WISPs, community networks, remote enterprises, NGOs) that deploy and operate managed LTE networks with multi-kilometre coverage where traditional telecom does not reach. The platform combines Ukama hardware nodes, RAN and mobile core, SIMs, subscriber management, data plans, billing and monitoring. Its software is published under MPL-2.0 in the ukama/ukama GitHub repository, including gRPC service contracts for the cloud systems, a GraphQL schema for the operator console, and Swagger contracts for the on-node daemons.'
image: https://www.ukama.com/og.png
layout: provider
modified: '2026-12-24'
name: Ukama
nav: Providers
network: true
overview: 'Ukama publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Exec API, Level API, NodeInfo API, and 9 more. Tagged areas include Company, Telecommunications, LTE, Cellular Networks, and Open Source.


  The Ukama catalog on APIs.io includes 1 Spectral governance ruleset.


  Ukama''s developer surface includes CLI, changelog, and 15 more developer resources.'
plans:
- name: Ukama Plans Pricing
  plan_count: 0
  slug: ukama-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Ukama Rate Limits
  slug: ukama-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Ukama API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: ukama-rules
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.18
      facet: regulatory
      mean: 20.4
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 45.3
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Ukama Domain Security
  slug: ukama-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ukama
tags:
- Company
- Telecommunications
- LTE
- Cellular Networks
- Open Source
- Mobile Core
- Connectivity
- gRPC
- GraphQL
website: https://www.ukama.com/
---

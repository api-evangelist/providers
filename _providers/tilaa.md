---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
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
  score: 21.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.tilaa.com/v1
  baseurl_source: declared
  description: 'RESTful API to automate the management of Tilaa virtual machines (VPS): users, virtual machines and tasks, snapshots, presets, sites, metadata (cloud-config user data profiles) and SSH keys. Basic Aut'
  name: Tilaa REST API
  slug: tilaa-rest-api
- description: GraphQL API for the Tilaa platform (Nexaa serverless containers, container jobs, volumes, namespaces, private registries, cloud database clusters and message queues). OAuth 2.0 bearer tokens issued by
  name: Tilaa GraphQL Platform API
  slug: tilaa-graphql-platform-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/tilaa/capabilities/tilaa-capability-edges.yml
  title: Tilaa Business Capability Map
  type: CapabilityMap
  url: capabilities/tilaa-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/tilaa/plans/tilaa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tilaa-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tilaa/rules/tilaa-rules.yml
  title: ''
  type: Spectral
  url: rules/tilaa-rules.yml
- group: design
  href: https://artifacts.apis.io/tilaa/json-ld/tilaa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tilaa-context.jsonld
- group: design
  href: https://artifacts.apis.io/tilaa/vocabulary/tilaa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tilaa-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tilaa/data-model/tilaa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tilaa-data-model.yml
- group: design
  href: https://artifacts.apis.io/tilaa/conventions/tilaa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tilaa-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tilaa/security/tilaa-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tilaa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tilaa/security/tilaa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tilaa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tilaa/authentication/tilaa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tilaa-authentication.yml
- group: design
  href: https://artifacts.apis.io/tilaa/lifecycle/tilaa-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tilaa-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tilaa/conformance/tilaa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tilaa-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tilaa/well-known/tilaa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tilaa-well-known.yml
- group: other
  href: https://artifacts.apis.io/tilaa/hosts/tilaa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tilaa-hosts.yml
- group: other
  href: https://artifacts.apis.io/tilaa/vendors/tilaa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tilaa-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tilaa.com/
- group: auth
  href: https://artifacts.apis.io/tilaa/security/tilaa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tilaa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tilaa.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tilaa.com/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tilaa.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tilaa.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.tilaa.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tilaa.com/terms-and-conditions
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.tilaa.com/hc/en-us
- group: docs
  title: ''
  type: Documentation
  url: https://support.tilaa.com/hc/en-us/articles/36103674883602-Tilaa-API-Reference
- group: docs
  title: ''
  type: APIReference
  url: https://support.tilaa.com/hc/en-us/articles/36103674883602-Tilaa-API-Reference
- group: start
  title: ''
  type: GettingStarted
  url: https://support.tilaa.com/hc/en-us/articles/360026695331
- group: start
  title: ''
  type: Login
  url: https://my.tilaa.com/
created: '2026-11-24'
description: Tilaa is a Dutch cloud hosting provider operating its own datacenters in the Netherlands, offering virtual private servers (VPS), Big Disk storage, managed cloud databases, message queues and the Nexaa serverless container platform. It documents a Basic-auth REST API at api.tilaa.com/v1 for managing VPS instances, snapshots, metadata profiles and SSH keys, and an OAuth 2.0 (Keycloak) GraphQL platform API at graphql.tilaa.com for containers, volumes, namespaces, cloud database clusters and message queues.
image: https://tilaa.com/web/image/website/1/logo?unique=5021db0
json_schemas:
- name: PostV1MetadataRequest
  property_count: 2
  slug: tilaa-post-v1-metadata-request
- name: PostV1SshKeysRequest
  property_count: 3
  slug: tilaa-post-v1-ssh-keys-request
- name: PostV1VirtualMachinesRequest
  property_count: 10
  slug: tilaa-post-v1-virtual-machines-request
jsonld:
- class_count: 3
  name: Tilaa Context
  property_count: 14
  slug: tilaa-context
layout: provider
modified: '2026-11-24'
name: Tilaa
nav: Providers
network: true
overview: 'Tilaa is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Cloud Hosting, VPS, Infrastructure, and Serverless Containers.


  The Tilaa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tilaa''s developer surface includes authentication, engineering blog, pricing, support, documentation, API reference, getting-started guide, and 21 more developer resources.'
plans:
- name: Tilaa Plans Pricing
  plan_count: 4
  slug: tilaa-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Tilaa Rate Limits
  slug: tilaa-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Tilaa API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: tilaa-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 42.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.5
  coverage:
    artifact_dirs: 23
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 32.6
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tilaa Authentication
  slug: tilaa-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tilaa Domain Security
  slug: tilaa-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tilaa Vulnerability Disclosure
  slug: tilaa-vulnerability-disclosure
  summary_line: contact published
slug: tilaa
tags:
- Company
- Cloud Hosting
- VPS
- Infrastructure
- Serverless Containers
- Database
- GraphQL
- Netherlands
website: https://tilaa.com/
---

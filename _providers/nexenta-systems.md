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
api_count: 1
apis:
- description: Developer portal provides API reference and documentation but no machine‑readable contract was found.
  name: Nexenta API
  slug: nexenta-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nexenta-systems/well-known/nexenta-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexenta-systems-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexenta-systems/hosts/nexenta-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexenta-systems-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://nexenta.com/products/downloads/register-nexentaconnect-view-edition
- group: company
  title: ''
  type: Newsroom
  url: https://nexenta.com/company/media/press-releases/ask-tarkan-maner-anything
- group: start
  title: ''
  type: GettingStarted
  url: https://nexenta.com/company/resources/whitepapers/getting-started-nexetacloud-solutions-guide
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/nexenta-systems/security/nexenta-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexenta-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nexenta.com/
- group: company
  title: ''
  type: Blog
  url: http://blog.nexenta.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.nexenta.com
- group: docs
  title: ''
  type: Documentation
  url: https://nexenta.com/support
- group: operate
  title: ''
  type: Support
  url: https://nexenta.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nexenta.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nexenta.com/terms-of-use
coverage:
  checked: '2026-12-17'
  detail: Developer portal pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discoverable.
  evidence:
  - status: 200
    url: https://portal.nexenta.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Nexenta Systems provides enterprise‑grade software‑defined storage solutions that enable organizations to virtualize, manage, and protect data across flash, hybrid, and traditional HDD environments. Their portfolio includes NexentaStor, NexentaFusion, and NexentaConnect, delivering high performance, low latency, and flexible scaling for file, block, and object workloads. The company emphasizes open‑source driven technology, multi‑cloud integration, and comprehensive data protection features for modern applications.
layout: provider
modified: '2026-12-16'
name: Nexenta Systems
nav: Providers
network: true
overview: 'Nexenta Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Storage, Software-Defined Storage, Enterprise, Open Source, and Data Protection.


  Nexenta Systems'' developer surface includes signup flow, getting-started guide, engineering blog, documentation, support, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 19.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.75
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 62.5
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nexenta Systems Domain Security
  slug: nexenta-systems-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nexenta-systems
tags:
- Storage
- Software-Defined Storage
- Enterprise
- Open Source
- Data Protection
website: https://nexenta.com/
---

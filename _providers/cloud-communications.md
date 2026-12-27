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
- description: API reference for Cloud Communications Alliance services
  name: Cloud Communications API
  slug: cloud-communications-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cloud-communications/hosts/cloud-communications-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloud-communications-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cloud-communications/security/cloud-communications-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloud-communications-domain-security.yml
- group: company
  title: ''
  type: website
  url: https://www.cloudcommunications.com
- group: start
  title: ''
  type: developerPortal
  url: https://www.cloudcommunications.com
- group: docs
  title: ''
  type: documentation
  url: https://www.cloudcommunications.com
- group: company
  title: ''
  type: blog
  url: https://www.cloudcommunications.com/blog
coverage:
  detail: Documentation is available at the website but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://api.cloudcommunications.com/openapi.json
  - status: 0
    url: https://api.cloudcommunications.com/openapi.yaml
  - status: 0
    url: https://api.cloudcommunications.com/swagger.json
  - status: 0
    url: https://api.cloudcommunications.com/v1/openapi.json
  - status: 0
    url: https://api.cloudcommunications.com/api-docs
  - status: 0
    url: https://api.cloudcommunications.com/docs
  - status: 0
    url: https://api.cloudcommunications.com/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: The Cloud Communications Alliance (CCA) is a peer association dedicated to advancing the cloud communications industry. It connects over 150 cloud communications companies, offering events, advocacy, research, and a member portal. The alliance provides resources such as a blog, podcasts, webinars, and a comprehensive directory of providers, aiming to foster collaboration and growth across the sector.
layout: provider
modified: '2026-11-29'
name: Cloud Communications
nav: Providers
network: true
overview: 'Cloud Communications is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Communications, Alliance, Peer Association, Cloud Industry, and Networking.


  Cloud Communications'' developer surface includes documentation, engineering blog, and 4 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.43
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cloud Communications Domain Security
  slug: cloud-communications-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloud-communications
tags:
- Cloud Communications
- Alliance
- Peer Association
- Cloud Industry
- Networking
---

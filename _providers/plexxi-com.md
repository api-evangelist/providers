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
- group: other
  href: https://artifacts.apis.io/plexxi-com/hosts/plexxi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plexxi-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/plexxi-com/security/plexxi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plexxi-com-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plexxi
coverage:
  checked: '2026-12-23'
  detail: plexxi.com 301-redirects to arubanetworks.com/solutions/data-center-modernization (HTTPS fails with a hostname-mismatch certificate) and the Plexxi GitHub org is now "Aruba Fabric Composer (formerly Plexxi)", whose only OpenAPI describes HPE Aruba Fabric Composer, already catalogued under aruba and aruba-hpe.
  evidence:
  - status: 301
    url: http://plexxi.com
  - status: tls-error
    url: https://plexxi.com
  - status: 200
    url: https://github.com/plexxi
  reason: defunct
  state: none
created: '2026-12-23'
description: Plexxi was a software-defined networking startup, backed by GV and Lightspeed Venture Partners, that built data-center fabric and network orchestration software. It was acquired by Hewlett Packard Enterprise and its composable fabric product continued as Aruba Fabric Composer; plexxi.com now 301-redirects to an arubanetworks.com data-center page and its GitHub organization is titled "Aruba Fabric Composer (formerly Plexxi)". Plexxi no longer operates an independent developer surface. The successor Fabric Composer API is catalogued under the Aruba providers, and this record duplicates the existing plexxi entry.
layout: provider
modified: '2026-12-23'
name: Plexxi
nav: Providers
network: true
overview: Plexxi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Networking, SDN, Data Center, and Acquired.
random_paper: 30
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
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
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plexxi Domain Security
  slug: plexxi-com-domain-security
  summary_line: DMARC
slug: plexxi-com
tags:
- Company
- Networking
- SDN
- Data Center
- Acquired
- Defunct
---

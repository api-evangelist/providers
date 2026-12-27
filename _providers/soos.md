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
  href: https://artifacts.apis.io/soos/hosts/soos-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/soos-hosts.yml
- group: other
  href: https://artifacts.apis.io/soos/vendors/soos-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/soos-vendors.yml
- group: auth
  href: https://artifacts.apis.io/soos/security/soos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soos.io/
coverage:
  checked: '2026-12-24'
  detail: Every soos.io host (soos.io, www, app, kb) answers HTTP 410 with "SOOS.io has shut down. This site / service no longer exists.", so there is no live API or developer program to profile.
  evidence:
  - status: 410
    url: https://soos.io/
  - status: 410
    url: https://app.soos.io/
  - status: 410
    url: https://kb.soos.io/
  reason: defunct
  state: none
created: '2026-12-21'
description: SOOS was a developer security company that made software composition analysis (SCA) tools to monitor and fix open source vulnerability and license issues, distributed through CI/CD integrations such as a CircleCI orb (soos-io/sca) and npm/PyPI client packages. As of 2026-12-24 every soos.io host (soos.io, www, app, kb) answers HTTP 410 with the message "SOOS.io has shut down. This site / service no longer exists." and the soos-io GitHub organization holds no public repositories, so the company and its API platform are defunct.
layout: provider
modified: '2026-12-24'
name: SOOS
nav: Providers
network: true
overview: SOOS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Software Composition Analysis, Open Source Security, and Vulnerability Management.
random_paper: 12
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
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SOOS Domain Security
  slug: soos-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: soos
tags:
- Company
- Security
- Software Composition Analysis
- Open Source Security
- Vulnerability Management
- Defunct
website: https://soos.io/
---

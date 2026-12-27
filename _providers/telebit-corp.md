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
- description: Telebit provides tunneling and webhook testing services accessible via its platform.
  name: Telebit API
  slug: telebit-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/telebit-corp/security/telebit-corp-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/telebit-corp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/telebit-corp/well-known/telebit-corp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/telebit-corp-security.txt
- group: agent
  href: https://artifacts.apis.io/telebit-corp/well-known/telebit-corp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telebit-corp-well-known.yml
- group: other
  href: https://artifacts.apis.io/telebit-corp/hosts/telebit-corp-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/telebit-corp-hosts.yml
- group: auth
  href: https://artifacts.apis.io/telebit-corp/security/telebit-corp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/telebit-corp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/telebit-corp/security/telebit-corp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telebit-corp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://telebit.cloud
coverage:
  checked: '2026-12-22'
  detail: Home page provides HTML docs but no OpenAPI/Swagger spec was found.
  evidence:
  - status: 404
    url: https://telebit.cloud/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Telebit provides a peer-to-peer tunneling service that lets developers expose local servers to the internet securely. The platform offers HTTPS tunnels, file sharing, API webhook testing, and SSH access without configuring firewalls. Telebit’s mission is to build a more open web, supported by sponsors and a community of developers.
layout: provider
modified: '2026-12-22'
name: Telebit Corp
nav: Providers
network: true
overview: Telebit Corp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tunneling, Developer Tools, Open Web, and Peer-to-Peer.
random_paper: 26
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 7.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.4
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Telebit Corp Domain Security
  slug: telebit-corp-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Telebit Corp Vulnerability Disclosure
  slug: telebit-corp-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: telebit-corp
tags:
- Company
- Tunneling
- Developer Tools
- Open Web
- Peer-to-Peer
website: https://telebit.cloud
---

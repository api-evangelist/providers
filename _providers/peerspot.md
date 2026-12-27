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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/peerspot/security/peerspot-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/peerspot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/peerspot/well-known/peerspot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/peerspot-security.txt
- group: agent
  href: https://artifacts.apis.io/peerspot/well-known/peerspot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peerspot-well-known.yml
- group: other
  href: https://artifacts.apis.io/peerspot/hosts/peerspot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/peerspot-hosts.yml
- group: other
  href: https://artifacts.apis.io/peerspot/vendors/peerspot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/peerspot-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://peerspot.co/SignUp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://peerspot.co/privacy
- group: auth
  href: https://artifacts.apis.io/peerspot/security/peerspot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/peerspot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/peerspot/security/peerspot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peerspot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peerspot.co/
coverage:
  checked: '2026-12-18'
  detail: OpenAPI spec not found at https://api.peerspot.co/openapi.json (404).
  evidence:
  - status: 404
    url: https://api.peerspot.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: PeerSpot provides a whitepaper library platform that partners with thought leaders to deliver sponsored white papers relevant to business professionals worldwide. The site offers curated content across various industries, aiming to inform and support decision‑making for global business audiences.
image: https://peerspot.co/images/og/peerspotlogo.png
layout: provider
modified: '2026-12-18'
name: PeerSpot
nav: Providers
network: true
overview: 'PeerSpot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  PeerSpot''s developer surface includes signup flow and 9 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 8.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.27
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PeerSpot Domain Security
  slug: peerspot-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: PeerSpot Vulnerability Disclosure
  slug: peerspot-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: peerspot
tags:
- Company
website: https://peerspot.co/
---

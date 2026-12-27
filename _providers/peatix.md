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
  href: https://artifacts.apis.io/peatix/security/peatix-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/peatix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/peatix/well-known/peatix-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/peatix-security.txt
- group: auth
  href: https://artifacts.apis.io/peatix/well-known/peatix-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/peatix-api-security.txt
- group: agent
  href: https://artifacts.apis.io/peatix/well-known/peatix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peatix-well-known.yml
- group: other
  href: https://artifacts.apis.io/peatix/hosts/peatix-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/peatix-hosts.yml
- group: other
  href: https://artifacts.apis.io/peatix/vendors/peatix-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/peatix-vendors.yml
- group: build
  href: https://artifacts.apis.io/peatix/packages/peatix-packages.yml
  title: ''
  type: SDKs
  url: packages/peatix-packages.yml
- group: build
  href: https://artifacts.apis.io/peatix/packages/peatix-packages.yml
  title: ''
  type: Packages
  url: packages/peatix-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Peatix
- group: auth
  href: https://artifacts.apis.io/peatix/security/peatix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/peatix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/peatix/security/peatix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peatix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://peatix.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://api.peatix.com/api/mcp
  - status: 403
    url: https://peatix.com/api/mcp
  - status: 200
    url: https://peatix.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Peatix is an event management platform that enables organizers to create, promote, and sell tickets for events both online and offline. It offers robust tools for community building, group management, and event analytics, with transparent low fees and customer‑centric support. The service is available via web and mobile apps, supporting a wide range of event types and sizes.
image: https://cdn.peatix.com/assets/production/static/images/visit-japan-og-1c4508e6d409e9c44a93352acc7cddc9.png
layout: provider
modified: '2026-12-18'
name: Peatix
nav: Providers
network: true
overview: Peatix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event Management, Ticketing, Community-Building, and Software-as-a-Service.
random_paper: 11
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 9.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.8
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Peatix Domain Security
  slug: peatix-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Peatix Vulnerability Disclosure
  slug: peatix-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: peatix
tags:
- Company
- Event Management
- Ticketing
- Community-Building
- Software-as-a-Service
website: https://peatix.com
---

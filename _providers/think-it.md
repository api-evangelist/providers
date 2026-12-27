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
- description: Think IT does not appear to expose a public API; the website provides service information only.
  name: Think IT API
  slug: think-it-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/think-it/vendors/think-it-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/think-it-vendors.yml
- group: other
  href: https://artifacts.apis.io/think-it/hosts/think-it-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/think-it-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.thinkit.tech
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.thinkit.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://help.thinkit.tech/
- group: auth
  href: https://artifacts.apis.io/think-it/security/think-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/think-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thinkit.tech/
coverage:
  checked: '2026-12-22'
  detail: Think IT provides IT services but does not expose a public API.
  evidence:
  - status: 200
    url: https://thinkit.tech/
  reason: not-a-software-company
  state: none
created: '2026-12-22'
description: Think IT provides on-demand IT services and management, including network security, cloud computing, data storage, and VOIP setup. They serve a range of clients such as healthcare transport and service groups, emphasizing responsive support and customized solutions. Their offerings cover computer setup, backup solutions, and ongoing technology consulting to streamline client operations.
image: https://thinkit.tech/wp-content/uploads/elementor/thumbs/aruba-qhttpp53l5y2fily3fnc6n2bgtfg4dtsikzpub8smo.png
layout: provider
modified: '2026-12-22'
name: Think IT
nav: Providers
network: true
overview: 'Think IT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include IT Services, Managed Service, Cloud Computing, Network Security, and Support.


  Think IT''s developer surface includes support, documentation, and 5 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 10.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.27
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 0.0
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
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Think IT Domain Security
  slug: think-it-domain-security
  summary_line: TLSv1.3 · DMARC
slug: think-it
tags:
- IT Services
- Managed Service
- Cloud Computing
- Network Security
- Support
website: https://thinkit.tech/
---

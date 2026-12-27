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
- description: API referenced by provider but no machine-readable contract discovered.
  name: Montavista API
  slug: montavista-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.mvista.com/en/blog
- group: other
  href: https://artifacts.apis.io/montavista73ff/hosts/montavista73ff-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/montavista73ff-hosts.yml
- group: auth
  href: https://artifacts.apis.io/montavista73ff/security/montavista73ff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/montavista73ff-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mvista.com
coverage:
  checked: '2026-12-19'
  detail: Documentation site is public but serves only a JavaScript-rendered shell, preventing machine-readable extraction.
  evidence:
  - status: 200
    url: https://www.mvista.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: MontaVista Software provides commercial Linux solutions for embedded product teams and enterprise IT teams. It offers CGX Linux, board support packages, real‑time and security engineering for long‑lifecycle devices, and MVShield to extend and secure CentOS, Rocky Linux and AlmaLinux deployments. The company serves customers in telecom, industrial IoT, aerospace, medical and other mission‑critical markets.
layout: provider
modified: '2026-12-16'
name: Montavista73ff
nav: Providers
network: true
overview: 'Montavista73ff is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Embedded Linux, Enterprise Linux, Carrier Grade, Real-Time, and Security.


  Montavista73ff''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.4
      score: 1.9
      weight: 0.15
    base: 5.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Montavista73ff Domain Security
  slug: montavista73ff-domain-security
  summary_line: TLSv1.3 · DMARC
slug: montavista73ff
tags:
- Embedded Linux
- Enterprise Linux
- Carrier Grade
- Real-Time
- Security
- Lifecycle Support
- Industrial IoT
- Telecommunications
website: https://www.mvista.com
---

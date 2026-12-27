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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference not publicly documented; no machine‑readable contract discovered.
  name: D-Fend Solutions API
  slug: d-fend-solutions-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/d-fend-solutions/llms/d-fend-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/d-fend-solutions-llms.txt
- group: other
  href: https://artifacts.apis.io/d-fend-solutions/hosts/d-fend-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/d-fend-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/d-fend-solutions/vendors/d-fend-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/d-fend-solutions-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://d-fendsolutions.com/professional-services/support/
- group: company
  title: ''
  type: Newsroom
  url: https://d-fendsolutions.com/newsroom/
- group: other
  title: ''
  type: Leadership
  url: https://d-fendsolutions.com/about-us/leadership/
- group: company
  title: ''
  type: Blog
  url: https://d-fendsolutions.com/blog/
- group: auth
  href: https://artifacts.apis.io/d-fend-solutions/security/d-fend-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/d-fend-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://d-fendsolutions.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://d-fendsolutions.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://d-fendsolutions.com/terms-of-use/
coverage:
  checked: '2026-11-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing documented hosts.
  evidence:
  - status: 200
    url: https://d-fendsolutions.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: D-Fend Solutions provides advanced counter‑drone technologies, offering detection, mitigation, and control systems for protecting airspace against unauthorized UAVs. Their portfolio includes EnforceAir, EnforceAir PLUS, and EnforceAir2 platforms, serving sectors such as national security, law enforcement, airports, and critical infrastructure. The company emphasizes rapid deployment, multi‑sensor integration, and customizable solutions for both public and private clients.
image: https://d-fendsolutions.com/wp-content/uploads/2022/07/KETF0E.webp
layout: provider
modified: '2026-11-30'
name: D-Fend Solutions
nav: Providers
network: true
overview: 'D-Fend Solutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Counter-Drone, Security, UAV, and Defense.


  D-Fend Solutions'' developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.93
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: D-Fend Solutions Domain Security
  slug: d-fend-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: d-fend-solutions
tags:
- Company
- Counter-Drone
- Security
- UAV
- Defense
website: https://d-fendsolutions.com/
---

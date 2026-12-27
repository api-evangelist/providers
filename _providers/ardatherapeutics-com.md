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
  href: https://artifacts.apis.io/ardatherapeutics-com/hosts/ardatherapeutics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ardatherapeutics-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ardatherapeutics-com/vendors/ardatherapeutics-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ardatherapeutics-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ardatx.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.ardatx.com/team
- group: auth
  href: https://artifacts.apis.io/ardatherapeutics-com/security/ardatherapeutics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ardatherapeutics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ardatx.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://ardatherapeutics.com
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Arda Therapeutics is a biotech company focused on developing targeted cell depletion therapies to treat autoimmune and inflammatory diseases. Backed by leading investors including Andreessen Horowitz, GV, and Two Sigma Ventures, the company aims to advance precision medicine through innovative cell engineering platforms. Recent Series A funding of $43M supports its R&D and expansion efforts.
image: https://images.squarespace-cdn.com/content/v1/64518a36823de3225191bf6d/ffa08269-186c-481a-b306-6ebbfcd5bae3/Arda+Therapeutics+Logo_RGB.png
layout: provider
modified: '2026-10-22'
name: Arda Therapeutics
nav: Providers
network: true
overview: Arda Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Cell Therapy, Autoimmune, and Precision Medicine.
random_paper: 29
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.41
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ardatherapeutics-com/ardatherapeutics-com-2026-11-03T121111.png
security:
- kind: domain-security
  name: Arda Therapeutics Domain Security
  slug: ardatherapeutics-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: ardatherapeutics-com
tags:
- Company
- Biotechnology
- Cell Therapy
- Autoimmune
- Precision Medicine
website: https://www.ardatx.com
---

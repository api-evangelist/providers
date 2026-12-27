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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/edgewise-therapeutics/well-known/edgewise-therapeutics-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edgewise-therapeutics-well-known.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edgewisetx.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edgewisetx.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://investors.edgewisetx.com/news
- group: other
  title: ''
  type: Leadership
  url: https://edgewisetx.com/team/john-moore/
- group: other
  href: https://artifacts.apis.io/edgewise-therapeutics/hosts/edgewise-therapeutics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/edgewise-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/edgewise-therapeutics/vendors/edgewise-therapeutics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/edgewise-therapeutics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/edgewise-therapeutics/security/edgewise-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgewise-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edgewisetx.com
coverage:
  checked: '2026-12-21'
  detail: Homepage redirects via JavaScript without providing readable documentation.
  evidence:
  - status: 200
    url: https://www.edgewisetherapeutics.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: Edgewise Therapeutics is a biotechnology company developing novel therapeutics for serious cardiovascular diseases. Based in Texas, the firm focuses on muscle-related conditions and aims to bring innovative treatments to patients. The company’s public presence includes a corporate website that describes its mission, pipeline, and leadership, though detailed API documentation is not yet publicly available. Edgewise emphasizes scientific expertise and collaboration with partners to advance its therapeutic programs.
image: https://edgewisetx.com/wp-content/uploads/2024/09/edgewise-logo.jpg
layout: provider
modified: '2026-11-30'
name: Edgewise Therapeutics
nav: Providers
network: true
overview: Edgewise Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Therapeutics, Cardiovascular, Muscle, and Texas.
random_paper: 27
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 8.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.6
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 1.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Edgewise Therapeutics Domain Security
  slug: edgewise-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: edgewise-therapeutics
tags:
- Biotechnology
- Therapeutics
- Cardiovascular
- Muscle
- Texas
website: https://edgewisetx.com
---

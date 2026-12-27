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
  href: https://artifacts.apis.io/safesize/hosts/safesize-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/safesize-hosts.yml
- group: other
  href: https://artifacts.apis.io/safesize/vendors/safesize-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/safesize-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.safesize.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.safesize.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.safesize.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://www.safesize.com/team/
- group: company
  title: ''
  type: Blog
  url: https://www.safesize.com/blog/
- group: auth
  href: https://artifacts.apis.io/safesize/security/safesize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safesize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.safesize.com
coverage:
  checked: '2026-12-19'
  detail: No OpenAPI or other contract found; docs pages return 404 for spec URLs.
  evidence:
  - status: 404
    url: https://www.safesize.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Safesize provides 3D scanning solutions for footwear, offering both in‑store ScanMate hardware and online FitMate software to help consumers find shoes that fit. Their mission is to reduce foot injuries and waste by matching people with the right shoes through advanced imaging and AI. The company emphasizes sustainability, user experience, and data‑driven fitting technology across retail and e‑commerce channels.
layout: provider
modified: '2026-12-18'
name: Safesize
nav: Providers
network: true
overview: 'Safesize is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Footwear, 3D Scanning, Fit Tech, and Sustainability.


  Safesize''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: unknown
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
  name: Safesize Domain Security
  slug: safesize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: safesize
tags:
- Company
- Footwear
- 3D Scanning
- Fit Tech
- Sustainability
website: https://www.safesize.com
---

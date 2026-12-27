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
  href: https://artifacts.apis.io/bugswagger/hosts/bugswagger-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bugswagger-hosts.yml
- group: other
  href: https://artifacts.apis.io/bugswagger/vendors/bugswagger-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bugswagger-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bugswagger.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://bugswagger.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://bugswagger.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bugswagger
- group: auth
  href: https://artifacts.apis.io/bugswagger/security/bugswagger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bugswagger-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bugswagger.com
- group: other
  href: https://artifacts.apis.io/bugswagger/privacy/bugswagger-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bugswagger-privacy-policy.yml
coverage:
  checked: '2026-10-06'
  detail: Home page returns a JavaScript shell with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://bugswagger.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-06'
description: BugSwagger provides senior security engineers who hand‑test web, API, mobile, cloud, and red‑team assessments. Their services include thorough penetration testing with real findings, detailed reports, and retesting. The team emphasizes manual testing over automated scanners, offering expert insight without junior outsourcing.
image: https://bugswagger.com/logo.png
layout: provider
modified: '2026-10-06'
name: Bugswagger
nav: Providers
network: true
overview: 'Bugswagger is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Bugswagger''s developer surface includes pricing, engineering blog, and 7 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.06
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 4.8
  previous_composite: 8.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bugswagger/bugswagger-2026-11-03T122730.png
security:
- kind: domain-security
  name: Bugswagger Domain Security
  slug: bugswagger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bugswagger
tags:
- Company
website: https://bugswagger.com
---

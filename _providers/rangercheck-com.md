---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- description: RangerCheck provides a free security scanning service that examines publicly accessible aspects of web applications, checking for exposed API keys, public source maps, missing security headers, and op
  name: RangerCheck API
  slug: rangercheck-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/rangercheck-com/hosts/rangercheck-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rangercheck-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rangercheck-com/vendors/rangercheck-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rangercheck-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rangercheck-com/security/rangercheck-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rangercheck-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rangercheck.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://rangercheck.com/
- group: company
  title: ''
  type: About
  url: https://rangercheck.com/about-the-scan
coverage:
  checked: '2026-11-22'
  detail: Home page loads a JavaScript‑rendered SPA, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://rangercheck.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: RangerCheck provides a free security scanning service that examines publicly accessible aspects of web applications. It checks for exposed API keys, public source maps, missing security headers, and open database rules. The service offers plain-language reports with exact remediation steps, and includes optional monitoring for ongoing protection. No account or login is required for the initial free scan.
image: https://rangercheck.com/opengraph-image.png?opengraph-image.0_hgoat6wp4ql.png
layout: provider
modified: '2026-11-22'
name: RangerCheck
nav: Providers
network: true
overview: 'RangerCheck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Monitoring, Web App, and Privacy.


  RangerCheck''s developer surface includes pricing and 5 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.59
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RangerCheck Domain Security
  slug: rangercheck-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rangercheck-com
tags:
- Security
- Monitoring
- Web App
- Privacy
website: https://rangercheck.com/
---

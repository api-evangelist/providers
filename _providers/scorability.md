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
  href: https://artifacts.apis.io/scorability/hosts/scorability-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scorability-hosts.yml
- group: other
  href: https://artifacts.apis.io/scorability/vendors/scorability-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scorability-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scorability.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scorability.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://scorability.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scorability
- group: auth
  href: https://artifacts.apis.io/scorability/security/scorability-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scorability-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scorability.com/
coverage:
  checked: '2026-12-21'
  detail: OpenAPI spec not found at https://scorability.com/openapi.json (404)
  evidence:
  - status: 404
    url: https://scorability.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: 'Scorability is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://scorability.com/wp-content/uploads/2026/10/Scorability_1200x630.png
layout: provider
modified: '2026-12-21'
name: Scorability
nav: Providers
network: true
overview: 'Scorability is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, College Sports, and Sports Software.


  Scorability''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 7.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.04
  coverage:
    artifact_dirs: 7
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 30.4
    operational_transparency: 4.8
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Scorability Domain Security
  slug: scorability-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scorability
tags:
- Recruiting
- College Sports
- Sports Software
website: https://scorability.com/
---

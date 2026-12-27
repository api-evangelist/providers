---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/atomandbits-com/llms/atomandbits-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atomandbits-com-llms.txt
- group: other
  href: https://artifacts.apis.io/atomandbits-com/hosts/atomandbits-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atomandbits-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/atomandbits-com/vendors/atomandbits-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atomandbits-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://atomandbits.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://atomandbits.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://atomandbits.com/guides/how-to-choose-a-healthcare-cto/
- group: auth
  href: https://artifacts.apis.io/atomandbits-com/security/atomandbits-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomandbits-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atomandbits.com/
- group: other
  href: https://artifacts.apis.io/atomandbits-com/privacy/atomandbits-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atomandbits-com-privacy-policy.yml
coverage:
  checked: '2026-11-02'
  detail: Atom & Bits provides consulting services and does not expose a public API.
  evidence:
  - status: 404
    url: https://atomandbits.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-01'
description: 'atomandbits-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://atomandbits.com/assets/og-2026-10.png
layout: provider
modified: '2026-11-01'
name: atomandbits-com
nav: Providers
network: true
overview: 'atomandbits-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  atomandbits-com''s developer surface includes support, documentation, and 7 more developer resources.'
plans:
- name: atomandbits-com Plans Pricing
  plan_count: 0
  slug: atomandbits-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: atomandbits-com Rate Limits
  slug: atomandbits-com-rate-limits
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.57
  coverage:
    artifact_dirs: 22
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 37.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atomandbits-com/atomandbits-com-2026-12-08T193201.png
security:
- kind: authentication
  name: atomandbits-com Authentication
  slug: atomandbits-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: atomandbits-com Domain Security
  slug: atomandbits-com-domain-security
  summary_line: TLSv1.3
slug: atomandbits-com
tags:
- Company
website: https://atomandbits.com/
---

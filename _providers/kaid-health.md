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
- description: PurpleLab health data platform offering audience products and data services.
  name: PurpleLab
  slug: purplelab
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kaid-health/llms/kaid-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaid-health-llms.txt
- group: other
  href: https://artifacts.apis.io/kaid-health/hosts/kaid-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaid-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaid-health/vendors/kaid-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaid-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://purplelab.com/terms-and-conditions-2026-01-29
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://purplelab.com/privacy?hsLang=en
- group: docs
  title: ''
  type: Documentation
  url: https://dev.purplelab.com/
- group: auth
  href: https://artifacts.apis.io/kaid-health/security/kaid-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaid-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://purplelab.com/
coverage:
  checked: '2026-12-05'
  detail: All attempted OpenAPI fetches redirected to SSO login pages, indicating authentication is required.
  evidence:
  - status: 200
    url: https://dev.purplelab.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-04'
description: 'KAID Health is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://purplelab.com/hubfs/PL-Logo-Purple-sitetemp.jpg
layout: provider
modified: '2026-12-04'
name: KAID Health
nav: Providers
network: true
overview: 'KAID Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  KAID Health''s developer surface includes documentation and 7 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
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
screenshot: https://apis.io/screenshots/kaid-health/kaid-health-2026-12-08T222325.png
security:
- kind: domain-security
  name: KAID Health Domain Security
  slug: kaid-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kaid-health
tags:
- Company
website: https://purplelab.com/
---

---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: Mmhmm provides video presentation tools; the developer portal is at Airtime pricing page.
  name: Mmhmm API
  slug: mmhmm-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mmhmm/plans/mmhmm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mmhmm-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mmhmm/llms/mmhmm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mmhmm-llms.txt
- group: other
  href: https://artifacts.apis.io/mmhmm/hosts/mmhmm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mmhmm-hosts.yml
- group: other
  href: https://artifacts.apis.io/mmhmm/vendors/mmhmm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mmhmm-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.airtime.com/en/legal/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airtime.com/en/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.airtime.com/hc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mmhmm.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.airtime.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.airtime.com/en/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.airtime.com/
- group: auth
  href: https://artifacts.apis.io/mmhmm/security/mmhmm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mmhmm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mmhmm.app
coverage:
  checked: '2026-12-16'
  detail: GraphQL and MCP endpoints return 401, blocking contract discovery.
  evidence:
  - status: 401
    url: https://api.mmhmm.app/graphql
  - status: 401
    url: https://api.mmhmm.app/mcp
  reason: auth-required
  state: gated
created: '2026-12-16'
description: 'Mmhmm is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://cdn.sanity.io/images/nvxtjwht/airtime/142a9f2195b272ac6f6327ff1afac029a0d6eec5-1200x630.png
layout: provider
modified: '2026-12-16'
name: Mmhmm
nav: Providers
network: true
overview: 'Mmhmm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Remote Collaboration and Screen Recording.


  Mmhmm''s developer surface includes support, pricing, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Mmhmm Plans Pricing
  plan_count: 5
  slug: mmhmm-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 19.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mmhmm Domain Security
  slug: mmhmm-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mmhmm
tags:
- Remote Collaboration
- Screen Recording
website: https://www.mmhmm.app
---

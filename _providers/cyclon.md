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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/cyclon/plans/cyclon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cyclon-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/cyclon/hosts/cyclon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cyclon-hosts.yml
- group: other
  href: https://artifacts.apis.io/cyclon/vendors/cyclon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cyclon-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://cyclon.ai/
- group: auth
  href: https://artifacts.apis.io/cyclon/security/cyclon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyclon-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://cyclon.ai/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://cyclon.ai/get-yours
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cyclon.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cyclon.ai/privacy
created: '2026-12-15'
description: 'Cyclon is a Y Combinator-backed startup building an AI phone whose operating system, Cyclon OS, lets users ask the phone to get things done across the apps they already use, with their own accounts and rules: sending messages, ordering errands, answering calls, building personal apps and connecting outside services. Founded by Adam Zinebi and Thomas Kiefer, it sells Cyclon OS preinstalled on Google Pixel phones and takes refundable deposits for its own hardware, expected in 2027. Cyclon publishes no public developer API or developer documentation on its site.'
image: https://cyclon.ai/brand/cyclon-social-v2.png
layout: provider
modified: '2026-12-15'
name: Cyclon
nav: Providers
network: true
overview: 'Cyclon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Smartphones, and Mobile Operating Systems.


  Cyclon''s developer surface includes support, pricing, and 7 more developer resources.'
plans:
- name: Cyclon Plans Pricing
  plan_count: 3
  slug: cyclon-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Cyclon Rate Limits
  slug: cyclon-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cyclon Domain Security
  slug: cyclon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cyclon
tags:
- Company
- Artificial Intelligence
- AI Agents
- Smartphones
- Mobile Operating Systems
- Consumer Hardware
- Y Combinator
website: https://cyclon.ai/
---

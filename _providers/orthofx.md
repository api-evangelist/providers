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
- group: agent
  href: https://artifacts.apis.io/orthofx/llms/orthofx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orthofx-llms.txt
- group: other
  href: https://artifacts.apis.io/orthofx/hosts/orthofx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orthofx-hosts.yml
- group: other
  href: https://artifacts.apis.io/orthofx/vendors/orthofx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orthofx-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orthofx.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orthofx.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.orthofx.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.orthofx.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orthofx
- group: auth
  href: https://artifacts.apis.io/orthofx/security/orthofx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orthofx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.orthofx.com
coverage:
  checked: '2026-12-18'
  detail: No machine‑readable API specification was found on the provider's website or discovered hosts.
  evidence:
  - status: 200
    url: https://www.orthofx.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: OrthoFX® Clear Aligners are FDA‑cleared for as little as 12 hours of daily wear. Trusted by orthodontists nationwide, the company offers custom‑made, comfortable aligners that patients can wear for just 12‑hour daily periods. The platform provides a digital 3‑D scan consultation, personalized treatment plans, and a seamless at‑home aligner delivery, aiming to make orthodontic care more accessible and convenient.
image: https://www.datocms-assets.com/146627/1781299032-airflex-aligners-smile-with-apple.jpeg?auto=format&fit=max&w=1200
layout: provider
modified: '2026-12-18'
name: OrthoFX
nav: Providers
network: true
overview: 'OrthoFX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clear Aligners, Remote Monitoring, and Financing.


  OrthoFX''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.48
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OrthoFX Domain Security
  slug: orthofx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: orthofx
tags:
- Clear Aligners
- Remote Monitoring
- Financing
website: https://www.orthofx.com
---

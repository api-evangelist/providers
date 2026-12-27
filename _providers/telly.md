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
- group: agent
  href: https://artifacts.apis.io/telly/llms/telly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telly-llms.txt
- group: other
  href: https://artifacts.apis.io/telly/hosts/telly-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/telly-hosts.yml
- group: other
  href: https://artifacts.apis.io/telly/vendors/telly-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/telly-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zendesk.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/telly
- group: auth
  href: https://artifacts.apis.io/telly/security/telly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.telly.com/
- group: company
  title: ''
  type: About
  url: https://www.telly.com/about
- group: start
  title: ''
  type: GettingStarted
  url: https://www.telly.com/getstarted
- group: operate
  title: ''
  type: Support
  url: https://telly.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.telly.com/press
- group: other
  title: ''
  type: Advertising
  url: https://www.telly.com/advertise
- group: company
  title: ''
  type: Careers
  url: https://telly.rippling-ats.com/jobs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.telly.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.telly.com/wpp
- group: other
  title: ''
  type: X
  url: https://x.com/itsfreetelly
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/tellytv/
created: '2026-12-23'
description: 'Telly, Inc. builds a free, ad-supported smart TV with a first-of-its-kind dual-screen design: a main screen for streaming plus a second ''Smart Screen'' that shows news, sports scores, weather, stocks, music and advertising, with a built-in soundbar, video calling, voice assistant, games and interactive fitness. Co-founded by Ilya Pozin (CEO) and Shervin Pishevar, the company offers the TV free to consumers because brands pay for non-intrusive ads on the second screen.'
image: https://cdn.prod.website-files.com/64590480193ff815a2915c19/66a76f62b2afe44bf96e96db_Telly%20OpenGraph.jpg
layout: provider
modified: '2026-12-24'
name: Telly
nav: Providers
network: true
overview: 'Telly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smart TV, Consumer Electronics, Advertising, and Streaming.


  Telly''s developer surface includes documentation, getting-started guide, support, and 14 more developer resources.'
plans:
- name: Telly Plans Pricing
  plan_count: 0
  slug: telly-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Telly Rate Limits
  slug: telly-rate-limits
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.03
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Telly Domain Security
  slug: telly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: telly
tags:
- Company
- Smart TV
- Consumer Electronics
- Advertising
- Streaming
- Connected TV
- Media
website: https://www.telly.com/
---

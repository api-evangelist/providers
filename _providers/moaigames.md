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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/moaigames/llms/moaigames-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moaigames-llms.txt
- group: agent
  href: https://artifacts.apis.io/moaigames/well-known/moaigames-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moaigames-well-known.yml
- group: other
  href: https://artifacts.apis.io/moaigames/hosts/moaigames-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moaigames-hosts.yml
- group: other
  href: https://artifacts.apis.io/moaigames/vendors/moaigames-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moaigames-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moaigames.io/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.moaigames.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moaigames.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/moaigames/security/moaigames-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moaigames-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.moaigames.io
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.moaigames.io/mcp
  - status: 200
    url: https://www.moaigames.io
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Moai Games operates an official website and mobile gaming platform, providing user terms, privacy practices, and contact information. The site collects identifiers, gameplay, technical, and communication data, primarily in a guest mode where progress is tied to device identifiers. It outlines service eligibility, virtual items, intellectual property, dispute resolution, and user rights, emphasizing agreement to terms and offering avenues for inquiries and rights exercise.
layout: provider
modified: '2026-12-16'
name: Moaigames
nav: Providers
network: true
overview: 'Moaigames is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Mobile, Platform, Entertainment, and Company.


  Moaigames'' developer surface includes support and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 10.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.89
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
    developer_ergonomics: 4.7
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moaigames Domain Security
  slug: moaigames-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moaigames
tags:
- Gaming
- Mobile
- Platform
- Entertainment
- Company
website: https://www.moaigames.io
---

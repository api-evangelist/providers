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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/uptrusting-com/llms/uptrusting-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uptrusting-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/uptrusting-com/well-known/uptrusting-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uptrusting-com-security.txt
- group: agent
  href: https://artifacts.apis.io/uptrusting-com/well-known/uptrusting-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uptrusting-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/uptrusting-com/hosts/uptrusting-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uptrusting-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/uptrusting-com/vendors/uptrusting-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uptrusting-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://uptrusting.com/tag/trust
- group: operate
  title: ''
  type: Support
  url: https://uptrusting.com/post/LN0Z6Q/help
- group: auth
  title: ''
  type: Security
  url: https://uptrusting.com/tag/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uptrusting.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://uptrusting.com/tag/news
- group: start
  title: ''
  type: Login
  url: https://uptrusting.com/login
- group: other
  title: ''
  type: Leadership
  url: https://uptrusting.com/tag/leadership
- group: auth
  href: https://artifacts.apis.io/uptrusting-com/security/uptrusting-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uptrusting-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uptrusting-com/security/uptrusting-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uptrusting-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uptrusting.com/
coverage:
  checked: '2026-11-27'
  detail: OpenAPI endpoint https://api.uptrusting.com/openapi.json returns 401 Unauthorized, indicating the API is behind authentication.
  evidence:
  - status: 401
    url: https://api.uptrusting.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-27'
description: UpTrust is a social networking platform that builds connections based on trust. Users create feeds that reflect the trust relationships between people, and the network rewards those who bridge disagreements. The service supports groups, real conversations, and a question-and-answer format that connects users with those who can provide answers. It aims to foster meaningful interactions and community building through a trust-centric approach.
image: https://uptrusting.com/og-default.png
layout: provider
modified: '2026-11-27'
name: UpTrust
nav: Providers
network: true
overview: 'UpTrust is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Social, Networking, Trust, Community, and Platform.


  UpTrust''s developer surface includes support and 14 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    base: 14.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UpTrust Domain Security
  slug: uptrusting-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UpTrust Vulnerability Disclosure
  slug: uptrusting-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: uptrusting-com
tags:
- Social
- Networking
- Trust
- Community
- Platform
website: https://uptrusting.com/
---

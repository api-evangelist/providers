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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/piano/llms/piano-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/piano-llms.txt
- group: agent
  href: https://artifacts.apis.io/piano/well-known/piano-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/piano-well-known.yml
- group: other
  href: https://artifacts.apis.io/piano/hosts/piano-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/piano-hosts.yml
- group: other
  href: https://artifacts.apis.io/piano/vendors/piano-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/piano-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.piano.io/legal/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.piano.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dev.piano.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.piano.io/company/news
- group: start
  title: ''
  type: Login
  url: https://www.piano.io/login
- group: other
  title: ''
  type: Leadership
  url: https://www.piano.io/company/leadership
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.piano.io/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.piano.io/
- group: auth
  href: https://artifacts.apis.io/piano/security/piano-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/piano-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.piano.io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.piano.io
coverage:
  checked: '2026-12-19'
  detail: API documentation is publicly reachable but no OpenAPI/AsyncAPI/GraphQL spec was found at known locations
  evidence:
  - status: 200
    url: https://api-docs.piano.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Piano Software Inc. provides data‑driven customer engagement solutions, enabling brands to monetize content, personalize experiences, and manage subscriptions across digital platforms. Their platform combines analytics, audience segmentation, and revenue optimization tools to help publishers and enterprises drive growth while respecting user privacy.
image: https://framerusercontent.com/images/tdBvBW17errNqUJvhN3sPPLxg.png
layout: provider
modified: '2026-12-18'
name: Piano Software Inc.
nav: Providers
network: true
overview: 'Piano Software Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Engagement, Subscription, and Analytics.


  Piano Software Inc.''s developer surface includes support, documentation, and 13 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.07
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 14.8
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Piano Software Inc. Domain Security
  slug: piano-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: piano
tags:
- Company
- Customer Engagement
- Subscription
- Analytics
website: https://www.piano.io
---

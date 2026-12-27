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
  href: https://artifacts.apis.io/outside/hosts/outside-hosts.yml
  title: ''
  type: Hosts
  url: hosts/outside-hosts.yml
- group: other
  href: https://artifacts.apis.io/outside/vendors/outside-vendors.yml
  title: ''
  type: Vendors
  url: vendors/outside-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.outsideinc.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.outsideinc.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.outsideinc.com/news/
- group: auth
  href: https://artifacts.apis.io/outside/security/outside-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outside-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.outsideinc.com
coverage:
  checked: '2026-12-18'
  detail: All OpenAPI discovery URLs on api.outsideinc.com and www.outsideinc.com returned 404 or no response
  evidence:
  - status: '000'
    url: https://api.outsideinc.com/openapi.json
  - status: '404'
    url: https://www.outsideinc.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Outside Interactive, Inc. is a media and subscription company that inspires and powers people to spend more time outdoors. It operates a network of brands, magazines, and digital platforms offering adventure content, gear reviews, and outdoor experiences. The company provides a subscription service, Outside+, that bundles access to its publications, streaming video, and navigation apps, serving a community of outdoor enthusiasts worldwide.
image: https://www.outsideinc.com/wp-content/uploads/2021/07/GettyImages-1200880026.jpg
layout: provider
modified: '2026-12-18'
name: Outside Interactive, Inc.
nav: Providers
network: true
overview: Outside Interactive, Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Outdoor, Subscription, and Publishing.
random_paper: 5
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.74
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.7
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
security:
- kind: domain-security
  name: Outside Interactive, Inc. Domain Security
  slug: outside-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: outside
tags:
- Company
- Media
- Outdoor
- Subscription
- Publishing
website: https://www.outsideinc.com
---

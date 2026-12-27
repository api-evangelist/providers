---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/naytev/plans/naytev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/naytev-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/naytev/hosts/naytev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/naytev-hosts.yml
- group: other
  href: https://artifacts.apis.io/naytev/vendors/naytev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/naytev-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.naytev.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/naytev
- group: auth
  href: https://artifacts.apis.io/naytev/security/naytev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naytev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.naytev.com
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host or documentation pages.
  evidence:
  - status: 0
    url: https://api.naytev.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Naytev provides a social media management and automation platform that helps content teams schedule, publish, and analyze paid and organic social media campaigns across multiple networks. The platform offers features such as unified social analytics, workflow automation, A/B testing, creative testing, and detailed performance reporting, enabling teams to optimize ROI and streamline their social content workflows.
layout: provider
modified: '2026-12-16'
name: Naytev
nav: Providers
network: true
overview: 'Naytev is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Marketing, Automation, and Analytics.


  Naytev''s developer surface includes pricing and 6 more developer resources.'
plans:
- name: Naytev Plans Pricing
  plan_count: 2
  slug: naytev-plans-pricing
random_paper: 23
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.13
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Naytev Domain Security
  slug: naytev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: naytev
tags:
- Company
- Social Media
- Marketing
- Automation
- Analytics
website: https://www.naytev.com
---

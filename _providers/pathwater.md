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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/pathwater/llms/pathwater-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pathwater-llms.txt
- group: agent
  href: https://artifacts.apis.io/pathwater/well-known/pathwater-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pathwater-well-known.yml
- group: other
  href: https://artifacts.apis.io/pathwater/hosts/pathwater-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pathwater-hosts.yml
- group: other
  href: https://artifacts.apis.io/pathwater/vendors/pathwater-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pathwater-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drinkpathwater.com/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drinkpathwater.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://drinkpathwater.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/pathwater/security/pathwater-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pathwater-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drinkpathwater.com
coverage:
  checked: '2026-12-23'
  detail: No machine-readable API contract found; GraphQL endpoint returned errors on GET.
  evidence:
  - status: 200
    url: https://drinkpathwater.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Pathwater provides a platform for monitoring and improving drinking water quality. The service offers real‑time sensor data, analytics dashboards, and API endpoints that let developers integrate water‑quality metrics into applications, IoT devices, and reporting tools. By aggregating data from municipal sources and private sensors, Pathwater helps municipalities, businesses, and consumers ensure safe water consumption and meet regulatory standards.
image: http://drinkpathwater.com/cdn/shop/files/social-link_copy_6af18ed2-d21d-4e7d-a100-b0cedfb041f8.jpg?v=1706312590
layout: provider
modified: '2026-12-18'
name: Pathwater
nav: Providers
network: true
overview: Pathwater is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Water, IoT, Analytics, and Environmental.
random_paper: 16
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pathwater Domain Security
  slug: pathwater-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pathwater
tags:
- Company
- Water
- IoT
- Analytics
- Environmental
website: https://drinkpathwater.com
---

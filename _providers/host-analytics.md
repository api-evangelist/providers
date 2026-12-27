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
- group: operate
  href: https://artifacts.apis.io/host-analytics/changelog/host-analytics-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/host-analytics-changelog.yml
- group: agent
  href: https://artifacts.apis.io/host-analytics/llms/host-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/host-analytics-llms.txt
- group: other
  href: https://artifacts.apis.io/host-analytics/hosts/host-analytics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/host-analytics-hosts.yml
- group: other
  href: https://artifacts.apis.io/host-analytics/vendors/host-analytics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/host-analytics-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.planful.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://planful.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://help.planful.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://planful.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://planful.com/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://planful.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.planful.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/host-analytics/security/host-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/host-analytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://planful.com/
coverage:
  checked: '2026-12-04'
  detail: No API contract or documentation found for Host Analytics; discovered GraphQL endpoint belongs to Planful, a different company.
  evidence:
  - status: 200
    url: https://planfulprod.planful.com/graphql
  reason: not-a-software-company
  state: none
created: '2026-12-03'
description: 'Host Analytics is a company surfaced via the API Evangelist harvest backlog (source: secondary-market) and added to the network as a stub for full-pipeline profiling.'
image: https://planfulprod.planful.com/wp-content/uploads/2026/07/og-home-1.png
layout: provider
modified: '2026-12-03'
name: Host Analytics
nav: Providers
network: true
overview: 'Host Analytics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Host Analytics'' developer surface includes changelog, support, engineering blog, documentation, and 10 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 13.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.28
  coverage:
    artifact_dirs: 11
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 39.3
    operational_transparency: 19.0
  previous_composite: 13.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/host-analytics/host-analytics-2026-12-08T215056.png
security:
- kind: domain-security
  name: Host Analytics Domain Security
  slug: host-analytics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: host-analytics
tags:
- Company
website: https://planful.com/
---

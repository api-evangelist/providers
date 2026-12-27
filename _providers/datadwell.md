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
  href: https://artifacts.apis.io/datadwell/plans/datadwell-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datadwell-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/datadwell/llms/datadwell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datadwell-llms.txt
- group: other
  href: https://artifacts.apis.io/datadwell/hosts/datadwell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datadwell-hosts.yml
- group: other
  href: https://artifacts.apis.io/datadwell/vendors/datadwell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datadwell-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.datadwell.com/
- group: start
  title: ''
  type: SignUp
  url: https://login.datadwell.com/register
- group: start
  title: ''
  type: GettingStarted
  url: https://www.datadwell.com/support/app-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DataDwell
- group: auth
  href: https://artifacts.apis.io/datadwell/security/datadwell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datadwell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.datadwell.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.datadwell.com/features/mcp-server
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datadwell.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.datadwell.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.datadwell.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datadwell.com/policies/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datadwell.com/policies/privacy_policy
coverage:
  checked: '2026-11-25'
  detail: The provider's documentation pages are HTML without any published OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.datadwell.com/features/mcp-server
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Data Dwell provides cloud‑based digital asset management (DAM) software that lets teams store, organize, search, and share brand and product files. Users can start for free, set up in minutes, and access features like AI‑powered search, branded portals, asset lifecycle rules, and role‑based permissions. The platform serves multiple industries and integrates with workflows without requiring consultants or complex setup.
image: https://www.datadwell.com/res/f5d0a80/images/social/default.jpg
layout: provider
modified: '2026-11-25'
name: Data Dwell
nav: Providers
network: true
overview: 'Data Dwell is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Digital Asset Management, Cloud, AI Search, Branded Portals, and Asset Lifecycle.


  Data Dwell''s developer surface includes signup flow, getting-started guide, documentation, pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: Data Dwell Plans Pricing
  plan_count: 4
  slug: datadwell-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 25.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    mcp: unknown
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
  name: Data Dwell Domain Security
  slug: datadwell-domain-security
  summary_line: TLSv1.3 · DMARC
slug: datadwell
tags:
- Digital Asset Management
- Cloud
- AI Search
- Branded Portals
- Asset Lifecycle
website: https://www.datadwell.com
---

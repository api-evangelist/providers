---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Idea Launch's MCP server, documented at the MCP guide.
  name: Idea Launch MCP API
  slug: idea-launch-mcp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/idea-launch-io/plans/idea-launch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/idea-launch-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/idea-launch-io/llms/idea-launch-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/idea-launch-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/idea-launch-io/well-known/idea-launch-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/idea-launch-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/idea-launch-io/hosts/idea-launch-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/idea-launch-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/idea-launch-io/vendors/idea-launch-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/idea-launch-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.idea-launch.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.idea-launch.io/privacy-policy
- group: auth
  href: https://artifacts.apis.io/idea-launch-io/security/idea-launch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idea-launch-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://idea-launch.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.idea-launch.io/mcp
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.idea-launch.io/mcp
coverage:
  checked: '2026-11-12'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec is available.
  evidence:
  - status: 200
    url: https://www.idea-launch.io/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: Idea Launch provides a platform to test demand for SaaS or app ideas by running small ad campaigns. Users can launch a landing page, run ads, and see who clicks and signs up without needing their own ad account. The service includes ad costs and offers insights on market interest, helping entrepreneurs validate concepts before building.
image: https://www.idea-launch.io/images/idea-launch-og-x-20260602.png
layout: provider
modified: '2026-11-12'
name: Idea Launch
nav: Providers
network: true
overview: 'Idea Launch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Marketing, Validation, Startups, and Advertising.


  Idea Launch''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: Idea Launch Plans Pricing
  plan_count: 1
  slug: idea-launch-io-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 16.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.97
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/idea-launch-io/idea-launch-io-2026-12-08T215828.png
security:
- kind: domain-security
  name: Idea Launch Domain Security
  slug: idea-launch-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: idea-launch-io
tags:
- Software-as-a-Service
- Marketing
- Validation
- Startups
- Advertising
website: https://idea-launch.io/
---

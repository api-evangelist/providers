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
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation referenced from the developer portal.
  name: Onevest API
  slug: onevest-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/onevest/llms/onevest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onevest-llms.txt
- group: agent
  href: https://artifacts.apis.io/onevest/well-known/onevest-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onevest-well-known.yml
- group: other
  href: https://artifacts.apis.io/onevest/hosts/onevest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onevest-hosts.yml
- group: other
  href: https://artifacts.apis.io/onevest/vendors/onevest-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onevest-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.onevest.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onevest.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onevest.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.onevest.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://www.onevest.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onevest
- group: auth
  href: https://artifacts.apis.io/onevest/security/onevest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onevest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onevest.com
created: '2026-12-17'
description: OneVest is an AI‑native wealth management platform that provides a unified workspace for financial advisors and wealth firms. It connects CRM, custodians, portfolio management, and client portals into a single system, offering tools for financial planning, client engagement, and operational workflows. The platform includes AI‑driven insights, customizable packages, and integrates with third‑party services to streamline onboarding, money movement, and reporting for North American wealth management firms.
image: https://images.ctfassets.net/ypelsemxr111/4TglJj81gGKvNoOFhVq5fN/ca13b445b7014cafad4a1e7542a63886/OV-thumbnail-light.jpg
layout: provider
modified: '2026-12-17'
name: Onevest
nav: Providers
network: true
overview: 'Onevest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wealth Management, Fintech, Artificial Intelligence, Platform, and Advisory.


  Onevest''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 15.1
      score: 21.6
      weight: 0.15
    base: 12.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Onevest Domain Security
  slug: onevest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: onevest
tags:
- Wealth Management
- Fintech
- Artificial Intelligence
- Platform
- Advisory
website: https://www.onevest.com
---

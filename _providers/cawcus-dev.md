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
  href: https://artifacts.apis.io/cawcus-dev/hosts/cawcus-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cawcus-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/cawcus-dev/vendors/cawcus-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cawcus-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cawcus.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cawcus.dev/privacy
- group: start
  title: ''
  type: Login
  url: https://cawcus.dev/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cawcus
- group: auth
  href: https://artifacts.apis.io/cawcus-dev/security/cawcus-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cawcus-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cawcus.dev/
- group: commercial
  href: https://artifacts.apis.io/cawcus-dev/terms/cawcus-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cawcus-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cawcus-dev/privacy/cawcus-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cawcus-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cawcus-dev/eligibility/cawcus-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cawcus-dev-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cawcus-dev/ai-preferences/cawcus-dev-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cawcus-dev-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cawcus-dev/data-license/cawcus-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cawcus-dev-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: MCP endpoint https://cawcus.dev/mcp returns 401 Unauthorized, blocking contract discovery.
  evidence:
  - status: 401
    url: https://cawcus.dev/mcp
  reason: auth-required
  state: gated
created: '2026-11-04'
description: Cawcus provides a hosted feedback board platform that captures ideas and bug reports from users via a widget or a hosted board. Votes rank the most important items, which are then handed off to AI coding agents over the MCP (Machine Coding Protocol) to automatically generate code for the next sprint. The service aims to streamline product management by turning user feedback directly into actionable development tasks, offering free starter boards and paid plans for teams. It emphasizes AI-driven automation, transparent voting, and seamless integration into existing workflows.
image: https://cawcus.dev/images/og-img.png
layout: provider
modified: '2026-11-04'
name: Cawcus
nav: Providers
network: true
overview: Cawcus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Feedback, Artificial Intelligence, Product Management, Software-as-a-Service, and Collaboration.
random_paper: 10
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 14.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.77
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cawcus Domain Security
  slug: cawcus-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cawcus-dev
tags:
- Feedback
- Artificial Intelligence
- Product Management
- Software-as-a-Service
- Collaboration
website: https://cawcus.dev/
---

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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for meeting coordination platform as described in developer documentation.
  name: Ask My Envoy API
  slug: ask-my-envoy-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/askmyenvoy-com/plans/askmyenvoy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askmyenvoy-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/askmyenvoy-com/hosts/askmyenvoy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askmyenvoy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/askmyenvoy-com/vendors/askmyenvoy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/askmyenvoy-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askmyenvoy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askmyenvoy.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://askmyenvoy.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/askmyenvoy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://askmyenvoy.com/developer
- group: start
  title: ''
  type: GettingStarted
  url: https://askmyenvoy.com/getting-started
- group: auth
  href: https://artifacts.apis.io/askmyenvoy-com/security/askmyenvoy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askmyenvoy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askmyenvoy.com/
- group: commercial
  href: https://artifacts.apis.io/askmyenvoy-com/terms/askmyenvoy-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/askmyenvoy-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/askmyenvoy-com/privacy/askmyenvoy-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askmyenvoy-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/askmyenvoy-com/eligibility/askmyenvoy-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/askmyenvoy-com-eligibility.yml
coverage:
  checked: '2026-11-01'
  detail: Developer documentation provides HTML pages but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or other contract.
  evidence:
  - status: 200
    url: https://askmyenvoy.com/developer
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Ask My Envoy provides AI‑driven meeting coordination software that automates scheduling across calendars, handling complex constraints and multi‑company meetings. The platform offers booking links, integrates with Google Calendar and Microsoft Outlook, and includes trust, control, and pricing tiers. It aims to replace paper planners with intelligent agents that manage availability, routing rules, and meeting logistics.
image: https://askmyenvoy.com/og-card.png
layout: provider
modified: '2026-11-01'
name: Ask My Envoy
nav: Providers
network: true
overview: 'Ask My Envoy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Meeting Coordination, Scheduling, Calendar Integration, and Automation.


  Ask My Envoy''s developer surface includes pricing, getting-started guide, and 12 more developer resources.'
plans:
- name: Ask My Envoy Plans Pricing
  plan_count: 2
  slug: askmyenvoy-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 21.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.39
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/askmyenvoy-com/askmyenvoy-com-2026-12-08T193002.png
security:
- kind: domain-security
  name: Ask My Envoy Domain Security
  slug: askmyenvoy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: askmyenvoy-com
tags:
- Artificial Intelligence
- Meeting Coordination
- Scheduling
- Calendar Integration
- Automation
website: https://askmyenvoy.com/
---

---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.jiminny.com/
- group: auth
  href: https://artifacts.apis.io/jiminny/authentication/jiminny-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jiminny-authentication.yml
- group: design
  href: https://artifacts.apis.io/jiminny/conformance/jiminny-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jiminny-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jiminny/llms/jiminny-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jiminny-llms.txt
- group: auth
  href: https://artifacts.apis.io/jiminny/well-known/jiminny-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jiminny-help-security.txt
- group: auth
  href: https://artifacts.apis.io/jiminny/well-known/jiminny-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jiminny-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/jiminny/well-known/jiminny-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jiminny-well-known.yml
- group: other
  href: https://artifacts.apis.io/jiminny/hosts/jiminny-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jiminny-hosts.yml
- group: other
  href: https://artifacts.apis.io/jiminny/vendors/jiminny-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jiminny-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jiminny.com/
- group: other
  title: ''
  type: Leadership
  url: https://jiminny.com/team/reps
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jiminny
- group: auth
  href: https://artifacts.apis.io/jiminny/security/jiminny-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jiminny-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jiminny/security/jiminny-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jiminny-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jiminny.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.jiminny.com/en
- group: docs
  title: ''
  type: APIReference
  url: https://jiminny.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://jiminny.com/book-a-demo-jiminny
- group: operate
  title: ''
  type: Support
  url: https://help.jiminny.com/en
- group: company
  title: ''
  type: Blog
  url: https://jiminny.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://jiminny.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jiminny.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jiminny.com/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/jiminny/workspace
coverage:
  checked: '2026-11-16'
  detail: The MCP page loads HTML without any machine‑readable API specification.
  evidence:
  - status: 200
    url: https://jiminny.com/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Jiminny provides powerful revenue and sales intelligence platform that captures, transcribes, and analyzes sales calls. It offers AI‑driven note‑taking, conversation intelligence, and revenue intelligence tools to help sales, marketing, and finance teams improve performance, reduce churn, and accelerate growth. The platform integrates with major CRMs, provides real‑time coaching, and delivers actionable insights through dashboards and reports.
image: https://cdn.prod.website-files.com/68c8ef0efabcba7ebad59e0f/68c8f5e54ac3836441e47360_hero-mockup.webp
layout: provider
modified: '2026-11-15'
name: Jiminny
nav: Providers
network: true
overview: 'Jiminny is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sales Intelligence, Artificial Intelligence, Revenue, CRM Integration, and Analytics.


  Jiminny''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Jiminny Plans Pricing
  plan_count: 0
  slug: jiminny-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 28.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.11
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 67.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jiminny/jiminny-2026-12-08T221811.png
security:
- kind: authentication
  name: Jiminny Authentication
  slug: jiminny-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Jiminny Domain Security
  slug: jiminny-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Jiminny Trust Center
  slug: jiminny-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: jiminny
tags:
- Sales Intelligence
- Artificial Intelligence
- Revenue
- CRM Integration
- Analytics
website: https://jiminny.com/
---

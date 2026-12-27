---
access_model:
  confidence: low
  label: Enterprise (free trial)
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for TheyDo platform
  name: TheyDo API
  slug: theydo-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/theydo/plans/theydo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theydo-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/theydo/security/theydo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/theydo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/theydo/well-known/theydo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theydo-security.txt
- group: auth
  href: https://artifacts.apis.io/theydo/well-known/theydo-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theydo-app-security.txt
- group: auth
  href: https://artifacts.apis.io/theydo/well-known/theydo-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theydo-api-security.txt
- group: agent
  href: https://artifacts.apis.io/theydo/well-known/theydo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theydo-well-known.yml
- group: other
  href: https://artifacts.apis.io/theydo/hosts/theydo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/theydo-hosts.yml
- group: other
  href: https://artifacts.apis.io/theydo/vendors/theydo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/theydo-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.theydo.com/
- group: operate
  title: ''
  type: Support
  url: https://www.theydo.com/help-center
- group: operate
  title: ''
  type: StatusPage
  url: https://status.theydo.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theydo.com/legal/privacy-statement-users
- group: commercial
  title: ''
  type: Pricing
  url: https://www.theydo.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.theydo.com/help-center/presenting-sharing/docs/what-are-docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.theydo.com/resources/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.theydo.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.theydo.com/help-center/get-started/getting-started/build-your-first-journey
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/theydo
- group: auth
  href: https://artifacts.apis.io/theydo/security/theydo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/theydo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/theydo/security/theydo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theydo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.theydo.com
coverage:
  checked: '2026-12-23'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.theydo.com/help-center/get-started/intro-to-theydo/key-concepts
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: TheyDo provides a journey management platform that helps enterprises align customer experience initiatives with business outcomes. Their solution enables teams to map, track, and optimize customer journeys, delivering measurable impact on key performance indicators. The platform offers tools for journey mapping, experience context, analytics, and integration with existing systems, targeting CX leaders seeking to improve productivity and strategic decision‑making.
image: https://www.theydo.com/api/og
layout: provider
modified: '2026-12-23'
name: TheyDo
nav: Providers
network: true
overview: 'TheyDo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Journey Management, Customer Experience, Platform, Software-as-a-Service, and Enterprise.


  TheyDo''s developer surface includes support, pricing, documentation, changelog, engineering blog, getting-started guide, and 15 more developer resources.'
plans:
- name: TheyDo Plans Pricing
  plan_count: 2
  slug: theydo-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    base: 26.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.35
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TheyDo Domain Security
  slug: theydo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TheyDo Vulnerability Disclosure
  slug: theydo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: theydo
tags:
- Journey Management
- Customer Experience
- Platform
- Software-as-a-Service
- Enterprise
website: https://www.theydo.com
---

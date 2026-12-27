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
- description: NetworkOS provides an API for managing contacts, emails, calendars, and introductions for advisors and investors.
  name: NetworkOS API
  slug: networkos-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/thenetworkos-com/plans/thenetworkos-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thenetworkos-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.thenetworkos.com/security
- group: design
  href: https://artifacts.apis.io/thenetworkos-com/conformance/thenetworkos-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thenetworkos-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thenetworkos-com/llms/thenetworkos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thenetworkos-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/thenetworkos-com/well-known/thenetworkos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thenetworkos-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/thenetworkos-com/hosts/thenetworkos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thenetworkos-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thenetworkos-com/vendors/thenetworkos-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thenetworkos-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.thenetworkos.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.thenetworkos.com/changelog
- group: auth
  href: https://artifacts.apis.io/thenetworkos-com/security/thenetworkos-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/thenetworkos-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/thenetworkos-com/security/thenetworkos-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thenetworkos-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thenetworkos-com/security/thenetworkos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thenetworkos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thenetworkos.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.thenetworkos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.thenetworkos.com/help
- group: start
  title: ''
  type: GettingStarted
  url: https://www.thenetworkos.com/signup
- group: operate
  title: ''
  type: Support
  url: https://www.thenetworkos.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.thenetworkos.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thenetworkos.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thenetworkos.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thenetworkos.com/privacy
coverage:
  checked: '2026-11-26'
  detail: The provider's documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is published.
  evidence:
  - status: 200
    url: https://www.thenetworkos.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: NetworkOS is an operating system for busy advisors, founders, and investors that centralizes contacts, emails, calendars, and LinkedIn connections into a unified network. It enables warm introductions, automated follow‑ups, and integrates with AI assistants like Claude and ChatGPT. Users can manage relationships, track interactions, and leverage AI‑driven suggestions to facilitate business connections across leadership groups such as YPO, Vistage, and Tiger 21.
image: https://www.thenetworkos.com/opengraph-image?b897cff893c36055
layout: provider
modified: '2026-11-26'
name: NetworkOS
nav: Providers
network: true
overview: 'NetworkOS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include NetworkOS, Advisor, Startups, Investor, and Artificial Intelligence.


  NetworkOS''s developer surface includes changelog, documentation, getting-started guide, support, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: NetworkOS Plans Pricing
  plan_count: 2
  slug: thenetworkos-com-plans-pricing
random_paper: 9
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 30.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.91
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.9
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
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NetworkOS Domain Security
  slug: thenetworkos-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: NetworkOS Vulnerability Disclosure
  slug: thenetworkos-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: NetworkOS Trust Center
  slug: thenetworkos-com-trust-center
  summary_line: SOC 2, GDPR
slug: thenetworkos-com
tags:
- NetworkOS
- Advisor
- Startups
- Investor
- Artificial Intelligence
- Integration
website: https://thenetworkos.com/
---

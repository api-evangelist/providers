---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/avent/lifecycle/avent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/avent-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/avent/conformance/avent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avent-conformance.yml
- group: agent
  href: https://artifacts.apis.io/avent/well-known/avent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/avent-well-known.yml
- group: other
  href: https://artifacts.apis.io/avent/hosts/avent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/avent-hosts.yml
- group: build
  href: https://artifacts.apis.io/avent/integrations/avent-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/avent-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/avent/vendors/avent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/avent-vendors.yml
- group: auth
  href: https://artifacts.apis.io/avent/security/avent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aventindustrial.com
- group: company
  title: ''
  type: Blog
  url: https://www.aventindustrial.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.aventindustrial.com/support
- group: start
  title: ''
  type: Login
  url: https://app.aventindustrial.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aventindustrial.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aventindustrial.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aventindustrial.com/privacy-policy
created: '2026-12-09'
description: Avent (Avent Industrial Inc., aventindustrial.com) builds an AI workforce for industrial distributors, automating quote-to-cash work such as quoting, order entry, inbox management, purchasing, invoicing, a knowledge base and voice. It brings customers, products, transactions and rules into one platform with editable workflows that connect to existing systems such as ERPs, keeping the distributor's team in control. Backed by Y Combinator.
image: https://aventindustrial.com/logo.png
layout: provider
modified: '2026-12-09'
name: Avent
nav: Providers
network: true
overview: 'Avent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Distribution, Industrial, and Quote-to-Cash.


  Avent''s developer surface includes engineering blog, support, and 12 more developer resources.'
plans:
- name: Avent Plans Pricing
  plan_count: 0
  slug: avent-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Avent Rate Limits
  slug: avent-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 13.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Avent Domain Security
  slug: avent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: avent
tags:
- Company
- Artificial Intelligence
- Distribution
- Industrial
- Quote-to-Cash
- Order Entry
- Workflow Automation
website: https://www.aventindustrial.com
---

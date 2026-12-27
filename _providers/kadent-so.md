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
api_count: 1
apis:
- description: Kadent provides a Model Context Protocol (MCP) server for AI agents, with tools for audit, policy enforcement, and data handling.
  name: Kadent API
  slug: api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/kadent-so/plans/kadent-so-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kadent-so-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://kadent.so/privacy
- group: agent
  href: https://artifacts.apis.io/kadent-so/llms/kadent-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kadent-so-llms.txt
- group: auth
  href: https://artifacts.apis.io/kadent-so/well-known/kadent-so-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kadent-so-security.txt
- group: agent
  href: https://artifacts.apis.io/kadent-so/well-known/kadent-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kadent-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/kadent-so/hosts/kadent-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kadent-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/kadent-so/vendors/kadent-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kadent-so-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kadent-so/security/kadent-so-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kadent-so-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kadent-so/security/kadent-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kadent-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kadent.so/
- group: docs
  title: ''
  type: Documentation
  url: https://kadent.so/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://kadent.so/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kadent.so/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kadent.so/privacy
- group: operate
  title: ''
  type: Support
  url: https://app.kadent.so/sign-in
created: '2026-11-13'
description: Kadent provides a trust layer for AI agents, acting as a Model Context Protocol (MCP) server that records, audits, and controls tool calls made by AI agents. It captures call metadata, redacts sensitive data, and offers policy enforcement, runtime security, and evidence for compliance. Kadent aims to prevent data leakage, ensure runtime security, and give organizations visibility into AI tool usage across servers, databases, and chat platforms.
image: https://kadent.so/img/og-image.jpg
layout: provider
modified: '2026-11-13'
name: Kadent
nav: Providers
network: true
overview: 'Kadent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Security, Runtime Security, MCP Gateway, Policy Enforcement, and Audit Evidence.


  Kadent''s developer surface includes documentation, pricing, support, and 12 more developer resources.'
plans:
- name: Kadent Plans Pricing
  plan_count: 4
  slug: kadent-so-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 21.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kadent-so/kadent-so-2026-12-08T222308.png
security:
- kind: domain-security
  name: Kadent Domain Security
  slug: kadent-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kadent Vulnerability Disclosure
  slug: kadent-so-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: kadent-so
tags:
- AI Security
- Runtime Security
- MCP Gateway
- Policy Enforcement
- Audit Evidence
website: https://kadent.so/
---

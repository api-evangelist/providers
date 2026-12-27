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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Illustrated guides for connecting Casii remote MCP from various AI clients.
  name: Casii MCP API
  slug: casii-mcp-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/casii-io/plans/casii-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/casii-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/casii-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/casii-io/security/casii-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/casii-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/casii-io/well-known/casii-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/casii-io-security.txt
- group: agent
  href: https://artifacts.apis.io/casii-io/well-known/casii-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/casii-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/casii-io/hosts/casii-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/casii-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/casii-io/vendors/casii-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/casii-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://casii.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://casii.io/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://casii.io/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://casii.io/docs/mcp/
- group: auth
  href: https://artifacts.apis.io/casii-io/security/casii-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/casii-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/casii-io/security/casii-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/casii-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://casii.io/
- group: commercial
  href: https://artifacts.apis.io/casii-io/terms/casii-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/casii-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/casii-io/privacy/casii-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/casii-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/casii-io/eligibility/casii-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/casii-io-eligibility.yml
coverage:
  checked: '2026-11-04'
  detail: MCP documentation is rendered via JavaScript, no machine‑readable spec is available.
  evidence:
  - status: 200
    url: https://casii.io/docs/mcp/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-04'
description: Casii provides a sales‑enablement platform that helps teams find prospects, manage leads and run multilingual, multi‑account outreach from a single desktop workspace. It mines buyer data from Google Maps, automates WhatsApp outreach, translates messages and nurtures global customers, offering a comprehensive solution for worldwide sales prospecting and customer acquisition.
image: https://casii.io/og.png
layout: provider
modified: '2026-11-04'
name: Casii
nav: Providers
network: true
overview: 'Casii is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sales, Lead Management, Multilingual, Outreach, and Prospecting.


  Casii''s developer surface includes pricing, documentation, and 15 more developer resources.'
plans:
- name: Casii Plans Pricing
  plan_count: 3
  slug: casii-io-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 15.1
      score: 25.2
      weight: 0.15
    base: 24.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.7
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Casii Domain Security
  slug: casii-io-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Casii Vulnerability Disclosure
  slug: casii-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: casii-io
tags:
- Sales
- Lead Management
- Multilingual
- Outreach
- Prospecting
website: https://casii.io/
---

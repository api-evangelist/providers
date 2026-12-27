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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.didero.ai/security
- group: design
  href: https://artifacts.apis.io/didero/conformance/didero-conformance.yml
  title: ''
  type: Conformance
  url: conformance/didero-conformance.yml
- group: other
  href: https://artifacts.apis.io/didero/hosts/didero-hosts.yml
  title: ''
  type: Hosts
  url: hosts/didero-hosts.yml
- group: other
  href: https://artifacts.apis.io/didero/vendors/didero-vendors.yml
  title: ''
  type: Vendors
  url: vendors/didero-vendors.yml
- group: auth
  href: https://artifacts.apis.io/didero/security/didero-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/didero-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/didero/security/didero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/didero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.didero.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.didero.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.didero.ai/auth/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.didero.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.didero.ai/terms-of-services
- group: auth
  title: ''
  type: Security
  url: https://www.didero.ai/security
- group: company
  title: ''
  type: Careers
  url: https://www.didero.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/didero-ai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@dideroai
created: '2026-12-15'
description: Didero (Didero Inc.) builds AI procurement agents for manufacturers and distributors. Its agentic system automates sourcing, purchase order management and accounts payable work, handling supplier communication and order follow-up inside a procurement team's existing workflow. The company is backed by First Round Capital; customers use the Didero web application at app.didero.ai, and its trust center is published at trust.didero.ai.
image: https://framerusercontent.com/images/ga3ddLXp4PIwY3DFiKg3GK1G8.png
layout: provider
modified: '2026-12-15'
name: Didero
nav: Providers
network: true
overview: 'Didero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Artificial Intelligence, AI Agents, and Purchase Orders.


  Didero''s developer surface includes engineering blog, YouTube channel, and 13 more developer resources.'
plans:
- name: Didero Plans Pricing
  plan_count: 0
  slug: didero-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Didero Rate Limits
  slug: didero-rate-limits
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.02
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.4
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Didero Domain Security
  slug: didero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Didero Trust Center
  slug: didero-trust-center
  summary_line: SOC 2, ISO 27001
slug: didero
tags:
- Company
- Procurement
- Artificial Intelligence
- AI Agents
- Purchase Orders
- Accounts Payable
- Supply Chain
- Manufacturing
website: https://www.didero.ai/
---

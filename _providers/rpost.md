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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/rpost/vendors/rpost-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rpost-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/rpost/plans/rpost-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rpost-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rpost/conformance/rpost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rpost-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rpost/llms/rpost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rpost-llms.txt
- group: agent
  href: https://artifacts.apis.io/rpost/well-known/rpost-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rpost-well-known.yml
- group: other
  href: https://artifacts.apis.io/rpost/hosts/rpost-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rpost-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.rpost.com/hc
- group: company
  title: ''
  type: Newsroom
  url: https://rpost.com/news
- group: start
  title: ''
  type: Login
  url: https://rpost.com/login
- group: auth
  href: https://artifacts.apis.io/rpost/security/rpost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rpost-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rpost.com/
- group: docs
  title: ''
  type: Documentation
  url: https://rpostdocs.io/
- group: docs
  title: ''
  type: APIReference
  url: https://rpost.com/api-as-a-product
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rpost.com/legal-notices/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rpost.com/legal-notices/privacy-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://shop.rpost.com/products
- group: company
  title: ''
  type: Blog
  url: https://rpost.com/blog
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://rpost.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: RPost is a global leader in premium electronic signature and cybersecurity services, offering cloud‑based platforms such as RMail, RSign, and RDocs. Since 2000, it provides email, document, and form security, compliance, and workflow acceleration for enterprises and small businesses worldwide.
image: https://rpost.com/images/logos/RPost_Logo.svg
layout: provider
modified: '2026-11-15'
name: RPost
nav: Providers
network: true
overview: 'RPost is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Email Security, E-Signature, Document Security, Compliance, and E Forms.


  RPost''s developer surface includes support, documentation, API reference, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: RPost Plans Pricing
  plan_count: 14
  slug: rpost-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 24.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 24.9
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RPost Domain Security
  slug: rpost-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rpost
tags:
- Email Security
- E-Signature
- Document Security
- Compliance
- E Forms
website: https://rpost.com/
---

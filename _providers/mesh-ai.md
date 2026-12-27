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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/mesh-ai/plans/mesh-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mesh-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.mesh.ai/
- group: agent
  href: https://artifacts.apis.io/mesh-ai/well-known/mesh-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mesh-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mesh-ai/hosts/mesh-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mesh-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mesh-ai/vendors/mesh-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mesh-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mesh.ai/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.mesh.ai/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mesh.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mesh.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mesh.ai/
- group: auth
  href: https://artifacts.apis.io/mesh-ai/security/mesh-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mesh-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mesh-ai/security/mesh-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mesh-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mesh.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://help.mesh.ai/mcp
  - status: 200
    url: https://mesh.ai/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Mesh AI provides a performance management platform for modern HR teams, helping increase high‑performer density through continuous feedback, habit formation, and manager effectiveness. The solution enables organizations to track employee development, set goals, and deliver real‑time insights, fostering a culture of growth and retention. Mesh AI’s tools integrate with existing HR systems, offering analytics, coaching resources, and automated workflows to streamline performance reviews and talent development across the enterprise.
image: https://cdn.prod.website-files.com/64786e19aeed3509f992bf51/64999cb198cd93faa9c81fbc_Open%20Graph%20Image.png
layout: provider
modified: '2026-12-21'
name: Mesh AI
nav: Providers
network: true
overview: 'Mesh AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Performance Management, Employee Engagement, and Software-as-a-Service.


  Mesh AI''s developer surface includes support, pricing, documentation, and 10 more developer resources.'
plans:
- name: Mesh AI Plans Pricing
  plan_count: 3
  slug: mesh-ai-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 18.8
      score: 19.8
      weight: 0.15
    base: 20.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mesh AI Domain Security
  slug: mesh-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Mesh AI Trust Center
  slug: mesh-ai-trust-center
  summary_line: SOC 2, ISO 27001
slug: mesh-ai
tags:
- Company
- Human Resources
- Performance Management
- Employee Engagement
- Software-as-a-Service
website: https://www.mesh.ai/
---

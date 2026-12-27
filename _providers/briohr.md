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
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://briohr.com/security/
- group: other
  href: https://artifacts.apis.io/briohr/hosts/briohr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/briohr-hosts.yml
- group: other
  href: https://artifacts.apis.io/briohr/vendors/briohr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/briohr-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://briohr.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://briohr.com/media/
- group: auth
  href: https://artifacts.apis.io/briohr/security/briohr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/briohr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/briohr/security/briohr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/briohr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://briohr.com/
- group: company
  title: ''
  type: Blog
  url: https://briohr.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://briohr.com/pricing-plans-world-wide/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.briohr.com/knowledge
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://briohr.com/privacy-policy/
coverage:
  checked: '2026-12-13'
  detail: The BrioHR website provides no machine‑readable API specification or developer documentation.
  evidence:
  - status: 200
    url: https://briohr.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: BrioHR provides an all‑in‑one HRMS and payroll platform designed to streamline human resources, talent management, and payroll processes for businesses of all sizes. Their cloud‑based solution offers employee onboarding, time‑off tracking, benefits administration, performance reviews, and robust reporting tools, enabling HR teams to focus on strategic initiatives rather than administrative tasks. BrioHR emphasizes scalability, user‑friendly interfaces, and integration capabilities with popular accounting and productivity suites, positioning itself as a comprehensive HR technology partner.
layout: provider
modified: '2026-12-13'
name: BrioHR
nav: Providers
network: true
overview: 'BrioHR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Human Resources, Payroll, HRMS, and Software-as-a-Service.


  BrioHR''s developer surface includes engineering blog, pricing, and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 18.8
      score: 18.1
      weight: 0.15
    base: 12.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 37.5
    operational_transparency: 9.5
  previous_composite: 12.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BrioHR Domain Security
  slug: briohr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BrioHR Trust Center
  slug: briohr-trust-center
  summary_line: ISO 27001, GDPR
slug: briohr
tags:
- Human Resources
- Payroll
- HRMS
- Software-as-a-Service
website: https://briohr.com/
---

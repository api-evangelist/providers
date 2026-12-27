---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/parabola2/plans/parabola2-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parabola2-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://prowork.ai/security
- group: design
  href: https://artifacts.apis.io/parabola2/conformance/parabola2-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parabola2-conformance.yml
- group: agent
  href: https://artifacts.apis.io/parabola2/llms/parabola2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parabola2-llms.txt
- group: other
  href: https://artifacts.apis.io/parabola2/hosts/parabola2-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parabola2-hosts.yml
- group: other
  href: https://artifacts.apis.io/parabola2/vendors/parabola2-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parabola2-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prowork.ai/legal/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.parabola.io/
- group: auth
  title: ''
  type: Security
  url: https://prowork.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prowork.ai/legal/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://prowork.ai/docs/product/overview/welcome-to-prowork
- group: company
  title: ''
  type: Blog
  url: https://prowork.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://parabola.io/app/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://prowork.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://prowork.ai/docs/product/overview/how-to-get-started
- group: auth
  href: https://artifacts.apis.io/parabola2/security/parabola2-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/parabola2-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/parabola2/security/parabola2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parabola2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prowork.ai
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI or other machine‑readable contract was found at the API hosts despite probing common spec URLs.
  evidence:
  - status: unreachable
    url: https://api.parabola.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Parabola2, now operating as Prowork, provides AI‑powered automation for finance and operations teams. It helps automate complex reconciliations, audits, and reporting, enabling organizations to streamline workflows, reduce manual effort, and improve accuracy. The platform offers a suite of tools for data integration, transformation, and validation, targeting finance, accounting, and operational processes across enterprises.
image: https://prowork.ai/images/og/prowork-default.jpg
layout: provider
modified: '2026-12-18'
name: Parabola2
nav: Providers
network: true
overview: 'Parabola2 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, and Automation.


  Parabola2''s developer surface includes documentation, engineering blog, signup flow, pricing, getting-started guide, and 13 more developer resources.'
plans:
- name: Parabola2 Plans Pricing
  plan_count: 1
  slug: parabola2-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 27.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.23
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 46.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parabola2 Domain Security
  slug: parabola2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Parabola2 Trust Center
  slug: parabola2-trust-center
  summary_line: SOC 2
slug: parabola2
tags:
- Company
- Artificial Intelligence
- Finance
- Automation
website: https://prowork.ai
---

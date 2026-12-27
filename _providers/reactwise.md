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
api_count: 1
apis:
- description: API for ReactWise optimization platform
  name: ReactWise API
  slug: reactwise-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/reactwise/conformance/reactwise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reactwise-conformance.yml
- group: agent
  href: https://artifacts.apis.io/reactwise/llms/reactwise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reactwise-llms.txt
- group: other
  href: https://artifacts.apis.io/reactwise/hosts/reactwise-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reactwise-hosts.yml
- group: other
  href: https://artifacts.apis.io/reactwise/vendors/reactwise-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reactwise-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reactwise.com/terms-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reactwise.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reactwise.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.reactwise.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.reactwise.com/team
- group: start
  title: ''
  type: GettingStarted
  url: https://www.reactwise.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.reactwise.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ReactWise
- group: auth
  href: https://artifacts.apis.io/reactwise/security/reactwise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reactwise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reactwise.com/
coverage:
  checked: '2026-12-20'
  detail: Access to the OpenAPI spec at https://apidocs.reactwise.com/openapi.json requires a password.
  evidence:
  - status: 200
    url: https://apidocs.reactwise.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-20'
description: ReactWise provides AI‑driven optimization platforms for chemical process development, offering tools such as high‑throughput experimentation (HTE) plate design, kinetic modeling (Kinetics360), solvent selection, and integrated hardware‑software workflows. Their solutions accelerate discovery and scale‑up by applying machine learning to predict optimal reaction conditions, reduce experimental cycles, and improve yields for pharmaceutical and materials companies.
image: https://cdn.prod.website-files.com/690c5ed90bb510d74eb2e77b/698b5051c99c8604ec679735_opengraph.png
layout: provider
modified: '2026-12-20'
name: ReactWise
nav: Providers
network: true
overview: 'ReactWise is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Process Optimization, AI Copilot, and Kinetic Modeling.


  ReactWise''s developer surface includes getting-started guide, documentation, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 18.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReactWise Domain Security
  slug: reactwise-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: reactwise
tags:
- Process Optimization
- AI Copilot
- Kinetic Modeling
website: https://www.reactwise.com/
---

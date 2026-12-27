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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MotionSpec provides a CSS motion accessibility checking service for web agencies. The developer portal offers documentation at https://motionspec.dev/for/developers.
  name: MotionSpec API
  slug: motionspec-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/motionspec-dev/plans/motionspec-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/motionspec-dev-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://motionspec.dev/Impressum.dc
- group: design
  href: https://artifacts.apis.io/motionspec-dev/conformance/motionspec-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/motionspec-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/motionspec-dev/llms/motionspec-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/motionspec-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/motionspec-dev/well-known/motionspec-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/motionspec-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/motionspec-dev/well-known/motionspec-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/motionspec-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/motionspec-dev/hosts/motionspec-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/motionspec-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/motionspec-dev/vendors/motionspec-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/motionspec-dev-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://motionspec.dev/support
- group: start
  title: ''
  type: Sandbox
  url: https://motionspec.dev/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://motionspec.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://motionspec.dev/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://motionspec.dev/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://motionspec.dev/for/developers
- group: company
  title: ''
  type: Blog
  url: https://motionspec.dev/blog/
- group: auth
  href: https://artifacts.apis.io/motionspec-dev/security/motionspec-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/motionspec-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/motionspec-dev/security/motionspec-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motionspec-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://motionspec.dev/
coverage:
  checked: '2026-11-18'
  detail: The developer portal provides documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://motionspec.dev/for/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MotionSpec provides a CSS motion accessibility checking service for web agencies. Built by Kevin Fröba of Fröba Sales Solutions UG in Germany, it offers a free online scan of web pages to detect CSS loops and motion that ignore reduced‑motion preferences, along with suggested fixes. The service is key‑less, MIT‑licensed, and includes a paid Motion Report for documented hand‑off. It focuses on UI motion accessibility, offering transparent pricing and open‑source tooling.
image: https://motionspec.dev/og-2026-08.png
layout: provider
modified: '2026-11-18'
name: MotionSpec
nav: Providers
network: true
overview: 'MotionSpec is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Motion Spec, Accessibility, CSS, Web Agencies, and Open Source.


  MotionSpec''s developer surface includes support, sandbox, pricing, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: MotionSpec Plans Pricing
  plan_count: 2
  slug: motionspec-dev-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    base: 24.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MotionSpec Domain Security
  slug: motionspec-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MotionSpec Vulnerability Disclosure
  slug: motionspec-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: motionspec-dev
tags:
- Motion Spec
- Accessibility
- CSS
- Web Agencies
- Open Source
website: https://motionspec.dev/
---

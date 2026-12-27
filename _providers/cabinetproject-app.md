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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cabinetproject-app/llms/cabinetproject-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cabinetproject-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/cabinetproject-app/well-known/cabinetproject-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cabinetproject-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/cabinetproject-app/hosts/cabinetproject-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cabinetproject-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/cabinetproject-app/vendors/cabinetproject-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cabinetproject-app-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cabinetproject.app/login
- group: start
  title: ''
  type: Login
  url: https://api.cabinetproject.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://dev.cabinetproject.app/
- group: auth
  href: https://artifacts.apis.io/cabinetproject-app/security/cabinetproject-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cabinetproject-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cabinetproject.app/
- group: company
  title: ''
  type: Blog
  url: https://cabinetproject.app/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://cabinetproject.app/#pricing
- group: operate
  title: ''
  type: Support
  url: https://cabinetproject.app/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cabinetproject.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cabinetproject.app/privacy/
- group: commercial
  href: https://artifacts.apis.io/cabinetproject-app/terms/cabinetproject-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cabinetproject-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cabinetproject-app/privacy/cabinetproject-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cabinetproject-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cabinetproject-app/eligibility/cabinetproject-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cabinetproject-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cabinetproject-app/ai-preferences/cabinetproject-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cabinetproject-app-ai-preferences.yml
coverage:
  checked: '2026-11-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite public documentation pages.
  evidence:
  - status: 404
    url: https://api.cabinetproject.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Design Master Solutions LLC provides software for US RTA and semi‑custom cabinet dealers and installer crews. It offers quoting by SKU and multiplier, kitchen layout drawing, order management, delivery verification, install routing, punch‑list tracking, and QuickBooks sync, with a 14‑day free trial and tiered pricing plans.
image: https://cabinetproject.app/assets/logo-horizontal-1200.png
layout: provider
modified: '2026-11-03'
name: Design Master Solutions LLC
nav: Providers
network: true
overview: 'Design Master Solutions LLC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cabinet Software, Quoting, Dealer Tools, and QuickBooks Integration.


  Design Master Solutions LLC''s developer surface includes documentation, engineering blog, pricing, support, and 14 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.71
  coverage:
    artifact_dirs: 13
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 46.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Design Master Solutions LLC Domain Security
  slug: cabinetproject-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cabinetproject-app
tags:
- Cabinet Software
- Quoting
- Dealer Tools
- QuickBooks Integration
website: https://cabinetproject.app/
---

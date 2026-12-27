---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/viaphoton/packages/viaphoton-packages.yml
  title: ''
  type: Packages
  url: packages/viaphoton-packages.yml
- group: commercial
  href: https://artifacts.apis.io/viaphoton/plans/viaphoton-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viaphoton-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/viaphoton/rate-limits/viaphoton-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/viaphoton-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/viaphoton/llms/viaphoton-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viaphoton-llms.txt
- group: auth
  href: https://artifacts.apis.io/viaphoton/security/viaphoton-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viaphoton-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viaphoton.com/
- group: company
  title: ''
  type: Blog
  url: https://viaphoton.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://viaphoton.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viaphoton.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viaphoton.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/viaPhoton
- group: other
  title: ''
  type: Configurator
  url: https://configure.viaphoton.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/viaphoton_stock/
- group: commercial
  href: https://artifacts.apis.io/viaphoton/terms/viaphoton-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/viaphoton-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/viaphoton/privacy/viaphoton-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/viaphoton-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/viaphoton/eligibility/viaphoton-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/viaphoton-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/viaphoton/ai-preferences/viaphoton-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/viaphoton-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/viaphoton/data-license/viaphoton-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/viaphoton-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: viaPhoton is a fiber optic cable-assembly manufacturer that sells through a configure-price-quote tool, not a developer program; STEP 0b contract discovery did surface one first-party API host (pp-api.viaphoton.com, the Node/Express backend of the public product configurator, keyed from the configurator page) but it serves no spec, reference, or discovery document, and every OpenAPI, Swagger, GraphQL, MCP and agent-card path 404s across all three viaPhoton hosts.
  evidence:
  - status: 404
    url: https://pp-api.viaphoton.com/openapi.json
  - status: 404
    url: https://pp-api.viaphoton.com/graphql
  - status: 404
    url: https://configure.viaphoton.com/.well-known/agent-card.json
  - status: 202
    url: https://viaphoton.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-09-02'
description: viaPhoton is a Naperville, Illinois fiber optic connectivity manufacturer, founded in 2020, that designs and builds high-density fiber solutions for hyperscale and enterprise data centers, 5G and broadband access networks, and AI network fabrics. Its catalog spans inside-plant products (fiber trunks, fiber arrays, patch cords, MPO/MTP connectivity, structured cabling) and outside-plant products (outdoor fiber jumpers, fiber drop cables, outdoor trunks), produced in a domestic "micro-factory" model intended to shorten lead times against an industry that sources roughly 90% of fiber optic material offshore. viaPhoton sells through a configure-price-quote product configurator rather than a developer program; it publishes no public API, SDK, developer portal, or machine-readable API contract.
image: https://configure.viaphoton.com/img/logo_with_text.svg
layout: provider
modified: '2026-09-02'
name: viaPhoton
nav: Providers
network: true
overview: 'viaPhoton is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fiber Optics, Telecommunications, Networking, and Data Center.


  viaPhoton''s developer surface includes engineering blog, support, and 16 more developer resources.'
plans:
- name: viaPhoton Plans Pricing
  plan_count: 0
  slug: viaphoton-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: viaPhoton Rate Limits
  slug: viaphoton-rate-limits
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.4
      score: 1.9
      weight: 0.15
    base: 8.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.65
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/viaphoton/viaphoton-2026-10-11T132934.png
security:
- kind: domain-security
  name: viaPhoton Domain Security
  slug: viaphoton-domain-security
  summary_line: TLSv1.3 · DMARC
slug: viaphoton
tags:
- Company
- Fiber Optics
- Telecommunications
- Networking
- Data Center
- Broadband
- Manufacturing
- Hardware
- Connectivity
- 5G
website: https://viaphoton.com/
---

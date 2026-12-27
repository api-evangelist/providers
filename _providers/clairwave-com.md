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
- description: Predictive underwater acoustic modeling API providing sonar performance, transmission loss, and source‑level modeling.
  name: Clairwave API
  slug: clairwave-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/clairwave-com/llms/clairwave-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clairwave-com-llms.txt
- group: other
  href: https://artifacts.apis.io/clairwave-com/hosts/clairwave-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clairwave-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/clairwave-com/vendors/clairwave-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clairwave-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clairwave-com/security/clairwave-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clairwave-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clairwave.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.clairwave.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.clairwave.com/manual/clairwave-getting-started.pdf
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clairwave.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clairwave.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clairwave.com/data-handling.html
- group: commercial
  href: https://artifacts.apis.io/clairwave-com/terms/clairwave-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clairwave-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clairwave-com/privacy/clairwave-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clairwave-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clairwave-com/eligibility/clairwave-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clairwave-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clairwave-com/ai-preferences/clairwave-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clairwave-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clairwave-com/data-license/clairwave-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clairwave-com-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: Documentation is provided only as a PDF with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.clairwave.com/manual/clairwave-getting-started.pdf
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Clairwave provides predictive underwater acoustic modeling for ocean science, offshore energy, environmental impact assessment, and maritime operations. Their platform offers physics‑based sonar performance, transmission loss, and source‑level modeling using real bathymetry and forecast sound‑speed fields, validated against hydrophone data. Users can run simulations up to 10 days ahead, with options for free, premium, and enterprise plans, supporting GPU solvers and live AIS tracking.
image: https://www.clairwave.com/favicon-32x32.png
layout: provider
modified: '2026-11-03'
name: Clairwave
nav: Providers
network: true
overview: 'Clairwave is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Underwater Acoustics, marine modeling, environmental impact assessment, Offshore Energy, and port and shipping.


  Clairwave''s developer surface includes documentation, pricing, and 13 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 12.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.19
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clairwave Domain Security
  slug: clairwave-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clairwave-com
tags:
- Underwater Acoustics
- marine modeling
- environmental impact assessment
- Offshore Energy
- port and shipping
- AI Integration
website: https://clairwave.com/
---

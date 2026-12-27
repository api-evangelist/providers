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
  url: https://trust.canvasaas.com/
- group: other
  href: https://artifacts.apis.io/canvasaas-com/hosts/canvasaas-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/canvasaas-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://canvasaas.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://canvasaas.com/privacy
- group: start
  title: ''
  type: Login
  url: https://canvasaas.com/signin
- group: auth
  href: https://artifacts.apis.io/canvasaas-com/security/canvasaas-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/canvasaas-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/canvasaas-com/security/canvasaas-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/canvasaas-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://canvasaas.com/
- group: commercial
  href: https://artifacts.apis.io/canvasaas-com/terms/canvasaas-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/canvasaas-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/canvasaas-com/privacy/canvasaas-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/canvasaas-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/canvasaas-com/compliance/canvasaas-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/canvasaas-com-compliance.yml
- group: other
  href: https://artifacts.apis.io/canvasaas-com/eligibility/canvasaas-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/canvasaas-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/canvasaas-com/ai-preferences/canvasaas-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/canvasaas-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/canvasaas-com/data-license/canvasaas-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/canvasaas-com-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: The provider's website offers no developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://canvasaas.com/
  reason: no-developer-program
  state: none
created: '2026-11-04'
description: CanvasaaS provides an AI‑powered platform offering 19 strategic frameworks, presentation decks, and cross‑model intelligence tools. Users can generate Business Model Canvas, SWOT analyses, Porter’s Five Forces, BCG Matrix, Ansoff Matrix, Value Chain, financial forecasts, market sizing and more in minutes, all powered by integrated AI to accelerate strategic planning.
layout: provider
modified: '2026-11-04'
name: CanvasaaS
nav: Providers
network: true
overview: CanvasaaS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Strategic Planning, Business Tools, Presentation Decks, and Canvas.
random_paper: 29
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 16.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.11
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CanvasaaS Domain Security
  slug: canvasaas-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: CanvasaaS Trust Center
  slug: canvasaas-com-trust-center
  summary_line: SOC 2, GDPR
slug: canvasaas-com
tags:
- Artificial Intelligence
- Strategic Planning
- Business Tools
- Presentation Decks
- Canvas
website: https://canvasaas.com/
---

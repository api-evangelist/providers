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
- group: operate
  href: https://artifacts.apis.io/vektor-medical/rate-limits/vektor-medical-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vektor-medical-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.vektormedical.com/
- group: operate
  title: ''
  type: Support
  url: https://www.vektormedical.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.vektormedical.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vektormedical.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vektormedical.com/privacypolicy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vektor-Medical
- group: design
  href: https://artifacts.apis.io/vektor-medical/conformance/vektor-medical-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vektor-medical-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vektor-medical/conformance/vektor-medical-conformance.yml
  title: ''
  type: Compliance
  url: conformance/vektor-medical-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vektor-medical/security/vektor-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vektor-medical-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vektor-medical/plans/vektor-medical-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vektor-medical-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/vektor-medical/llms/vektor-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vektor-medical-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vektor-medical/terms/vektor-medical-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vektor-medical-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vektor-medical/privacy/vektor-medical-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vektor-medical-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vektor-medical/eligibility/vektor-medical-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vektor-medical-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vektor-medical/ai-preferences/vektor-medical-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vektor-medical-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vektor-medical/data-license/vektor-medical-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vektor-medical-data-license.yml
coverage:
  checked: '2026-09-02'
  detail: 'Vektor Medical ships FDA-cleared vMap software but exposes no developer surface at all: www.vektormedical.com is a 13-page Webflow marketing site whose own sitemap has no /developers, /docs or /api page, every API-shaped and /.well-known path 404s, the GitHub org github.com/Vektor-Medical has 0 public repositories, and the only non-marketing host in certificate transparency, vmark.vektormedical.com, refuses connections on TCP/443.'
  evidence:
  - status: 404
    url: https://www.vektormedical.com/developers
  - status: 404
    url: https://www.vektormedical.com/openapi.json
  - status: 404
    url: https://www.vektormedical.com/.well-known/api-catalog
  - status: 200
    url: https://www.vektormedical.com/sitemap.xml
  - note: TCP/443 closed or filtered; no HTTP response. One bounded attempt, not retried.
    status: 0
    url: https://vmark.vektormedical.com/
  reason: no-developer-program
  state: none
created: '2026-09-02'
description: Vektor Medical is a San Diego based medical technology company whose vMap system is an FDA-cleared and CE-marked, AI-based arrhythmia mapping solution. vMap analyzes standard 12-lead ECG data and produces beat-by-beat 2D and 3D cardiac source maps across all four chambers of the heart in about a minute, without requiring an invasive catheter-based mapping procedure. Electrophysiologists use it for triage, procedural planning and ablation guidance across focal and fibrillation-type arrhythmias and atrial and ventricular pacing. The product is delivered as Software as a Medical Device to hospitals and health systems under clinical agreements. Vektor Medical publishes no public developer program, API reference, or machine-readable API contract.
image: https://cdn.prod.website-files.com/5db9a6ed1744c7a1b2239493/64ff84ee4ddb658f592864ef_vmap-opengraph.png
layout: provider
modified: '2026-09-02'
name: Vektor Medical
nav: Providers
network: true
overview: 'Vektor Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Cardiology, and Electrophysiology.


  Vektor Medical''s developer surface includes support, engineering blog, and 15 more developer resources.'
plans:
- name: Vektor Medical Plans Pricing
  plan_count: 0
  slug: vektor-medical-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Vektor Medical Rate Limits
  slug: vektor-medical-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 17.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.87
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 17.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vektor-medical/vektor-medical-2026-10-11T132820.png
security:
- kind: domain-security
  name: Vektor Medical Domain Security
  slug: vektor-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vektor-medical
tags:
- Company
- Medical Devices
- Healthcare
- Cardiology
- Electrophysiology
- Artificial Intelligence
- Software as a Medical Device
- Diagnostics
website: https://www.vektormedical.com/
---

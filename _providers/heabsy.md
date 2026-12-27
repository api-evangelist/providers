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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/heabsy/plans/heabsy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heabsy-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://heabsy.com/compliance
- group: other
  href: https://artifacts.apis.io/heabsy/overlays/heabsy-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/heabsy-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/heabsy/llms/heabsy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heabsy-llms.txt
- group: agent
  href: https://artifacts.apis.io/heabsy/well-known/heabsy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heabsy-well-known.yml
- group: other
  href: https://artifacts.apis.io/heabsy/hosts/heabsy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heabsy-hosts.yml
- group: other
  href: https://artifacts.apis.io/heabsy/vendors/heabsy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heabsy-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://heabsy.com/products/security
- group: company
  title: ''
  type: Blog
  url: https://heabsy.com/de/blog
- group: auth
  href: https://artifacts.apis.io/heabsy/security/heabsy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/heabsy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/heabsy/security/heabsy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heabsy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heabsy.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.heabsy.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://heabsy.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heabsy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heabsy.com/privacy
- group: commercial
  href: https://artifacts.apis.io/heabsy/terms/heabsy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/heabsy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/heabsy/privacy/heabsy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heabsy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heabsy/eligibility/heabsy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/heabsy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/heabsy/ai-preferences/heabsy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/heabsy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/heabsy/data-license/heabsy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/heabsy-data-license.yml
created: '2026-10-02'
description: Heabsy provides an OpenAI‑compatible inference API hosted in the European Economic Area, targeting regulated industries such as finance, insurance, and manufacturing. The platform offers sovereign AI models with zero data retention, compliance with EU AI regulations, and detailed security certifications. It includes a developer console for key management, pricing tiers, and extensive documentation for integration.
image: https://heabsy.com/og/index.png
layout: provider
modified: '2026-10-02'
name: Heabsy
nav: Providers
network: true
overview: 'Heabsy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Inference, OpenAI-Compatible, EU-regulated, and Software-as-a-Service.


  Heabsy''s developer surface includes engineering blog, documentation, pricing, and 18 more developer resources.'
plans:
- name: Heabsy Plans Pricing
  plan_count: 3
  slug: heabsy-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 24.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.28
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 26.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heabsy/heabsy-2026-10-11T105146.png
security:
- kind: domain-security
  name: Heabsy Domain Security
  slug: heabsy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Heabsy Trust Center
  slug: heabsy-trust-center
  summary_line: SOC 2, ISO 27001
slug: heabsy
tags:
- Artificial Intelligence
- Inference
- OpenAI-Compatible
- EU-regulated
- Software-as-a-Service
website: https://heabsy.com
---

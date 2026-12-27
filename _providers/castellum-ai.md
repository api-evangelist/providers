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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/castellum-ai/hosts/castellum-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/castellum-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/castellum-ai/vendors/castellum-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/castellum-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.castellum.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.castellum.ai/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.castellum.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.castellum.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.castellum.ai/news/castellumai-partners-with-hummingbird
- group: auth
  href: https://artifacts.apis.io/castellum-ai/security/castellum-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/castellum-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.castellum.ai/
- group: commercial
  href: https://artifacts.apis.io/castellum-ai/terms/castellum-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/castellum-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/castellum-ai/privacy/castellum-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/castellum-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/castellum-ai/eligibility/castellum-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/castellum-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/castellum-ai/ai-preferences/castellum-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/castellum-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/castellum-ai/data-license/castellum-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/castellum-ai-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: The main website returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.castellum.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-07'
description: Castellum.AI provides AI‑driven AML/KYC compliance solutions for banks, credit unions, fintechs and crypto firms. Its platform combines real‑time risk data, screening engines and explainable AI agents to automate sanctions, PEP, adverse‑media and transaction monitoring, reducing false positives by up to 94% and accelerating alert resolution.
image: http://static1.squarespace.com/static/5ea598ee75871632a4bd427f/t/686c13370ca01d00cb8fd512/1751913271842/Castellum.AI-Logo-Transparent-Black+%281%29+%281%29.png?format=1500w
layout: provider
modified: '2026-10-07'
name: Castellum.AI
nav: Providers
network: true
overview: 'Castellum.AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AML, KYC, Fintech, and Compliance.


  Castellum.AI''s developer surface includes support, pricing, and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 14.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.41
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/castellum-ai/castellum-ai-2026-11-03T123454.png
security:
- kind: domain-security
  name: Castellum.AI Domain Security
  slug: castellum-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: castellum-ai
tags:
- Company
- AML
- KYC
- Fintech
- Compliance
- Artificial Intelligence
website: https://www.castellum.ai/
---

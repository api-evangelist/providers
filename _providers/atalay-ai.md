---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
  score: 17.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/atalay-ai/llms/atalay-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atalay-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/atalay-ai/well-known/atalay-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atalay-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/atalay-ai/hosts/atalay-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atalay-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/atalay-ai/security/atalay-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atalay-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://atalay.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://atalay.ai/gelistiriciler
- group: company
  title: ''
  type: Blog
  url: https://atalay.ai/blog
- group: operate
  title: ''
  type: Support
  url: mailto:destek@atalay.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.atalay.ai/kullanim-kosullari
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.atalay.ai/gizlilik-politikasi
- group: start
  title: ''
  type: SignUp
  url: https://app.atalay.ai/giris
- group: commercial
  href: https://artifacts.apis.io/atalay-ai/terms/atalay-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atalay-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atalay-ai/privacy/atalay-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atalay-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atalay-ai/eligibility/atalay-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atalay-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atalay-ai/ai-preferences/atalay-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atalay-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atalay-ai/data-license/atalay-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atalay-ai-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: Developer portal pages are JavaScript-rendered SPA, providing no machine-readable spec.
  evidence:
  - status: 200
    url: https://atalay.ai/gelistiriciler
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: Müşteri mesajını, teklifi, paylaşımı ve muhasebeyi yapay zekâ çalışanların hazırlar, onay sende kalır. Web sitesi, e-ticaret, e-Fatura aynı yerde. İşletmenizin Yapay Zekası. Mesajı, paylaşımı, teklifi ve muhasebeyi yapay zekâ çalışanları hazırlar; son söz senin.
image: https://atalay.ai/logo.png
layout: provider
modified: '2026-11-01'
name: Atalay AI
nav: Providers
network: true
overview: 'Atalay AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Business, Software-as-a-Service, and Turkish.


  Atalay AI''s developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.49
  coverage:
    artifact_dirs: 26
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/atalay-ai/atalay-ai-2026-12-08T193129.png
security:
- kind: authentication
  name: Atalay AI Authentication
  slug: atalay-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Atalay AI Domain Security
  slug: atalay-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atalay-ai
tags:
- Artificial Intelligence
- Automation
- Business
- Software-as-a-Service
- Turkish
website: https://atalay.ai/
---

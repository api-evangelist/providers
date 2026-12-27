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
- group: company
  title: ''
  type: Website
  url: https://complybridge.xyz
- group: start
  title: ''
  type: SignUp
  url: https://app.complybridge.xyz/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.complybridge.xyz/auth/login
- group: operate
  title: ''
  type: Support
  url: https://complybridge.xyz/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://complybridge.xyz/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://complybridge.xyz/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/complybridge-inc/security/complybridge-inc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/complybridge-inc-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://complybridge.xyz/security
- group: auth
  href: https://artifacts.apis.io/complybridge-inc/security/complybridge-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complybridge-inc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/complybridge-inc/llms/complybridge-inc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/complybridge-inc-llms.txt
- group: build
  title: ''
  type: Integrations
  url: https://complybridge.xyz/integrations
- group: commercial
  href: https://artifacts.apis.io/complybridge-inc/terms/complybridge-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/complybridge-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/complybridge-inc/privacy/complybridge-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/complybridge-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/complybridge-inc/compliance/complybridge-inc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/complybridge-inc-compliance.yml
- group: docs
  href: https://artifacts.apis.io/complybridge-inc/ai-preferences/complybridge-inc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/complybridge-inc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/complybridge-inc/data-license/complybridge-inc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/complybridge-inc-data-license.yml
created: '2026-07-17'
description: 'ComplyBridge is a compliance operating system for regulated financial services firms operating in the European Economic Area — banks and credit institutions, electronic money institutions, crypto-asset service providers, payment institutions, and investment firms. The SaaS platform automates the operational compliance workload that would otherwise sit with an outside law firm or an in-house compliance team: wizard-driven license and authorisation packs (License Builder), regulatory policy generation (Policy Studio), a natural-language regulatory Copilot, obligation tracking and audit logs (Compliance Dashboard), repository scanning against the rulebook (Code Compliance), KYB intake and a director/officer/UBO Data Room, and an EU Whistleblower Directive channel (Confide). Coverage spans MiCA, PSD2/PSD3, EMD2/EMD3, MiFID II, DORA, GDPR, and the AML/CFT framework (AMLD5/6, AMLR/AMLA). Surfaced as a portfolio company of 500 Global and enriched into the API Evangelist network.'
image: https://complybridge.xyz/favicon.ico
layout: provider
modified: '2026-07-18'
name: ComplyBridge
nav: Providers
network: true
overview: 'ComplyBridge is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, RegTech, Financial Services, and MiCA.


  ComplyBridge''s developer surface includes signup flow, support, and 14 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.4
      score: 11.6
      weight: 0.15
    base: 17.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/complybridge-inc/complybridge-inc-2026-07-25T210203.png
security:
- kind: domain-security
  name: ComplyBridge Domain Security
  slug: complybridge-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ComplyBridge Trust Center
  slug: complybridge-inc-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: complybridge-inc
tags:
- Company
- Compliance
- RegTech
- Financial Services
- MiCA
- PSD2
- GDPR
- AML
- KYB
- Governance Risk and Compliance
website: https://complybridge.xyz
---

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
  url: https://www.get-carrot.com/
- group: company
  title: ''
  type: Blog
  url: https://www.get-carrot.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.get-carrot.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.get-carrot.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.get-carrot.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.get-carrot.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/carrot/security/carrot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/carrot-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.get-carrot.com/trust-center
- group: auth
  href: https://artifacts.apis.io/carrot/security/carrot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carrot-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/carrot/llms/carrot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carrot-llms.txt
- group: commercial
  href: https://artifacts.apis.io/carrot/terms/carrot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carrot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carrot/privacy/carrot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carrot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carrot/eligibility/carrot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carrot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carrot/ai-preferences/carrot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carrot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carrot/data-license/carrot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carrot-data-license.yml
created: '2026-07-17'
description: Carrot is a global fertility and family-building benefits platform that helps employers, health plans, benefits consultants, and labor unions offer inclusive reproductive care to their members. Carrot supports the full journey — preconception, IVF and IUI, egg, sperm, and embryo preservation, gestational surrogacy, adoption, pregnancy and postpartum care, men's health, and hormonal and menopause support — across 175+ countries and 17,000+ providers. Products include Carrot Intelligence (an AI clinical platform), Carrot Rx medication sourcing, the Carrot Card payment solution, and Carrot Sprints metabolic-fertility programs. Backed by CRV; added to the API Evangelist network from VC portfolio enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carrot.png
layout: provider
modified: '2026-07-18'
name: Carrot
nav: Providers
network: true
overview: 'Carrot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Fertility, Family Building, and Employee Benefits.


  Carrot''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 12.1
      score: 13.3
      weight: 0.15
    base: 18.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carrot/carrot-2026-07-25T204640.png
security:
- kind: domain-security
  name: Carrot Domain Security
  slug: carrot-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Carrot Trust Center
  slug: carrot-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
slug: carrot
tags:
- Company
- Healthcare
- Fertility
- Family Building
- Employee Benefits
- Reproductive Health
- Health Plans
- Menopause
website: https://www.get-carrot.com/
---

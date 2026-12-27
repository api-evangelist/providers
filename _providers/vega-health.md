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
  href: https://artifacts.apis.io/vega-health/security/vega-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vega-health-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.vegahealth.com/
- group: auth
  href: https://artifacts.apis.io/vega-health/security/vega-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vega-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vega-health/well-known/vega-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vega-health-well-known.yml
- group: agent
  href: https://artifacts.apis.io/vega-health/llms/vega-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vega-health-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.vegahealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.vegahealth.com/insights/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vegahealth.com/policies/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vegahealth.com/policies/terms-of-service/
- group: operate
  title: ''
  type: Contact
  url: https://www.vegahealth.com/contact/
- group: company
  title: ''
  type: Press
  url: https://www.vegahealth.com/press/
- group: company
  title: ''
  type: Newsletter
  url: https://www.vegahealth.com/newsletter/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vega-health/
- group: commercial
  href: https://artifacts.apis.io/vega-health/terms/vega-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vega-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vega-health/privacy/vega-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vega-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vega-health/eligibility/vega-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vega-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vega-health/ai-preferences/vega-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vega-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vega-health/data-license/vega-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vega-health-data-license.yml
created: '2026-07-17'
description: Vega Health is a Durham, North Carolina healthcare AI company founded by Dr. Mark Sendak, formerly of the Duke Institute for Health Innovation. Its platform installs in a health system's own environment (cloud or on-prem) to integrate, evaluate, monitor, and scale clinical AI solutions, alongside a curated marketplace of vetted health AI solutions and commercialization support for academic AI research. Launched October 2025 with a $4M seed round led by Bessemer Venture Partners. The company publishes a SafeBase trust center (SOC 2, HIPAA) but no public API, developer portal, or SDKs as of 2026-07-21.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vega-health.png
layout: provider
modified: '2026-07-21'
name: Vega Health
nav: Providers
network: true
overview: 'Vega Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Clinical AI, and AI Governance.


  Vega Health''s developer surface includes engineering blog and 17 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 12.1
      score: 10.8
      weight: 0.15
    base: 15.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.92
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 14.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vega-health/vega-health-2026-09-02T165627.png
security:
- kind: domain-security
  name: Vega Health Domain Security
  slug: vega-health-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Vega Health Trust Center
  slug: vega-health-trust-center
  summary_line: SOC 2, HIPAA
slug: vega-health
tags:
- Company
- Healthcare
- Artificial Intelligence
- Clinical AI
- AI Governance
- Marketplace
- Health Systems
website: https://www.vegahealth.com/
---

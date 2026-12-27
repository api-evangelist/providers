---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
  href: https://artifacts.apis.io/medeloop/security/medeloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medeloop-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/medeloop/plans/medeloop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medeloop-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://medeloop.ai/blog
- group: company
  title: ''
  type: Website
  url: https://medeloop.ai
- group: start
  title: ''
  type: SignUp
  url: https://analytics.medeloop.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://medeloop.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medeloop.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medeloop.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://medeloop.ai/contact
- group: company
  title: ''
  type: About
  url: https://medeloop.ai/about
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/medeloop
- group: commercial
  href: https://artifacts.apis.io/medeloop/terms/medeloop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/medeloop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/medeloop/privacy/medeloop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/medeloop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/medeloop/eligibility/medeloop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/medeloop-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/medeloop/data-license/medeloop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/medeloop-data-license.yml
created: '2026-07-17'
description: Medeloop is an AI platform for the clinical research lifecycle, describing itself as an operating system for clinical research that spans grant discovery and funding, real-world evidence generation from patient data, and delivering actionable intelligence at the point of care. Its products include Medeloop Analytics (AI agents that analyze EHR, claims, and registry data without requiring users to code), EvidenceKit (analytics paired with all-payer claims data), Medeloop Grants (AI-assisted grant discovery and proposal writing), and Medeloop Care (population health and care management). The platform is federated (compute moves to the data, which stays in the customer's infrastructure), CDM-agnostic (Epic, Cerner, Meditech, OMOP, i2b2, or custom schemas), and model-agnostic (routing tasks across OpenAI, Anthropic, or DeepSeek), with multi-cloud deployment across AWS, Azure, GCP, and on-premise. It serves pharmaceutical and life-sciences companies, health systems, and clinical
  researchers. As of this enrichment pass Medeloop publishes no public API, developer portal, or OpenAPI specification; its documentation host (docs.medeloop.ai) is gated behind Okta authentication and its analytics application is a private client login.
image: https://medeloop.ai/assets/og-image.png
layout: provider
modified: '2026-10-06'
name: Medeloop
nav: Providers
network: true
overview: 'Medeloop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Research, Artificial Intelligence, and Real-World Evidence.


  Medeloop''s developer surface includes engineering blog, signup flow, pricing, support, and 11 more developer resources.'
plans:
- name: Medeloop Plans Pricing
  plan_count: 12
  slug: medeloop-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 18.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.4
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medeloop/medeloop-2026-08-07T172319.png
security:
- kind: domain-security
  name: Medeloop Domain Security
  slug: medeloop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medeloop
tags:
- Company
- Healthcare
- Clinical Research
- Artificial Intelligence
- Real-World Evidence
- Health Data
- Life Sciences
- Population Health
website: https://medeloop.ai
---

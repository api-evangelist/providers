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
- group: company
  title: ''
  type: Website
  url: https://responsiv.ai/
- group: other
  title: ''
  type: Platform
  url: https://responsiv.ai/platform
- group: start
  title: ''
  type: Login
  url: https://product.responsiv.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://responsiv.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://responsiv.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/responsiv-ai
- group: auth
  href: https://artifacts.apis.io/responsiv/security/responsiv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/responsiv-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/responsiv/terms/responsiv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/responsiv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/responsiv/privacy/responsiv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/responsiv-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/responsiv/ai-preferences/responsiv-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/responsiv-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/responsiv/data-license/responsiv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/responsiv-data-license.yml
created: '2026-07-17'
description: Responsiv is an AI-powered regulatory intelligence and compliance platform that helps organizations monitor regulatory change, translate laws and regulations into clear actionable requirements, identify compliance gaps against existing policies and controls, and track remediation through to completion. The platform continuously monitors 1,000+ regulatory sources across 50+ jurisdictions, routes alerts by business unit, topic, or jurisdiction, maintains an obligations register, and offers agentic legal research with fully cited sources. It serves compliance teams in financial services, health and P&C insurance, and consumer tech. Backed by Greylock. As of this enrichment pass the company exposes no public API, developer portal, or documentation surface.
image: https://responsiv.ai/images/logo.svg
layout: provider
modified: '2026-07-20'
name: Responsiv
nav: Providers
network: true
overview: Responsiv is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Application, Regulatory Compliance, RegTech, and Governance Risk and Compliance.
random_paper: 1
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 16.6
      score: 8.1
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.63
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/responsiv/responsiv-2026-09-02T153557.png
security:
- kind: domain-security
  name: Responsiv Domain Security
  slug: responsiv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: responsiv
tags:
- Company
- Application
- Regulatory Compliance
- RegTech
- Governance Risk and Compliance
- Legal Research
- Artificial Intelligence
- Financial Services
- Insurance
website: https://responsiv.ai/
---

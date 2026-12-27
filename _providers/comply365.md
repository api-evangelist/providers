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
  url: https://comply365.com/
- group: operate
  title: ''
  type: Support
  url: https://comply365.com/services-support/
- group: company
  title: ''
  type: Blog
  url: https://comply365.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://comply365.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://comply365.com/terms-of-use/
- group: auth
  title: ''
  type: Compliance
  url: https://comply365.com/security/
- group: design
  href: https://artifacts.apis.io/comply365/conformance/comply365-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comply365-conformance.yml
- group: auth
  href: https://artifacts.apis.io/comply365/security/comply365-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comply365-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/comply365/llms/comply365-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comply365-llms.txt
- group: commercial
  href: https://artifacts.apis.io/comply365/terms/comply365-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comply365-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comply365/privacy/comply365-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/comply365-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/comply365/compliance/comply365-compliance.yml
  title: ''
  type: Attestations
  url: compliance/comply365-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/comply365/data-license/comply365-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comply365-data-license.yml
created: '2026-07-17'
description: 'Comply365 is an enterprise SaaS provider of operational content, safety, and training management software for highly regulated, safety-critical industries including airlines, defense, rail, and MRO (maintenance, repair, and overhaul). Its AI-powered platform unifies three mission-critical products: ContentManager365 for authoring, managing, and distributing controlled operational documentation and manuals; SafetyManager365 for safety reporting, investigation, and root-cause analysis; and TrainingManager365 for workforce readiness and compliance training. Comply365 helps regulated operators shorten document change cycles, maintain regulatory compliance, and connect frontline teams to the current, approved content they need. The company is an Insight Partners portfolio company and is an ISO 27001 and ISO 9001 certified organization.'
image: https://cdn-ilebfog.nitrocdn.com/zelQwpamgcYCHMhQGbcNZjlnqkoUpEgW/assets/images/optimized/rev-0cff8b7/comply365.com/wp-content/themes/Comply365/30f4134c5cdecb83795aead845bfba51.favicon.png
layout: provider
modified: '2026-07-18'
name: Comply365
nav: Providers
network: true
overview: 'Comply365 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, Compliance, Content Management, and Safety Management.


  Comply365''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 16.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.52
  coverage:
    artifact_dirs: 12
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
    operational_transparency: 0.0
  previous_composite: 17.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/comply365/comply365-2026-07-25T210154.png
security:
- kind: domain-security
  name: Comply365 Domain Security
  slug: comply365-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: comply365
tags:
- Company
- Aviation
- Compliance
- Content Management
- Safety Management
- Training Management
- Regulated Industries
- Defense
- Rail
- Software-as-a-Service
website: https://comply365.com/
---

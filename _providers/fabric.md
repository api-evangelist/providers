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
- group: auth
  href: https://artifacts.apis.io/fabric/security/fabric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabric-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fabrichealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.fabrichealth.com/blog
- group: company
  title: ''
  type: About
  url: https://www.fabrichealth.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.fabrichealth.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fabrichealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fabrichealth.com/terms-conditions
- group: commercial
  href: https://artifacts.apis.io/fabric/terms/fabric-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fabric-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fabric/privacy/fabric-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fabric-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fabric/eligibility/fabric-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fabric-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fabric/ai-preferences/fabric-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fabric-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fabric/data-license/fabric-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fabric-data-license.yml
created: '2026-07-17'
description: Fabric is a healthcare care-enablement platform (formerly Zipnosis, rebranded to Fabric in 2024) that streamlines access to virtual and in-person care. Its AI-powered system automates patient intake, symptom gathering, triage, and routing while integrating with existing EMR systems, serving health systems, hospitals, health plans, employers, and brokers. The platform spans synchronous and asynchronous virtual care delivery, an AI navigation and symptom-checking assistant, an intelligent provider directory and scheduling layer, a 50-state virtual clinical network (Evo), and patient engagement and care-management pathways. Fabric was assembled through the acquisitions of Zipnosis, GYANT, MeMD, TeamHealth Virtual Care, and UCM Digital Health. As of this profile Fabric does not publish a public developer API, SDKs, or a developer portal; integration is EMR-based and arranged via sales.
image: https://cdn.prod.website-files.com/65c1ba158f799a2bf146fce9/65ef990209fdc8fb2eb4d415_Fabric%20Open%20Graph.png
layout: provider
modified: '2026-07-19'
name: Fabric
nav: Providers
network: true
overview: 'Fabric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Virtual Care, and Digital Health.


  Fabric''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fabric/fabric-2026-07-25T214129.png
security:
- kind: domain-security
  name: Fabric Domain Security
  slug: fabric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fabric
tags:
- Company
- Healthcare
- Telehealth
- Virtual Care
- Digital Health
- Patient Engagement
- Care Navigation
- AI Triage
- EMR Integration
website: https://www.fabrichealth.com/
---

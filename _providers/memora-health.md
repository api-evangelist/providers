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
  href: https://artifacts.apis.io/memora-health/security/memora-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memora-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.memorahealth.com
- group: company
  title: ''
  type: Blog
  url: https://www.memorahealth.com/legacy/news-category/blog-posts
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.memorahealth.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.memorahealth.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/memora-health/terms/memora-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/memora-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/memora-health/privacy/memora-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/memora-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/memora-health/eligibility/memora-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/memora-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/memora-health/data-license/memora-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/memora-health-data-license.yml
created: '2026-07-17'
description: Memora Health is a healthcare technology company (now part of Commure) that provides an AI-powered platform for digitizing and automating complex care programs. Its intelligent care enablement platform combines clinical workflow automation, remote patient monitoring, symptom management, medication adherence, and patient education to reduce clinician inbox burden and keep enrolled patients engaged between visits. Memora serves health systems and provider organizations across maternal care, surgical care, gastrointestinal care, oncology, chronic care management, population health, and transitions of care. The company operates as an enterprise B2B solution and does not publish a public developer API, developer portal, or SDKs; integrations are delivered through direct enterprise engagements. Backed by General Catalyst, Memora is migrating onto the Commure platform at commure.com/engage.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/memora-health.png
layout: provider
modified: '2026-07-20'
name: Memora Health
nav: Providers
network: true
overview: 'Memora Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Patient Engagement, and Care Management.


  Memora Health''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memora-health/memora-health-2026-08-07T172546.png
security:
- kind: domain-security
  name: Memora Health Domain Security
  slug: memora-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: memora-health
tags:
- Company
- Healthcare
- Digital Health
- Patient Engagement
- Care Management
- Remote Patient Monitoring
- Clinical Workflow Automation
- Artificial Intelligence
website: https://www.memorahealth.com
---

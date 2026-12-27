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
  href: https://artifacts.apis.io/osmind/security/osmind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osmind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.osmind.org
- group: company
  title: ''
  type: Blog
  url: https://www.osmind.org/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.osmind.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.osmind.org/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/osmind/terms/osmind-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/osmind-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/osmind/privacy/osmind-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/osmind-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/osmind/eligibility/osmind-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/osmind-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/osmind/ai-preferences/osmind-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/osmind-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/osmind/data-license/osmind-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/osmind-data-license.yml
created: '2026-07-17'
description: Osmind is an interventional psychiatry platform that powers what it describes as the largest network of interventional psychiatry practices in the United States. The company provides a purpose-built electronic health record (EHR), billing and revenue-cycle management (RCM), measurement-based care and outcomes tracking, and a patient mobile app for practices delivering treatments such as ketamine, Spravato (esketamine), TMS, and other novel and interventional mental-health therapies. Osmind reports serving 1,000+ practices and supporting more than one million treatments delivered. It is a private B2B healthcare SaaS company backed by General Catalyst and other investors. As of this profile, Osmind publishes no public developer API, developer portal, API reference, SDKs, or webhook surface on its public site.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/osmind.png
layout: provider
modified: '2026-07-20'
name: Osmind
nav: Providers
network: true
overview: 'Osmind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Mental Health, Psychiatry, and Electronic Health Records.


  Osmind''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.29
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/osmind/osmind-2026-08-07T191010.png
security:
- kind: domain-security
  name: Osmind Domain Security
  slug: osmind-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: osmind
tags:
- Company
- Healthcare
- Mental Health
- Psychiatry
- Electronic Health Records
- Behavioral Health
- Digital Health
- Health Tech
website: https://www.osmind.org
---

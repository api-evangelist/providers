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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/agilemd/security/agilemd-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agilemd-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agilemd/security/agilemd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agilemd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agilemd.com/
- group: operate
  title: ''
  type: Support
  url: https://support.agilemd.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://agilemd.statuspage.io/
- group: company
  title: ''
  type: Blog
  url: https://agilemd.com/news
- group: start
  title: ''
  type: Login
  url: https://agilemd.com/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agilemd.com/about/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agilemd.com/about/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agilemd
- group: auth
  title: ''
  type: Security
  url: https://www.agilemd.com/security
- group: agent
  href: https://artifacts.apis.io/agilemd/llms/agilemd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agilemd-llms.txt
- group: commercial
  href: https://artifacts.apis.io/agilemd/terms/agilemd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agilemd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agilemd/privacy/agilemd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agilemd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agilemd/eligibility/agilemd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agilemd-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agilemd/ai-preferences/agilemd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agilemd-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agilemd/data-license/agilemd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agilemd-data-license.yml
created: '2026-07-17'
description: AgileMD is a clinical decision support company that embeds real-time predictive analytics and evidence-based clinical pathways directly into hospital electronic health record (EHR) workflows such as Epic and Cerner. Its FDA-cleared eCART Clinical Deterioration Suite continuously scores patient risk from nearly 100 real-time variables — labs, vital signs, and nursing assessments — to help care teams recognize deteriorating patients earlier, while its Clinical Pathways product standardizes evidence-based order sets, documentation, and protocols across care settings. AgileMD is used across 400+ hospitals by more than 150,000 clinical users and has processed millions of patient encounters. The company is backed by Y Combinator, MATTER, and Rock Health.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agilemd.png
layout: provider
modified: '2026-07-17'
name: Agilemd
nav: Providers
network: true
overview: 'Agilemd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Clinical Decision Support, Predictive Analytics, and EHR Integration.


  Agilemd''s developer surface includes support, engineering blog, and 15 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 12.1
      score: 16.6
      weight: 0.15
    base: 18.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.91
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agilemd/agilemd-2026-07-25T195306.png
security:
- kind: domain-security
  name: Agilemd Domain Security
  slug: agilemd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Agilemd Vulnerability Disclosure
  slug: agilemd-vulnerability-disclosure
  summary_line: contact published
slug: agilemd
tags:
- Company
- Healthcare
- Clinical Decision Support
- Predictive Analytics
- EHR Integration
- Clinical Pathways
- Patient Safety
- Machine Learning
- Medical Devices
website: https://www.agilemd.com/
---

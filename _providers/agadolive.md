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
    consent_identity: signal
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/agadolive/security/agadolive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agadolive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agadolive.com/
- group: company
  title: ''
  type: Blog
  url: https://www.agadolive.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agadolive.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agadolive.com/privacy
- group: commercial
  href: https://artifacts.apis.io/agadolive/terms/agadolive-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agadolive-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agadolive/eligibility/agadolive-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agadolive-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agadolive/ai-preferences/agadolive-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agadolive-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agadolive/data-license/agadolive-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agadolive-data-license.yml
created: '2026-07-17'
description: Agado Live is an AI-powered telerehabilitation platform built for physical therapy clinics, letting one therapist supervise many patients at once while capturing measurable outcomes. Its computer-vision engine extracts joint kinematics in real time from a single smartphone or webcam, with no wearables, markers, or proprietary hardware, then flags form issues live and directs the therapist's attention where it is needed most. The platform delivers Live Group Care, AI movement assessment, auto-generated SOAP notes, and specialized orthopedic, neurological, and geriatric protocols. Founded by Tzach Goren, Gili Yaron, Gil Shamai, and Vittaly Tavor, Agado Live operates from Tel Aviv and Boston and is backed by Techstars. Added to the API Evangelist network as a company profile; the company publishes a marketing and clinical site but no public developer API surface at this time.
image: https://static.wixstatic.com/media/045885_0e1880992b8b48b096f54818edd07b11~mv2.png
layout: provider
modified: '2026-07-17'
name: AgadoLive
nav: Providers
network: true
overview: 'AgadoLive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Telehealth, Rehabilitation, and Physical Therapy.


  AgadoLive''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agadolive/agadolive-2026-07-25T181746.png
security:
- kind: domain-security
  name: AgadoLive Domain Security
  slug: agadolive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agadolive
tags:
- Company
- Digital Health
- Telehealth
- Rehabilitation
- Physical Therapy
- Computer Vision
- Artificial Intelligence
- Healthcare
website: https://www.agadolive.com/
---

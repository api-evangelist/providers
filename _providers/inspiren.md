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
  url: https://www.inspiren.com/
- group: company
  title: ''
  type: About
  url: https://www.inspiren.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.inspiren.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inspiren.com/terms-privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inspiren.com/terms-privacy
- group: auth
  href: https://artifacts.apis.io/inspiren/security/inspiren-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inspiren-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/inspiren/terms/inspiren-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/inspiren-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/inspiren/privacy/inspiren-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/inspiren-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/inspiren/eligibility/inspiren-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/inspiren-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/inspiren/ai-preferences/inspiren-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/inspiren-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/inspiren/data-license/inspiren-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/inspiren-data-license.yml
created: '2026-07-17'
description: Inspiren is a healthcare technology company providing an AI-powered ecosystem for senior living communities that combines hardware and software to improve resident safety, care planning, and staff efficiency. Its platform pairs devices such as the AUGi sensor, Sense, Help Button, Resident Pendant, and Staff Beacon with the Inspiren HQ software platform and mobile app to deliver emergency call, real-time fall prevention and safety monitoring, data-driven care insights, and staff workflow coordination. Inspiren reports outcomes including reductions in falls, faster alert response times, and improved occupancy for the communities it serves. This profile was surfaced as a portfolio company of Insight Partners and Scale Venture Partners and added to the API Evangelist network; Inspiren does not publish a public developer program, API documentation, or machine-readable API specifications at this time.
image: https://cdn.prod.website-files.com/690e3d56d60afc04a3e9e2a3/691ccc1f8b3061e034835164_inspiren-og-image.jpg
layout: provider
modified: '2026-07-19'
name: Inspiren
nav: Providers
network: true
overview: 'Inspiren is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Senior Living, Care, and Resident Safety.


  Inspiren''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 11.66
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
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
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
screenshot: https://apis.io/screenshots/inspiren/inspiren-2026-07-25T222552.png
security:
- kind: domain-security
  name: Inspiren Domain Security
  slug: inspiren-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inspiren
tags:
- Company
- Healthcare
- Senior Living
- Care
- Resident Safety
- Fall Prevention
- Remote Monitoring
- Artificial Intelligence
- IoT
- Health Tech
website: https://www.inspiren.com/
---

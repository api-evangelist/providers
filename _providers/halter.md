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
  href: https://artifacts.apis.io/halter/security/halter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/halter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.halterhq.com/
- group: operate
  title: ''
  type: Support
  url: https://help.halter.io
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.halter.io
- group: company
  title: ''
  type: Blog
  url: https://www.halterhq.com/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/halter
- group: start
  title: ''
  type: Login
  url: https://login.halter.io
- group: start
  title: ''
  type: SignUp
  url: https://login.halter.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.halterhq.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.halterhq.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.halter.io
- group: commercial
  href: https://artifacts.apis.io/halter/terms/halter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/halter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/halter/privacy/halter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/halter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/halter/eligibility/halter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/halter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/halter/ai-preferences/halter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/halter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/halter/data-license/halter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/halter-data-license.yml
created: '2026-07-17'
description: Halter is a New Zealand-founded agri-technology company that builds GPS-enabled, solar-powered smart collars for cattle paired with a mobile and web app, letting farmers set and move virtual fences, remotely shift and hold herds, and monitor animal location, behavior, heat and health without physical fencing or manual labor. The platform combines wearable IoT devices (including direct-to-satellite connectivity) with pasture-management and grazing-allocation tools for dairy and beef operations. Halter operates across New Zealand, Australia and the United States and is backed by Bessemer Venture Partners, Bond Capital and DCVC. No public developer API surface has been identified; this profile captures the company identity, web properties and domain-security posture.
image: https://cdn.prod.website-files.com/69026f092a1abaaefeffcb5b/6923af5d2f1d92b0294dfd60_open-graph-nz.png
layout: provider
modified: '2026-07-19'
name: Halter
nav: Providers
network: true
overview: 'Halter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Deep Tech, AgTech, Agriculture, and Livestock.


  Halter''s developer surface includes support, engineering blog, signup flow, and 13 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.47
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
    operational_transparency: 19.0
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/halter/halter-2026-07-25T220554.png
security:
- kind: domain-security
  name: Halter Domain Security
  slug: halter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: halter
tags:
- Company
- Deep Tech
- AgTech
- Agriculture
- Livestock
- Virtual Fencing
- IoT
- Precision Agriculture
- Pasture Management
- Cattle
website: https://www.halterhq.com/
---

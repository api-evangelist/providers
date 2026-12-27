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
api_count: 1
apis:
- description: Developer documentation for Innovid's advertising platform APIs.
  name: Innovid API
  slug: innovid-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/innovid/llms/innovid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/innovid-llms.txt
- group: other
  href: https://artifacts.apis.io/innovid/hosts/innovid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/innovid-hosts.yml
- group: other
  href: https://artifacts.apis.io/innovid/vendors/innovid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/innovid-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.innovid.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.innovid.com/client-setup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.innovid.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.innovid.com/about-us/news
- group: company
  title: ''
  type: Blog
  url: https://www.innovid.com/resources/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.innovid.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Innovid
- group: auth
  href: https://artifacts.apis.io/innovid/security/innovid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innovid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.innovid.com
- group: commercial
  href: https://artifacts.apis.io/innovid/terms/innovid-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/innovid-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/innovid/privacy/innovid-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/innovid-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/innovid/eligibility/innovid-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/innovid-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/innovid/ai-preferences/innovid-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/innovid-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/innovid/data-license/innovid-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/innovid-data-license.yml
coverage:
  checked: '2026-10-13'
  detail: Help Center pages require JavaScript rendering and provide no machine‑readable spec.
  evidence:
  - status: 200
    url: https://help.innovid.com/hc/en-us
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: Innovid provides a global independent omnichannel advertising platform that enables brands to create, deliver, and measure interactive video, display, and connected TV ads across all digital channels. The platform offers tools for ad authoring, dynamic creative optimization, audience management, and comprehensive analytics, helping advertisers achieve personalized, data‑driven campaigns at scale.
image: https://cdn.prod.website-files.com/66f5cdf821fdf09e1ef53a68/67d818f64bfa605e29698345_OPENGRAPH.jpg
layout: provider
modified: '2026-10-13'
name: Innovid
nav: Providers
network: true
overview: 'Innovid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, Marketing, Video, and Software-as-a-Service.


  Innovid''s developer surface includes engineering blog, documentation, and 15 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.12
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 17.1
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
screenshot: https://apis.io/screenshots/innovid/innovid-2026-11-03T133818.png
security:
- kind: domain-security
  name: Innovid Domain Security
  slug: innovid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: innovid
tags:
- Company
- Advertising
- Marketing
- Video
- Software-as-a-Service
website: https://www.innovid.com
---

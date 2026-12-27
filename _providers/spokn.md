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
  url: https://www.spokn.com
- group: company
  title: ''
  type: Blog
  url: https://www.spokn.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spokn.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.getspokn.com
- group: operate
  title: ''
  type: Support
  url: https://www.spokn.com/contact-us
- group: company
  title: ''
  type: About
  url: https://www.spokn.com/about-us
- group: build
  title: ''
  type: Integrations
  url: https://www.spokn.com/integrations
- group: auth
  href: https://artifacts.apis.io/spokn/security/spokn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spokn-domain-security.yml
created: '2026-07-17'
description: Spokn is an AI-powered short-form video creation platform built for internal communications, HR, and learning & development teams. It lets organizations collect selfie, full-screen, or screen-share clips from employees across desktop and mobile, then stitch, trim, caption, translate (15 languages), and brand them into polished employee videos in under 30 minutes without video-editing expertise. Finished videos distribute via intranet, LMS, Microsoft Teams, Slack, email, or MP4 export. Spokn integrates with common HRIS (BambooHR, Workday, Zenefits, ADP, Rippling), SSO (Okta, OneLogin, G Suite), and Slack, but does not currently publish a public developer API, API reference, or developer portal. Backed by 500 Global.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spokn.png
layout: provider
modified: '2026-07-21'
name: Spokn
nav: Providers
network: true
overview: 'Spokn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Internal Communications, Human Resources, and Employee Engagement.


  Spokn''s developer surface includes engineering blog, pricing, signup flow, support, and 4 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.21
      facet: regulatory
      mean: 18.8
      score: 4.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.02
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spokn/spokn-2026-09-02T160540.png
security:
- kind: domain-security
  name: Spokn Domain Security
  slug: spokn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spokn
tags:
- Company
- Video
- Internal Communications
- Human Resources
- Employee Engagement
- Learning and Development
- Artificial Intelligence
- Software-as-a-Service
website: https://www.spokn.com
---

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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://appstorys.com/security
- group: agent
  href: https://artifacts.apis.io/appstorys/llms/appstorys-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appstorys-llms.txt
- group: agent
  href: https://artifacts.apis.io/appstorys/well-known/appstorys-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appstorys-well-known.yml
- group: other
  href: https://artifacts.apis.io/appstorys/hosts/appstorys-hosts.yml
  title: ''
  type: Hosts
  url: hosts/appstorys-hosts.yml
- group: other
  href: https://artifacts.apis.io/appstorys/vendors/appstorys-vendors.yml
  title: ''
  type: Vendors
  url: vendors/appstorys-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://appstorys.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appstorys.com/privacypolicy
- group: company
  title: ''
  type: Blog
  url: https://appstorys.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.appstorys.com/
- group: auth
  href: https://artifacts.apis.io/appstorys/security/appstorys-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/appstorys-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/appstorys/security/appstorys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appstorys-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appstorys.com
- group: other
  href: https://artifacts.apis.io/appstorys/privacy/appstorys-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appstorys-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/appstorys/compliance/appstorys-compliance.yml
  title: ''
  type: Attestations
  url: compliance/appstorys-compliance.yml
coverage:
  checked: 2026-09-25
  detail: Access to OpenAPI spec at https://api.appstorys.com/openapi.json returns HTTP 403, indicating a partner login wall.
  evidence:
  - status: 403
    url: https://api.appstorys.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-09-25'
description: AppStorys is a leading in‑app engagement platform that helps brands increase user stickiness and drive growth through interactive stories, push notifications, email, SMS, and WhatsApp marketing. Founded to empower consumer products and fintech companies, AppStorys powers over 370+ apps worldwide, offering tools such as picture‑in‑picture videos, banners, quizzes, and analytics to boost feature adoption and user engagement. The company has raised $5 million to expand globally and continues to innovate in mobile and web user experiences.
image: https://appstorys.com/og-image.jpg
layout: provider
modified: '2026-09-25'
name: AppStorys
nav: Providers
network: true
overview: 'AppStorys is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, In-App Engagement, Mobile Marketing, User Analytics, and Fintech.


  AppStorys'' developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 15.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.04
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 15.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appstorys/appstorys-2026-10-11T100034.png
security:
- kind: domain-security
  name: AppStorys Domain Security
  slug: appstorys-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: AppStorys Trust Center
  slug: appstorys-trust-center
  summary_line: SOC 2, GDPR
slug: appstorys
tags:
- Company
- In-App Engagement
- Mobile Marketing
- User Analytics
- Fintech
website: https://appstorys.com
---

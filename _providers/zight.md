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
    consent_identity: signal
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://zight.com
- group: start
  title: ''
  type: Login
  url: https://share.zight.com/login
- group: start
  title: ''
  type: SignUp
  url: https://share.zight.com/register
- group: commercial
  title: ''
  type: Pricing
  url: https://zight.com/plans/
- group: company
  title: ''
  type: Blog
  url: https://zight.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.zight.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.zight.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zight.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zight.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zight.com/legal/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://zight.com/integrations/
- group: auth
  title: ''
  type: TrustCenter
  url: https://zight.com/features/trust-security/
- group: auth
  title: ''
  type: Compliance
  url: https://zight.com/features/trust-security/
- group: auth
  title: ''
  type: Security
  url: https://zight.com/features/trust-security/
- group: design
  href: https://artifacts.apis.io/zight/lifecycle/zight-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zight-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/zight/security/zight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zight-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zight/security/zight-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zight-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/zight/terms/zight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zight/privacy/zight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zight/compliance/zight-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zight-compliance.yml
- group: other
  href: https://artifacts.apis.io/zight/eligibility/zight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zight-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zight/data-license/zight-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zight-data-license.yml
created: '2026-07-17'
description: Zight (formerly CloudApp) is a visual communication and asynchronous collaboration platform for capturing and sharing screen recordings, screen captures, screenshots, GIFs, and webcam videos. Teams use Zight to record their screen, annotate images, generate instantly shareable links, and communicate asynchronously across support, sales, engineering, design, and customer-success workflows. The product spans desktop apps (macOS, Windows), browser extensions, mobile apps, and a web sharing surface at share.zight.com, with enterprise features including SSO/SAML, custom branding, analytics, and admin controls. Zight is backed by Bloomberg Beta. This API Evangelist profile tracks Zight's public developer, integration, security, and operational surface; the company currently exposes an integration/partner marketplace and a trust/security program rather than a documented public REST API.
image: https://zight.com/wp-content/uploads/2023/01/zight-logo.png
layout: provider
modified: '2026-07-21'
name: Zight
nav: Providers
network: true
overview: 'Zight is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Screen Recording, Screenshots, Screen Capture, and Video Messaging.


  Zight''s developer surface includes signup flow, pricing, engineering blog, support, and 18 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 21.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 21.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zight/zight-2026-09-02T171737.png
security:
- kind: domain-security
  name: Zight Domain Security
  slug: zight-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Zight Trust Center
  slug: zight-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: zight
tags:
- Company
- Screen Recording
- Screenshots
- Screen Capture
- Video Messaging
- Async Collaboration
- Visual Communication
- Productivity
- Annotation
- GIF
website: https://zight.com
---

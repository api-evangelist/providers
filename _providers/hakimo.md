---
access_model:
  confidence: medium
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/hakimo/plans/hakimo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hakimo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hakimo/rate-limits/hakimo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hakimo-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.hakimo.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.hakimo.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hakimo.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.hakimo.ai/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hakimo-ai
- group: start
  title: ''
  type: Login
  url: https://portal.hakimo.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hakimo
- group: agent
  href: https://artifacts.apis.io/hakimo/llms/hakimo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hakimo-llms.txt
- group: auth
  href: https://artifacts.apis.io/hakimo/security/hakimo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hakimo-domain-security.yml
- group: other
  href: https://artifacts.apis.io/hakimo/privacy/hakimo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hakimo-privacy-policy.yml
coverage:
  checked: '2026-08-22'
  detail: Hakimo's only API is the same-origin backend of its customer portal at https://portal.hakimo.ai/v2/orm/, which answers unauthenticated requests with HTTP 401 {"message":"Invalid token"} behind a dedicated Auth0 tenant — there is no developer portal, no API reference and no /pricing page anywhere on hakimo.ai, so the contract is reachable only by an existing tenant.
  evidence:
  - status: 401
    url: https://portal.hakimo.ai/v2/orm/user/profile
  - status: 522
    url: https://support.hakimo.ai/
  - status: 404
    url: https://www.hakimo.ai/.well-known/api-catalog
  - status: 404
    url: https://www.hakimo.ai/pricing
  reason: customer-only-docs
  state: gated
created: '2026-08-22'
description: 'Hakimo is a Menlo Park, California physical-security software company founded by Stanford AI researchers Sam Joseph and Sagar Honnungar. Its AI platform sits on top of a customer''s existing camera, NVR/VMS and access-control estate and turns it into an autonomous security operations capability: the AI Operator triages alarms and assigns a true-alarm probability, remote guarding and SOC-as-a-Service provide 24/7 monitored response, and forensic search, weapon detection, facial recognition, an insights dashboard and a mobile app round out the product line. Hakimo integrates with roughly forty third-party systems (Genetec, Milestone, Avigilon, LenelS2, Eagle Eye Networks, Axis, ServiceNow, Slack, Microsoft Teams, ONVIF devices) by consuming those vendors'' APIs. As of August 2026 Hakimo publishes no public developer program of its own: there is no developer portal, no API reference, no OpenAPI or other machine-readable contract, and no SDK. Its tenant application API is served
  same-origin from the customer portal and answers unauthenticated requests with HTTP 401.'
image: https://cdn.prod.website-files.com/622f8e0fdb05fd4848ac6e54/67e54813882a3277300d6605_Updated%20OG%20Image%20(1).jpg
layout: provider
modified: '2026-08-22'
name: Hakimo
nav: Providers
network: true
overview: 'Hakimo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Physical Security, Video Surveillance, Access Control, and Artificial Intelligence.


  Hakimo''s developer surface includes engineering blog, support, and 10 more developer resources.'
plans:
- name: Hakimo Plans Pricing
  plan_count: 0
  slug: hakimo-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Hakimo Rate Limits
  slug: hakimo-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 12.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.97
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hakimo/hakimo-2026-09-02T145650.png
security:
- kind: authentication
  name: Hakimo Authentication
  slug: hakimo-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Hakimo Domain Security
  slug: hakimo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hakimo
tags:
- Company
- Physical Security
- Video Surveillance
- Access Control
- Artificial Intelligence
- Computer Vision
- Security Operations
- Remote Guarding
- Alarm Monitoring
- Facility Management
website: https://www.hakimo.ai/
---

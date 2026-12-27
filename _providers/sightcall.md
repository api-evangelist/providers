---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: verified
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
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SightCall's REST API is used by application back ends to request session tokens, manage users and sessions, provision providers and pull reporting. Authentication is by API key in the Authorization he
  name: SightCall REST API
  slug: rest-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/sightcall/rate-limits/sightcall-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sightcall-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://sightcall.com/feed/
- group: auth
  href: https://artifacts.apis.io/sightcall/security/sightcall-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sightcall-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sightcall/security/sightcall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sightcall-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sightcall.com/
- group: operate
  title: ''
  type: Support
  url: https://support.sightcall.com/
- group: company
  title: ''
  type: Blog
  url: https://sightcall.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sightcall
- group: commercial
  title: ''
  type: Pricing
  url: https://sightcall.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://get.sightcall.com/demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sightcall.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sightcall.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sightcall.com/
- group: agent
  href: https://artifacts.apis.io/sightcall/llms/sightcall-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sightcall-llms.txt
- group: build
  href: https://artifacts.apis.io/sightcall/packages/sightcall-packages.yml
  title: ''
  type: Packages
  url: packages/sightcall-packages.yml
- group: build
  href: https://artifacts.apis.io/sightcall/packages/sightcall-packages.yml
  title: ''
  type: SDKs
  url: packages/sightcall-packages.yml
- group: design
  href: https://artifacts.apis.io/sightcall/lifecycle/sightcall-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sightcall-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sightcall/conformance/sightcall-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sightcall-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sightcall/conformance/sightcall-conformance.yml
  title: ''
  type: Compliance
  url: conformance/sightcall-conformance.yml
- group: design
  href: https://artifacts.apis.io/sightcall/conventions/sightcall-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sightcall-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/sightcall/plans/sightcall-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sightcall-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/sightcall/terms/sightcall-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sightcall-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sightcall/privacy/sightcall-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sightcall-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sightcall/eligibility/sightcall-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sightcall-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sightcall/ai-preferences/sightcall-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sightcall-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sightcall/data-license/sightcall-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sightcall-data-license.yml
coverage:
  checked: '2026-08-27'
  detail: SightCall's entire developer surface moved behind the tenant console - every path on docs.sightcall.com now returns HTTP 307 to the admin.sightcall.com login, and SightCall's own llms.txt states the developer portal requires contacting the company for access, so the REST API reference, SDK docs and any spec are unreadable without a customer account.
  evidence:
  - status: 307
    url: https://docs.sightcall.com/gd/rest-api
  - status: 307
    url: https://docs.sightcall.com/gd/how-to/authenticate
  - status: 200
    url: https://sightcall.com/llms.txt
  - status: 403
    url: https://api.sightcall.com/openapi.json
  - status: 404
    url: https://sightcall.com/openapi.json
  - status: 0
    url: https://api.rtccloud.net/v2.0/
  reason: customer-only-docs
  state: gated
created: '2026-08-27'
description: SightCall is a San Francisco headquartered enterprise remote visual support platform. Its VISION product connects experts, technicians and customers over live AR-enhanced WebRTC video so that field service, customer service, insurance and telehealth teams can diagnose and resolve issues without an on-site visit. The platform layers computer vision (defect detection, parts recognition, OCR of serial numbers, gauges and meter readings), AI session insights, and Xpert Knowledge, which turns recorded sessions into structured step-by-step tutorials. SightCall ships iOS, Android and Web client SDKs plus a REST API for session management, user provisioning, reporting and workflow integration, and is embedded into Salesforce Service Cloud, Microsoft Dynamics 365, ServiceNow, SAP, Zendesk, Genesys, Five9, NICE and Guidewire. The developer portal carrying the REST API reference and SDK documentation is not public - SightCall directs developers to contact the company for access.
image: https://sightcall.com/wp-content/uploads/SightCall.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sightcall.com over HTTP.
  name: SightCall MCP Server
  slug: sightcall
modified: '2026-10-06'
name: SightCall
nav: Providers
network: true
overview: 'SightCall is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, WebRTC, Remote Support, and Field Service Management.


  SightCall''s developer surface includes support, engineering blog, pricing, signup flow, and 22 more developer resources.'
plans:
- name: SightCall Plans Pricing
  plan_count: 0
  slug: sightcall-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: SightCall Rate Limits
  slug: sightcall-rate-limits
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.88
      facet: regulatory
      mean: 16.6
      score: 22.5
      weight: 0.15
    base: 26.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.81
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 27.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: cpra
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sightcall/sightcall-2026-09-02T155421.png
security:
- kind: authentication
  name: SightCall Authentication
  slug: sightcall-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: SightCall Domain Security
  slug: sightcall-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: SightCall Trust Center
  slug: sightcall-trust-center
  summary_line: SOC 2, HIPAA, GDPR, CSA STAR
slug: sightcall
tags:
- Company
- Video
- WebRTC
- Remote Support
- Field Service Management
- Augmented Reality
- Computer Vision
- Customer Service
- Insurance
- Telehealth
- Communications
website: https://sightcall.com/
---

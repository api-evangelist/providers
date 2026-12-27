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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Autofleet''s public REST API and webhook surface for its fleet and mobility optimization platform — vehicles, drivers, tasks, rides, bookings, routes and dispatch — marketed on the integration page as '
  name: Autofleet Platform API
  slug: platform
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://autofleet.io
- group: company
  title: ''
  type: Blog
  url: https://autofleet.io/resources
- group: operate
  title: ''
  type: Support
  url: https://autofleet.io/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autofleet.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autofleet.io/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Autofleet
- group: agent
  href: https://artifacts.apis.io/autofleet/llms/autofleet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autofleet-llms.txt
- group: build
  href: https://artifacts.apis.io/autofleet/packages/autofleet-packages.yml
  title: ''
  type: Packages
  url: packages/autofleet-packages.yml
- group: other
  href: https://artifacts.apis.io/autofleet/well-known/autofleet-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/autofleet-robots.txt
- group: design
  href: https://artifacts.apis.io/autofleet/conformance/autofleet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autofleet-conformance.yml
- group: auth
  href: https://artifacts.apis.io/autofleet/conformance/autofleet-conformance.yml
  title: ''
  type: Compliance
  url: conformance/autofleet-conformance.yml
- group: auth
  href: https://artifacts.apis.io/autofleet/security/autofleet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autofleet-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/autofleet/terms/autofleet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autofleet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autofleet/privacy/autofleet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autofleet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autofleet/eligibility/autofleet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autofleet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/autofleet/ai-preferences/autofleet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/autofleet-ai-preferences.yml
coverage:
  checked: '2026-08-06'
  detail: Autofleet's entire ReadMe developer hub at docs.autofleet.io is password-protected — every path, including /openapi.json, /llms.txt and /sitemap.xml, 302s to /password?redirect=<path> — so although the API gateway at api.autofleet.io is live and the company markets a "public API and webhooks", no endpoint, spec, auth or error reference can be read without a customer password.
  evidence:
  - status: 302
    url: https://docs.autofleet.io/
  - status: 302
    url: https://docs.autofleet.io/openapi.json
  - status: 200
    url: https://docs.autofleet.io/password?redirect=/
  - status: 200
    url: https://api.autofleet.io/
  - status: 404
    url: https://api.autofleet.io/openapi.json
  - status: 200
    url: https://autofleet.io/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-06'
description: 'Autofleet is a fleet and mobility optimization platform founded in 2018 in Tel Aviv by Kobi Eisenberg and Dor Shay, and since 2024 an independently operated, wholly owned subsidiary of Element Fleet Management Corp. (TSX: EFN). Its AI-driven software plans, dispatches, routes and simulates vehicle-based operations across postal and parcel delivery, last-mile logistics, rental and car sharing, corporate motor pools, microtransit, NEMT and school transport, taxi and rideshare, field service, and autonomous mobility, in more than 20 countries. The platform is sold as an integration hub — Autofleet markets a public API and webhooks for connecting telematics, GPS, keyless access, maintenance, booking, dispatch, CRM and ERP systems — and adds Nova, a fleet-specific generative AI layer for natural-language operational questions. The API gateway is live at api.autofleet.io, but the developer reference at docs.autofleet.io is a password-protected ReadMe hub, so no machine-readable contract
  is publicly retrievable.'
image: https://cdn.prod.website-files.com/62efd8600e99ef30950239a5/630cd578c9f8724a3a154de4_Social_Share_Image%20(1).png
layout: provider
modified: '2026-08-06'
name: Autofleet
nav: Providers
network: true
overview: 'Autofleet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fleet Management, Mobility, Transportation, Logistics, and Route Optimization.


  Autofleet''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 18.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.29
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 19.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autofleet/autofleet-2026-08-07T161953.png
security:
- kind: domain-security
  name: Autofleet Domain Security
  slug: autofleet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: autofleet
tags:
- Fleet Management
- Mobility
- Transportation
- Logistics
- Route Optimization
- Dispatch
- Last Mile Delivery
- Car Sharing
- Telematics
- Artificial Intelligence
website: https://autofleet.io
---

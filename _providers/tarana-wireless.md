---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://portal.tcs.taranawireless.com/northbound
  baseurl_source: declared
  description: 'The TCS northbound REST API is how operators wire the Tarana Cloud Suite into their own OSS/BSS: device inventory, network topology discovery and geo-mapping, subscriber provisioning, billing integrat'
  name: Tarana Cloud Suite (TCS) Northbound API
  slug: tarana-cloud-suite-tcs-northbound-api
artifact_total: 10
asyncapis:
- description: DERIVED, NOT PUBLISHED BY TARANA. Tarana Wireless publishes no AsyncAPI document. This document is a faithful AsyncAPI 3.0.0 rendering of the TCS alert-notification webhook contract that Tarana does p
  name: Tarana Cloud Suite — Alert Notification Webhooks
  slug: tarana-wireless-alerts-asyncapi
- description: ''
  name: Tarana Wireless Webhooks
  slug: tarana-wireless-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://taranawireless.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://taranawireless.com/feed/
- group: auth
  href: https://artifacts.apis.io/tarana-wireless/security/tarana-wireless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tarana-wireless-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.taranawireless.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.tcs.taranawireless.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.taranawireless.com/s/topic/0TO8X00000114nQWAQ/tarana-cloud-suite
- group: docs
  title: ''
  type: APIReference
  url: https://portal.tcs.taranawireless.com/northbound/swagger-ui.html
- group: operate
  title: ''
  type: Support
  url: https://support.taranawireless.com/s/
- group: start
  title: ''
  type: Login
  url: https://portal.tcs.taranawireless.com/
- group: company
  title: ''
  type: Blog
  url: https://www.taranawireless.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.taranawireless.com/feed/
- group: company
  title: ''
  type: News
  url: https://www.taranawireless.com/news/
- group: operate
  title: ''
  type: FAQ
  url: https://www.taranawireless.com/faqs/
- group: learn
  title: ''
  type: Training
  url: https://www.taranawireless.com/training/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.taranawireless.com/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TaranaWireless
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taranawireless.com/legal/#tcs-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taranawireless.com/legal/#privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.taranawireless.com/
- group: design
  href: https://artifacts.apis.io/tarana-wireless/lifecycle/tarana-wireless-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tarana-wireless-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tarana-wireless/changelog/tarana-wireless-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tarana-wireless-changelog.yml
- group: agent
  href: https://artifacts.apis.io/tarana-wireless/well-known/tarana-wireless-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tarana-wireless-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tarana-wireless/well-known/tarana-wireless-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tarana-wireless-security.txt
- group: auth
  href: https://artifacts.apis.io/tarana-wireless/security/tarana-wireless-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tarana-wireless-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tarana-wireless/security/tarana-wireless-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tarana-wireless-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tarana-wireless/authentication/tarana-wireless-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tarana-wireless-authentication.yml
- group: design
  href: https://artifacts.apis.io/tarana-wireless/conventions/tarana-wireless-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tarana-wireless-conventions.yml
- group: design
  href: https://artifacts.apis.io/tarana-wireless/errors/tarana-wireless-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tarana-wireless-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tarana-wireless/conformance/tarana-wireless-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tarana-wireless-conformance.yml
- group: design
  href: https://artifacts.apis.io/tarana-wireless/asyncapi/tarana-wireless-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tarana-wireless-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/tarana-wireless/asyncapi/tarana-wireless-alerts-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/tarana-wireless-alerts-asyncapi.yml
- group: operate
  href: https://artifacts.apis.io/tarana-wireless/rate-limits/tarana-wireless-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tarana-wireless-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tarana-wireless/plans/tarana-wireless-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tarana-wireless-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tarana-wireless/llms/tarana-wireless-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tarana-wireless-llms.txt
- group: commercial
  href: https://artifacts.apis.io/tarana-wireless/terms/tarana-wireless-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tarana-wireless-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tarana-wireless/privacy/tarana-wireless-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tarana-wireless-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tarana-wireless/eligibility/tarana-wireless-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tarana-wireless-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tarana-wireless/data-license/tarana-wireless-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tarana-wireless-data-license.yml
created: '2026-08-29'
description: 'Tarana Wireless is a Milpitas, California broadband equipment company and the creator of next-generation fixed wireless access (ngFWA), a physical-layer approach that uses distributed multi-user MIMO and interference cancellation to deliver fiber-class performance over 3 GHz CBRS, 5 GHz and 6 GHz spectrum in non-line-of-sight conditions. Its G1 platform pairs base nodes and remote nodes with the Tarana Cloud Suite (TCS), a multi-tenant SaaS that operators use to plan, install, provision, monitor and troubleshoot their radio networks. TCS is the company''s software and API surface: it exposes a REST northbound API for device inventory, network topology and geo-mapping, subscriber provisioning and billing integration into operator OSS/BSS systems, a configurable webhook and alert notification channel, CBRS SAS and 6 GHz AFC domain-proxy integrations, and dial-out streaming telemetry from the radios. The northbound API reference is published as a Swagger UI inside the operator
  portal and requires an authenticated TCS tenant, so the machine-readable contract is not publicly retrievable.'
finops:
- has_sources: true
  method: derived
  name: Tarana Wireless Finops
  primary_unit: ''
  service_category: ''
  slug: tarana-wireless-finops
  template: true
image: https://taranawireless.com/wp-content/uploads/2022/03/Tarana-Logo-Horizontal-no-Tagline-White.svg
layout: provider
modified: '2026-10-06'
name: Tarana Wireless
nav: Providers
network: true
overview: 'Tarana Wireless is listed with 1 API on the [APIs.io](https://apis.io/) network: Tarana Cloud Suite (TCS) Northbound API. Tagged areas include Company, Networking, Telecommunications, Fixed Wireless Access, and Broadband.


  The Tarana Wireless catalog on APIs.io includes 2 event-driven AsyncAPI specifications.


  Tarana Wireless'' developer surface includes engineering blog, documentation, API reference, support, product news, FAQ, training material, and 31 more developer resources.'
plans:
- name: Tarana Wireless Plans Pricing
  plan_count: 0
  slug: tarana-wireless-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Tarana Wireless Rate Limits
  slug: tarana-wireless-rate-limits
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 20.4
      score: 26.5
      weight: 0.15
    base: 43.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.19
  coverage:
    artifact_dirs: 26
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 44.8
    developer_ergonomics: 33.7
    discoverability: 85.7
    operational_transparency: 50.0
  previous_composite: 44.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tarana-wireless/tarana-wireless-2026-09-02T162538.png
security:
- kind: authentication
  name: Tarana Wireless Authentication
  slug: tarana-wireless-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Tarana Wireless Domain Security
  slug: tarana-wireless-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tarana Wireless Vulnerability Disclosure
  slug: tarana-wireless-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Tarana Wireless Trust Center
  slug: tarana-wireless-trust-center
  summary_line: trust center published
slug: tarana-wireless
tags:
- Company
- Networking
- Telecommunications
- Fixed Wireless Access
- Broadband
- Wireless
- Network Management
- Internet Service Providers
- CBRS
- Spectrum
- Telemetry
- Hardware
website: https://www.taranawireless.com/
---

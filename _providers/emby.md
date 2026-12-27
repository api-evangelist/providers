---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/emby/vendors/emby-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emby-vendors.yml
- group: auth
  href: https://artifacts.apis.io/emby/authentication/emby-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emby-authentication.yml
- group: other
  href: https://artifacts.apis.io/emby/hosts/emby-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emby-hosts.yml
- group: build
  title: ''
  type: SDKs
  url: https://emby.media/community/index.php?/tags/forums/libraries/
- group: start
  title: ''
  type: Login
  url: https://emby.media/community/index.php?/tags/forums/login/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.emby.media/
- group: company
  title: ''
  type: Blog
  url: https://emby.media/community/index.php?/blog/1/entry-317-7illusionss-emby-app-updated-for-windows-10-uwp/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.emby.media/reference/index.html
- group: auth
  href: https://artifacts.apis.io/emby/security/emby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emby-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emby.media/
- group: docs
  title: ''
  type: Documentation
  url: https://emby.media/support/index.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://emby.media/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://emby.media/privacy.html
- group: commercial
  href: https://artifacts.apis.io/emby/terms/emby-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/emby-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/emby/privacy/emby-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/emby-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/emby/eligibility/emby-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/emby-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/emby/data-license/emby-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/emby-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: Emby provides no public API documentation or OpenAPI spec.
  evidence:
  - status: 404
    url: https://emby.media/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: Emby provides a media server platform that allows users to organize, stream, and share personal video, music, and photo collections across a wide range of devices. It offers a customizable interface, supports live TV and DVR functionality, and integrates with various third‑party services. Emby is available for Windows, macOS, Linux, and NAS devices, with client apps for mobile, smart TVs, and streaming devices.
layout: provider
modified: '2026-10-28'
name: Emby
nav: Providers
network: true
overview: 'Emby is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Media Server, Personal Media, Streaming, Video Library, and Music Library.


  Emby''s developer surface includes authentication, engineering blog, API reference, documentation, and 13 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 18.4
      score: 14.1
      weight: 0.15
    base: 21.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.2
  coverage:
    artifact_dirs: 15
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 21.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/emby/emby-2026-11-03T131449.png
security:
- kind: authentication
  name: Emby Authentication
  slug: emby-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Emby Domain Security
  slug: emby-domain-security
  summary_line: TLSv1.3 · DMARC
slug: emby
tags:
- Media Server
- Personal Media
- Streaming
- Video Library
- Music Library
- Live TV
website: https://emby.media/
---

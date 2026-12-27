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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Client SDKs for iOS, React Native and Android that connect mobile apps to the SideKit backend for version gating, analytics signals, feature flags, remote config, feedback and end-user sign-in. SideKi
  name: SideKit SDK
  slug: sidekit-sdk
artifact_total: 5
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.appsidekit.com\
- group: operate
  href: https://artifacts.apis.io/sidekit/changelog/sidekit-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sidekit-changelog.yml
- group: auth
  href: https://artifacts.apis.io/sidekit/authentication/sidekit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sidekit-authentication.yml
- group: agent
  href: https://artifacts.apis.io/sidekit/llms/sidekit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sidekit-llms.txt
- group: agent
  href: https://artifacts.apis.io/sidekit/well-known/sidekit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sidekit-well-known.yml
- group: other
  href: https://artifacts.apis.io/sidekit/hosts/sidekit-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sidekit-hosts.yml
- group: other
  href: https://artifacts.apis.io/sidekit/vendors/sidekit-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sidekit-vendors.yml
- group: build
  href: https://artifacts.apis.io/sidekit/packages/sidekit-packages.yml
  title: ''
  type: SDKs
  url: packages/sidekit-packages.yml
- group: build
  href: https://artifacts.apis.io/sidekit/packages/sidekit-packages.yml
  title: ''
  type: Packages
  url: packages/sidekit-packages.yml
- group: auth
  href: https://artifacts.apis.io/sidekit/security/sidekit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sidekit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://appsidekit.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.appsidekit.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.appsidekit.com/ios/getting-started/add-an-app-to-sidekit
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appsidekit
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://appsidekit.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://appsidekit.com/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://appsidekit.com/privacy
created: '2026-12-23'
description: 'SideKit Inc. is a Y Combinator-backed app studio founded by University of Waterloo graduates Ethan Pronev and Ashish Selvaraj, makers of the Island screen-time app. It publishes the SideKit SDK, the toolkit behind its own apps, for iOS (SwiftUI and UIKit), React Native and Android: remote version management (minimum versions, blocking versions, custom update gates), analytics signals, feature flags, remote config, in-app feedback collection and an alpha end-user authentication feature, all configured from the SideKit dashboard with a per-app API key.'
image: https://appsidekit.com/sidekit-mark.png
layout: provider
modified: '2026-12-23'
name: SideKit
nav: Providers
network: true
overview: 'SideKit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, SDK, Feature Flags, and Analytics.


  SideKit''s developer surface includes changelog, authentication, documentation, getting-started guide, and 13 more developer resources.'
plans:
- name: SideKit Plans Pricing
  plan_count: 0
  slug: sidekit-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: SideKit Rate Limits
  slug: sidekit-rate-limits
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 22.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.36
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SideKit Authentication
  slug: sidekit-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SideKit Domain Security
  slug: sidekit-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sidekit
tags:
- Company
- Mobile
- SDK
- Feature Flags
- Analytics
- Remote Config
- Version Management
- iOS
- React Native
- Android
website: https://appsidekit.com
---

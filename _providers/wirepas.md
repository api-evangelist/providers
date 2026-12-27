---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Protocol Buffers message API between a Wirepas gateway and Wirepas backends (configuration, data, OTAP and generic messages, package wirepas.proto.gateway_api), exchanged over MQTT on a broker the dep
  name: Wirepas Gateway to Backend API
  slug: gateway-to-backend-api
- description: Protocol Buffers message definitions (package com.wirepas.proto.wnt) for the Wirepas Network Tool backend service API - commons, messages, OTAP, positioning and remote API - published by Wirepas in it
  name: Wirepas Network Tool (WNT) API
  slug: network-tool-api
- description: gRPC API of the Wirepas Positioning Engine (package wirepas.wpe), whose flow_manager service exposes configure, fetch, locate (streaming mesh data in, located nodes out), observe, subscribe, status, s
  name: Wirepas Positioning Engine (WPE) API
  slug: positioning-engine-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/wirepas/changelog/wirepas-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wirepas-changelog.yml
- group: design
  href: https://artifacts.apis.io/wirepas/conventions/wirepas-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wirepas-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wirepas/authentication/wirepas-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wirepas-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.wirepas.com/support/solutions/articles/77000598761-wirepas-product-lifecycle-policy
- group: design
  href: https://artifacts.apis.io/wirepas/lifecycle/wirepas-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wirepas-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wirepas/errors/wirepas-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/wirepas-error-codes.yml
- group: design
  href: https://artifacts.apis.io/wirepas/conformance/wirepas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wirepas-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wirepas/llms/wirepas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wirepas-llms.txt
- group: other
  href: https://artifacts.apis.io/wirepas/hosts/wirepas-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wirepas-hosts.yml
- group: build
  href: https://artifacts.apis.io/wirepas/integrations/wirepas-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wirepas-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wirepas/vendors/wirepas-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wirepas-vendors.yml
- group: build
  href: https://artifacts.apis.io/wirepas/packages/wirepas-packages.yml
  title: ''
  type: SDKs
  url: packages/wirepas-packages.yml
- group: build
  href: https://artifacts.apis.io/wirepas/packages/wirepas-packages.yml
  title: ''
  type: Packages
  url: packages/wirepas-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://wirepas.com/news/capital-adopts-wirepas-certified/
- group: auth
  href: https://artifacts.apis.io/wirepas/security/wirepas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wirepas-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wirepas.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.wirepas.com/support/home
- group: docs
  title: ''
  type: Documentation
  url: https://developer.wirepas.com/support/solutions
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.wirepas.com/support/solutions/articles/77000495879-getting-started-with-wirepas-developer-portal-tools
- group: operate
  title: ''
  type: Support
  url: https://wirepas.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://wirepas.com/all-resources/all-blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wirepas
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wirepas.com/privacy-policy/
- group: commercial
  title: ''
  type: License
  url: https://wirepas.com/license/
- group: operate
  title: ''
  type: FAQ
  url: https://wirepas.com/faq/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/wirepas
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wirepas/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/wirepas
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/wirepas
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://developer.wirepas.com/mcp
  - status: 200
    url: https://wirepas.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Wirepas provides a standards-based, ultra-reliable wireless mesh connectivity platform for infrastructure-grade IoT. The Wirepas Platform (Wirepas Mesh on 2.4 GHz and the DECT NR+ / NR-5G based mesh) connects large-scale deployments such as smart electricity metering, smart street lighting, asset tracking, condition monitoring and building sensing without vendor lock-in. Developers work with it through the Wirepas Developer Portal knowledge base, release notes and open-source gateway and backend tooling published on GitHub.
image: https://wirepas.gatsby.qte.nu/wp-content/uploads/2024/08/Wirepas_cream.png
layout: provider
modified: '2026-12-25'
name: Wirepas
nav: Providers
network: true
overview: 'Wirepas is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Mesh Networking, Wireless Connectivity, and Smart Metering.


  Wirepas'' developer surface includes changelog, authentication, documentation, getting-started guide, support, engineering blog, FAQ, and 22 more developer resources.'
plans:
- name: Wirepas Plans Pricing
  plan_count: 0
  slug: wirepas-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Wirepas Rate Limits
  slug: wirepas-rate-limits
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 13.2
      score: 14.5
      weight: 0.15
    base: 32.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.94
  coverage:
    artifact_dirs: 18
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 55.8
    discoverability: 71.4
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wirepas Authentication
  slug: wirepas-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wirepas Domain Security
  slug: wirepas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wirepas
tags:
- Company
- IoT
- Mesh Networking
- Wireless Connectivity
- Smart Metering
- Asset Tracking
- DECT NR+
website: https://wirepas.com/
---

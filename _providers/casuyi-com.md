---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: false
    cli: false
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
  score: 11.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Casuyi provides a suite of lightweight, privacy‑first mobile applications designed for everyday life.
  name: Casuyi Apps
  slug: casuyi-apps
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/casuyi-com/mcp/casuyi-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/casuyi-com-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/casuyi-com/hosts/casuyi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/casuyi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/casuyi-com/vendors/casuyi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/casuyi-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/casuyi-com/security/casuyi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/casuyi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://casuyi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://casuyi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://casuyi.com/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://casuyi.com/developer
- group: company
  title: ''
  type: Blog
  url: https://casuyi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://casuyi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://casuyi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://casuyi.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://casuyi.com/support
- group: build
  title: ''
  type: Postman
  url: https://casuyi.com/postman
- group: commercial
  href: https://artifacts.apis.io/casuyi-com/terms/casuyi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/casuyi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/casuyi-com/privacy/casuyi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/casuyi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/casuyi-com/eligibility/casuyi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/casuyi-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/casuyi-com/data-license/casuyi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/casuyi-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: The public documentation pages (e.g., https://casuyi.com/docs) contain no machine‑readable OpenAPI, GraphQL, AsyncAPI, or other contract.
  evidence:
  - status: 200
    url: https://casuyi.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Casuyi provides a suite of lightweight, privacy‑first mobile applications designed for everyday life, including protein tracking, QR discount code scanning, bill and payment management, price history lookup, package pickup coordination, AI‑generated complaint drafting, and subscription tracking. All apps operate offline, require no user account, and prioritize user privacy.
image: https://casuyi.com/og-image.png
layout: provider
modified: '2026-10-29'
name: casuyi-com
nav: Providers
network: true
overview: 'casuyi-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile App, Privacy, Productivity, and Health.


  casuyi-com''s developer surface includes documentation, API reference, engineering blog, pricing, support, and 13 more developer resources.'
plans:
- name: casuyi-com Plans Pricing
  plan_count: 0
  slug: casuyi-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: casuyi-com Rate Limits
  slug: casuyi-com-rate-limits
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.75
  coverage:
    artifact_dirs: 26
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/casuyi-com/casuyi-com-2026-11-03T123502.png
security:
- kind: authentication
  name: casuyi-com Authentication
  slug: casuyi-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: casuyi-com Domain Security
  slug: casuyi-com-domain-security
  summary_line: TLSv1.3
slug: casuyi-com
tags:
- Company
- Mobile App
- Privacy
- Productivity
- Health
- Finance
website: https://casuyi.com/
---

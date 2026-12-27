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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ionix provides a developer portal but no public machine‑readable API contract was discovered.
  name: Ionix API
  slug: ionix-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/ionix/llms/ionix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ionix-llms.txt
- group: agent
  href: https://artifacts.apis.io/ionix/well-known/ionix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ionix-well-known.yml
- group: other
  href: https://artifacts.apis.io/ionix/hosts/ionix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ionix-hosts.yml
- group: other
  href: https://artifacts.apis.io/ionix/vendors/ionix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ionix-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ionix.io/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ionix.io/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.ionix.io/news-and-events/news/ionix-exposure-validation-in-cso/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ionix.io/guides/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.ionix.io/
- group: company
  title: ''
  type: Blog
  url: https://www.ionix.io/blog/
- group: auth
  href: https://artifacts.apis.io/ionix/security/ionix-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ionix-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ionix/security/ionix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ionix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ionix.io/
coverage:
  checked: '2026-12-04'
  detail: Portal site renders a SPA with no accessible OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://portal.ionix.io/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: IONIX provides a platform that discovers, validates, prioritizes and remediates external attack surface exposures for large enterprises. Its solutions include continuous threat exposure management, attack surface management, cloud attack surface validation, WAF posture management and subsidiary risk control. The service automates active protection and rapid zero‑day response to reduce risk and streamline security operations.
image: https://ionix-497860167.imgix.net/wp-content/uploads/2023/12/company-FI.jpg?auto=format%2Ccompress&ixlib=php-3.3.1
layout: provider
modified: '2026-12-04'
name: Ionix
nav: Providers
network: true
overview: 'Ionix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Attack Surface Management, Threat Exposure Management, Cloud Security, WAF Posture Management, and Risk Mitigation.


  Ionix''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 15.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ionix/ionix-2026-12-08T221148.png
security:
- kind: domain-security
  name: Ionix Domain Security
  slug: ionix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ionix Vulnerability Disclosure
  slug: ionix-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ionix
tags:
- Attack Surface Management
- Threat Exposure Management
- Cloud Security
- WAF Posture Management
- Risk Mitigation
- Enterprise Security
website: https://www.ionix.io/
---

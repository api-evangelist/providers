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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'PikaPods API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-10-26); not the provider''s own document.'
  name: PikaPods API
  slug: pikapods-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/pikapods/rules/pikapods-rules.yml
  title: ''
  type: Spectral
  url: rules/pikapods-rules.yml
- group: design
  href: https://artifacts.apis.io/pikapods/vocabulary/pikapods-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pikapods-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/pikapods/security/pikapods-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pikapods-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/pikapods/conformance/pikapods-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pikapods-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pikapods/well-known/pikapods-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pikapods-security.txt
- group: agent
  href: https://artifacts.apis.io/pikapods/well-known/pikapods-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pikapods-well-known.yml
- group: other
  href: https://artifacts.apis.io/pikapods/hosts/pikapods-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pikapods-hosts.yml
- group: other
  href: https://artifacts.apis.io/pikapods/vendors/pikapods-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pikapods-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pikapods.com/tos
- group: start
  title: ''
  type: SignUp
  url: https://www.pikapods.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pikapods.com/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pikapods.com/manage/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pikapods.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pikapods
- group: auth
  href: https://artifacts.apis.io/pikapods/security/pikapods-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pikapods-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pikapods/security/pikapods-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pikapods-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pikapods.com/
- group: commercial
  href: https://artifacts.apis.io/pikapods/terms/pikapods-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pikapods-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pikapods/privacy/pikapods-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pikapods-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pikapods/eligibility/pikapods-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pikapods-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pikapods/data-license/pikapods-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pikapods-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: Documentation is served as HTML pages without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.pikapods.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: PikaPods provides a platform for managing and distributing smart pet accessories, focusing on IoT-enabled pet care solutions. The company offers APIs for device provisioning, real-time telemetry, and integration with third‑party services such as payment processors and analytics platforms. Their services aim to simplify pet owners’ interaction with smart devices, enabling automated feeding, health monitoring, and activity tracking through a unified developer experience.
image: https://www.pikapods.com/static/og_image-v2.jpg
layout: provider
modified: '2026-10-26'
name: PikaPods
nav: Providers
network: true
overview: 'PikaPods is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IoT, Pet Tech, Smart Devices, and API Platform.


  The PikaPods catalog on APIs.io includes 1 Spectral governance ruleset.


  PikaPods'' developer surface includes signup flow, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: PikaPods API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: pikapods-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 26.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.77
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 20.9
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pikapods/pikapods-2026-11-03T141212.png
security:
- kind: domain-security
  name: PikaPods Domain Security
  slug: pikapods-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PikaPods Vulnerability Disclosure
  slug: pikapods-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pikapods
tags:
- Company
- IoT
- Pet Tech
- Smart Devices
- API Platform
website: https://www.pikapods.com/
---

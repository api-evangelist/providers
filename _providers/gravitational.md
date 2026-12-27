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
    cli: quarter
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
    operation_distinctiveness: distinct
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
  score: 21.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Gravitational API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-03); not the provider's own document.
  name: Gravitational API
  slug: gravitational-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/gravitational/rules/gravitational-rules.yml
  title: ''
  type: Spectral
  url: rules/gravitational-rules.yml
- group: design
  href: https://artifacts.apis.io/gravitational/vocabulary/gravitational-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gravitational-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/gravitational/cli/gravitational-cli.yml
  title: ''
  type: CLI
  url: cli/gravitational-cli.yml
- group: operate
  href: https://artifacts.apis.io/gravitational/changelog/gravitational-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gravitational-changelog.yml
- group: auth
  href: https://artifacts.apis.io/gravitational/authentication/gravitational-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gravitational-authentication.yml
- group: design
  href: https://artifacts.apis.io/gravitational/conformance/gravitational-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gravitational-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gravitational/llms/gravitational-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gravitational-llms.txt
- group: auth
  href: https://artifacts.apis.io/gravitational/well-known/gravitational-website-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gravitational-website-security.txt
- group: auth
  href: https://artifacts.apis.io/gravitational/well-known/gravitational-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gravitational-security.txt
- group: agent
  href: https://artifacts.apis.io/gravitational/well-known/gravitational-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gravitational-well-known.yml
- group: other
  href: https://artifacts.apis.io/gravitational/hosts/gravitational-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gravitational-hosts.yml
- group: other
  href: https://artifacts.apis.io/gravitational/vendors/gravitational-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gravitational-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goteleport.com/legal/tos/
- group: operate
  title: ''
  type: Support
  url: https://goteleport.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.goteleport.com/
- group: start
  title: ''
  type: SignUp
  url: https://goteleport.com/signup/
- group: auth
  title: ''
  type: Security
  url: https://goteleport.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goteleport.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://goteleport.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://goteleport.com/about/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://goteleport.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://goteleport.com/docs/reference/architecture/authentication/
- group: start
  title: ''
  type: GettingStarted
  url: https://goteleport.com/docs/tags/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.goteleport.com/
- group: auth
  href: https://artifacts.apis.io/gravitational/security/gravitational-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gravitational-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gravitational/security/gravitational-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gravitational-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gravitational/security/gravitational-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gravitational-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goteleport.com
coverage:
  checked: '2026-12-03'
  detail: Documentation is served as HTML pages rendered by JavaScript, with no machine‑readable OpenAPI or markdown spec available.
  evidence:
  - status: 200
    url: https://goteleport.com/docs/reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Gravitational Inc. provides a unified identity platform that secures access to classic and AI-driven infrastructure. Their Teleport product offers zero‑trust access, privileged access management, machine and workload identity, and an AI‑enabled identity framework. The company focuses on secure authentication, authorization, and compliance for cloud, on‑prem, and hybrid environments, serving enterprises worldwide.
image: https://goteleport.com/static/og-image.png
layout: provider
modified: '2026-12-02'
name: Gravitational
nav: Providers
network: true
overview: 'Gravitational is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity, Security, Zero Trust, and Artificial Intelligence.


  The Gravitational catalog on APIs.io includes 1 Spectral governance ruleset.


  Gravitational''s developer surface includes CLI, changelog, authentication, support, signup flow, pricing, engineering blog, and 21 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Gravitational API Rules
  rule_count: 23
  severity_counts:
    error: 20
    hint: 0
    info: 2
    warn: 1
  slug: gravitational-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    base: 39.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.13
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 10.1
    developer_ergonomics: 55.8
    discoverability: 76.8
    operational_transparency: 38.1
  previous_composite: 42.1
  provenance:
    conformance: first-party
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
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gravitational/gravitational-2026-12-08T213142.png
security:
- kind: authentication
  name: Gravitational Authentication
  slug: gravitational-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gravitational Domain Security
  slug: gravitational-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gravitational Vulnerability Disclosure
  slug: gravitational-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Gravitational Trust Center
  slug: gravitational-trust-center
  summary_line: trust center published
slug: gravitational
tags:
- Company
- Identity
- Security
- Zero Trust
- Artificial Intelligence
website: https://goteleport.com
---

---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/pinappai-com/plans/pinappai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pinappai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pinappai-com/conventions/pinappai-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pinappai-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pinappai.com/security/
- group: auth
  href: https://artifacts.apis.io/pinappai-com/authentication/pinappai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pinappai-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pinappai-com/conformance/pinappai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pinappai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pinappai-com/llms/pinappai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pinappai-com-llms.txt
- group: other
  href: https://artifacts.apis.io/pinappai-com/hosts/pinappai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pinappai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pinappai-com/vendors/pinappai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pinappai-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://pinappai.com/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://pinappai.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://pinappai.com/docs/getting-started/
- group: auth
  href: https://artifacts.apis.io/pinappai-com/security/pinappai-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pinappai-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pinappai-com/security/pinappai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pinappai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pinappai-com/security/pinappai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pinappai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pinappai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pinappai.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://pinappai.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://pinappai.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pinappai.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pinappai.com/privacy/
coverage:
  checked: '2026-11-21'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://pinappai.com/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: PinAppAI provides a visual change‑request layer for AI‑built websites, enabling users to pin specific UI elements and submit precise change requests that are turned into code modifications by an AI coding agent. The platform offers a browser extension, a macOS desktop app, and an embeddable widget for reviewers and developers to collaborate on site improvements without manual screenshots or ambiguous tickets. Founded in Istanbul, PinAppAI aims to streamline front‑end iteration for AI‑generated sites, integrating with popular AI tools and CI pipelines.
image: https://pinappai.com/og/home.png
layout: provider
modified: '2026-11-21'
name: PinAppAI
nav: Providers
network: true
overview: 'PinAppAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Visual-Change-Requests, Web Development, Collaboration, and Istanbul.


  PinAppAI''s developer surface includes authentication, changelog, getting-started guide, documentation, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: PinAppAI Plans Pricing
  plan_count: 3
  slug: pinappai-com-plans-pricing
random_paper: 14
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 30.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.26
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PinAppAI Authentication
  slug: pinappai-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PinAppAI Domain Security
  slug: pinappai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PinAppAI Vulnerability Disclosure
  slug: pinappai-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: PinAppAI Trust Center
  slug: pinappai-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: pinappai-com
tags:
- Artificial Intelligence
- Visual-Change-Requests
- Web Development
- Collaboration
- Istanbul
website: https://pinappai.com/
---

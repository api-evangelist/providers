---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remnus provides API access as described in its documentation. No machine‑readable contract was found; the documentation is rendered via JavaScript and thus unreadable to automated tools.
  name: Remnus API
  slug: remnus-api
- description: 'Remnus API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Remnus API
  slug: remnus-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/remnus-com/plans/remnus-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/remnus-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/remnus-com/rules/remnus-com-rules.yml
  title: ''
  type: Spectral
  url: rules/remnus-com-rules.yml
- group: design
  href: https://artifacts.apis.io/remnus-com/vocabulary/remnus-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/remnus-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/remnus-com/authentication/remnus-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/remnus-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/remnus-com/conformance/remnus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/remnus-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/remnus-com/llms/remnus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remnus-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/remnus-com/well-known/remnus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/remnus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/remnus-com/hosts/remnus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/remnus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/remnus-com/vendors/remnus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/remnus-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.remnus.com/security
- group: start
  title: ''
  type: Login
  url: https://www.remnus.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://remnus.com/wiki/getting-started
- group: auth
  href: https://artifacts.apis.io/remnus-com/security/remnus-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/remnus-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/remnus-com/security/remnus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remnus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.remnus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.remnus.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.remnus.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.remnus.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.remnus.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ranork/remnus-app
- group: auth
  href: https://artifacts.apis.io/remnus-com/security/remnus-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/remnus-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/remnus-com/security/remnus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remnus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://remnus.com/
coverage:
  checked: '2026-11-23'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.remnus.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Remnus provides a human‑agent collaborative workspace that lets AI agents build, manage and visualize project plans, code, and documentation in real time. The platform offers a free self‑hosted version and tiered SaaS plans for teams, featuring unlimited agents, storage, audit logs, and integrations with popular AI models. Open‑source under AGPL‑3.0, Remnus aims to reduce comprehension debt and streamline AI‑augmented development workflows.
image: https://remnus.com/og-image.png
layout: provider
modified: '2026-11-22'
name: Remnus
nav: Providers
network: true
overview: 'Remnus is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Collaboration, Project Management, and Open Source.


  The Remnus catalog on APIs.io includes 1 Spectral governance ruleset.


  Remnus'' developer surface includes authentication, getting-started guide, documentation, pricing, support, and 18 more developer resources.'
plans:
- name: Remnus Plans Pricing
  plan_count: 4
  slug: remnus-com-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Remnus API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: remnus-com-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 15.1
      score: 25.3
      weight: 0.15
    base: 32.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.54
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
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
    score: 25.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Remnus Authentication
  slug: remnus-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Remnus Domain Security
  slug: remnus-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Remnus Vulnerability Disclosure
  slug: remnus-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: remnus-com
tags:
- Company
- Artificial Intelligence
- Collaboration
- Project Management
- Open Source
website: https://www.remnus.com/
---

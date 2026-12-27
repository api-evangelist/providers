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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://docs.finfam.app/legal/security/
- group: design
  href: https://artifacts.apis.io/finfam-app/conformance/finfam-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finfam-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finfam-app/llms/finfam-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finfam-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/finfam-app/well-known/finfam-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/finfam-app-security.txt
- group: agent
  href: https://artifacts.apis.io/finfam-app/well-known/finfam-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finfam-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/finfam-app/hosts/finfam-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finfam-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/finfam-app/vendors/finfam-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finfam-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.finfam.app/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://finfam.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.finfam.app/legal/privacy
- group: start
  title: ''
  type: Login
  url: https://finfam.app/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mahmoud
- group: company
  title: ''
  type: Blog
  url: https://finfam.app/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.finfam.app/reference/view_reference
- group: docs
  title: ''
  type: Documentation
  url: https://docs.finfam.app/
- group: auth
  href: https://artifacts.apis.io/finfam-app/security/finfam-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/finfam-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/finfam-app/security/finfam-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finfam-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finfam.app/
coverage:
  checked: '2026-11-08'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC spec was found despite probing API and docs hosts.
  evidence:
  - status: 0
    url: https://api.finfam.app/openapi.json
  - status: 0
    url: https://docs.finfam.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FinFam offers a collaborative financial planning platform that lets families and friends create shared financial plans, run a variety of budgeting and investment calculators, and manage joint expenses. The service emphasizes ease of use, quick setup, and a friendly interface, aiming to make financial planning accessible to non‑experts while providing robust tools for more advanced users.
image: https://finfam.app/og/og_finfam_2.png
layout: provider
modified: '2026-11-08'
name: FinFam
nav: Providers
network: true
overview: 'FinFam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Planning, Family, App, and Fintech.


  FinFam''s developer surface includes support, engineering blog, API reference, documentation, and 14 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 20.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 22.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FinFam Domain Security
  slug: finfam-app-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: FinFam Vulnerability Disclosure
  slug: finfam-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: finfam-app
tags:
- Finance
- Planning
- Family
- App
- Fintech
website: https://finfam.app/
---

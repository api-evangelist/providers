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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Generate technically checked EN 16931 ZUGFeRD / Factur‑X invoice PDFs for German B2B workflows.
  name: fakturai invoice API
  slug: fakturai-invoice-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/fakturai-de/plans/fakturai-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fakturai-de-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://fakturai.de/de/datenschutz
- group: auth
  href: https://artifacts.apis.io/fakturai-de/authentication/fakturai-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fakturai-de-authentication.yml
- group: design
  href: https://artifacts.apis.io/fakturai-de/conformance/fakturai-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fakturai-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fakturai-de/llms/fakturai-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fakturai-de-llms.txt
- group: auth
  href: https://artifacts.apis.io/fakturai-de/well-known/fakturai-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fakturai-de-security.txt
- group: agent
  href: https://artifacts.apis.io/fakturai-de/well-known/fakturai-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fakturai-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/fakturai-de/hosts/fakturai-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fakturai-de-hosts.yml
- group: auth
  href: https://artifacts.apis.io/fakturai-de/security/fakturai-de-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fakturai-de-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fakturai-de/security/fakturai-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fakturai-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fakturai.de/
- group: docs
  title: ''
  type: Documentation
  url: https://fakturai.de/de/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://fakturai.de/de/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://fakturai.de/de/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://fakturai.de/de/preise
- group: company
  title: ''
  type: Blog
  url: https://fakturai.de/de/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fakturai.de/de/impressum
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fakturai.de/de/datenschutz
created: '2026-11-07'
description: Fakturai provides a German B2B e-invoicing service that generates ZUGFeRD/Factur‑X compliant PDFs via a REST API and MCP server. It supports EN 16931, offers validation against the official KoSIT validator, and integrates with automation platforms like Claude, Cursor, n8n, Make, Zapier. The platform includes a SaaS control room, API‑Key management, pricing plans, and documentation in German and English.
layout: provider
modified: '2026-11-07'
name: Fakturai
nav: Providers
network: true
overview: 'Fakturai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Invoicing, E-Invoicing, German, and Automation.


  Fakturai''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Fakturai Plans Pricing
  plan_count: 3
  slug: fakturai-de-plans-pricing
random_paper: 21
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 27.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.72
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 71.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.7
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fakturai Authentication
  slug: fakturai-de-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fakturai Domain Security
  slug: fakturai-de-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Fakturai Vulnerability Disclosure
  slug: fakturai-de-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fakturai-de
tags:
- Invoicing
- E-Invoicing
- German
- Automation
website: https://fakturai.de/
---

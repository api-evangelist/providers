---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: deployed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Redirect Pizza API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Redirect Pizza API
  slug: redirect-pizza-api
artifact_total: 5
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redirect.pizza/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://redirect.pizza/support/getting-started
- group: commercial
  href: https://artifacts.apis.io/redirect-pizza/plans/redirect-pizza-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redirect-pizza-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/redirect-pizza/rules/redirect-pizza-rules.yml
  title: ''
  type: Spectral
  url: rules/redirect-pizza-rules.yml
- group: design
  href: https://artifacts.apis.io/redirect-pizza/vocabulary/redirect-pizza-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/redirect-pizza-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/redirect-pizza/security/redirect-pizza-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/redirect-pizza-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/redirect-pizza/conformance/redirect-pizza-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redirect-pizza-conformance.yml
- group: agent
  href: https://artifacts.apis.io/redirect-pizza/llms/redirect-pizza-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redirect-pizza-llms.txt
- group: auth
  href: https://artifacts.apis.io/redirect-pizza/well-known/redirect-pizza-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/redirect-pizza-security.txt
- group: agent
  href: https://artifacts.apis.io/redirect-pizza/well-known/redirect-pizza-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redirect-pizza-well-known.yml
- group: other
  href: https://artifacts.apis.io/redirect-pizza/hosts/redirect-pizza-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redirect-pizza-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.redirect.pizza
- group: start
  title: ''
  type: Login
  url: https://redirect.pizza/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://redirect.pizza/changelog
- group: auth
  href: https://artifacts.apis.io/redirect-pizza/security/redirect-pizza-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/redirect-pizza-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/redirect-pizza/security/redirect-pizza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redirect-pizza-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redirect.pizza/
- group: docs
  title: ''
  type: Documentation
  url: https://redirect.pizza/docs
- group: docs
  title: ''
  type: APIReference
  url: https://redirect.pizza/api
- group: operate
  title: ''
  type: Support
  url: https://redirect.pizza/support
- group: commercial
  title: ''
  type: Pricing
  url: https://redirect.pizza/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redirect.pizza/terms
- group: company
  title: ''
  type: Blog
  url: https://redirect.pizza/blog
coverage:
  checked: '2026-11-22'
  detail: Documentation page https://redirect.pizza/docs returns HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://redirect.pizza/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Redirect Pizza provides a simple service to set up domain redirects with automatic HTTPS. Users can configure redirects in minutes, with a free plan that includes 5 domains and 250,000 requests. The platform is trusted by notable brands such as Harvard and Red Bull, and offers features like wildcard redirects, path forwarding, and custom SSL certificates. It aims to simplify web traffic management without requiring server infrastructure.
image: https://redirect.pizza/favicons/open-graph.png?_r=1795168819
layout: provider
modified: '2026-11-22'
name: Redirect Pizza
nav: Providers
network: true
overview: 'Redirect Pizza is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Domain Redirect, HTTP, Free Plan, Software-as-a-Service, and URL Management.


  The Redirect Pizza catalog on APIs.io includes 1 Spectral governance ruleset.


  Redirect Pizza''s developer surface includes getting-started guide, changelog, documentation, API reference, support, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Redirect Pizza Plans Pricing
  plan_count: 5
  slug: redirect-pizza-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Redirect Pizza API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: redirect-pizza-rules
score:
  band: developing
  composite: 41.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 39.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.09
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 12.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 41.1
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
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Redirect Pizza Domain Security
  slug: redirect-pizza-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Redirect Pizza Vulnerability Disclosure
  slug: redirect-pizza-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: redirect-pizza
tags:
- Domain Redirect
- HTTP
- Free Plan
- Software-as-a-Service
- URL Management
website: https://redirect.pizza/
---

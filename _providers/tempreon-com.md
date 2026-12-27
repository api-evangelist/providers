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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tempreon API reference tools
  name: Tempreon API
  slug: tempreon-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/tempreon-com/plans/tempreon-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tempreon-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://tempreon.com/trust
- group: design
  href: https://artifacts.apis.io/tempreon-com/conformance/tempreon-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tempreon-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tempreon-com/llms/tempreon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tempreon-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/tempreon-com/well-known/tempreon-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tempreon-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tempreon-com/well-known/tempreon-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tempreon-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tempreon-com/hosts/tempreon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tempreon-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tempreon-com/vendors/tempreon-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tempreon-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://tempreon.com/support
- group: auth
  title: ''
  type: Security
  url: https://tempreon.com/security
- group: start
  title: ''
  type: Login
  url: https://tempreon.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://tempreon.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://tempreon.com/support/docs/reference/tools
- group: start
  title: ''
  type: GettingStarted
  url: https://tempreon.com/support/docs/bridges
- group: auth
  href: https://artifacts.apis.io/tempreon-com/security/tempreon-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tempreon-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tempreon-com/security/tempreon-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tempreon-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tempreon-com/security/tempreon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tempreon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tempreon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tempreon.com/support/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://tempreon.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://tempreon.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tempreon.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tempreon.com/privacy
coverage:
  checked: '2026-11-27'
  detail: The provider's documentation site contains HTML reference pages but no published OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://tempreon.com/support/docs/reference/tools
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: 'tempreon-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://tempreon.com/opengraph-image-pwu6ef?ed5229b2278df94b
layout: provider
modified: '2026-11-26'
name: Tempreon
nav: Providers
network: true
overview: 'Tempreon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Memory Layer and Developer Tools.


  The Tempreon catalog on APIs.io includes 1 Spectral governance ruleset.


  Tempreon''s developer surface includes support, changelog, API reference, getting-started guide, documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Tempreon Plans Pricing
  plan_count: 4
  slug: tempreon-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Tempreon API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: tempreon-com-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 34.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.9
  coverage:
    artifact_dirs: 18
    catalog_earned: 38.5
    catalog_earned_first_party: 12.0
    catalog_gap: 76.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 23.8
  previous_composite: 36.9
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tempreon Domain Security
  slug: tempreon-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tempreon Vulnerability Disclosure
  slug: tempreon-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Tempreon Trust Center
  slug: tempreon-com-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, PCI DSS, HIPAA, GDPR
slug: tempreon-com
tags:
- Memory Layer
- Developer Tools
website: https://tempreon.com/
---

---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Komuta API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Komuta API
  slug: komuta-io-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/komuta-io/plans/komuta-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/komuta-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/komuta-io/rules/komuta-io-rules.yml
  title: ''
  type: Spectral
  url: rules/komuta-io-rules.yml
- group: design
  href: https://artifacts.apis.io/komuta-io/vocabulary/komuta-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/komuta-io-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.komuta.io/security
- group: design
  href: https://artifacts.apis.io/komuta-io/conformance/komuta-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/komuta-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/komuta-io/llms/komuta-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/komuta-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/komuta-io/well-known/komuta-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/komuta-io-security.txt
- group: auth
  href: https://artifacts.apis.io/komuta-io/well-known/komuta-io-komuta-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/komuta-io-komuta-security.txt
- group: agent
  href: https://artifacts.apis.io/komuta-io/well-known/komuta-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/komuta-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/komuta-io/hosts/komuta-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/komuta-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/komuta-io/vendors/komuta-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/komuta-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.komuta.io/terms
- group: operate
  title: ''
  type: Support
  url: https://console.komuta.io/account/support
- group: auth
  title: ''
  type: Security
  url: https://www.komuta.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.komuta.io/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.komuta.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.komuta.io/docs/getting-started/quick-start.md?lang=en
- group: auth
  href: https://artifacts.apis.io/komuta-io/security/komuta-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/komuta-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/komuta-io/security/komuta-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/komuta-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/komuta-io/security/komuta-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/komuta-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://komuta.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.komuta.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.komuta.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.komuta.io/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.komuta.io
coverage:
  checked: '2026-12-25'
  detail: Documentation is publicly available but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 404
    url: https://api.komuta.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Komuta provides a cloud platform-as-a-service that lets developers push code to automatically build, scan for vulnerabilities, deploy, monitor and scale applications. The platform includes managed PostgreSQL, RabbitMQ and Valkey services, security controls, real‑time alerts and an AI assistant for operational queries. It is aimed at software teams that want to focus on code without managing infrastructure.
image: https://www.komuta.io/og.png
layout: provider
modified: '2026-12-25'
name: Komuta
nav: Providers
network: true
overview: 'Komuta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Platform-as-a-Service, Deployment, Managed Database, Monitoring, and Security.


  The Komuta catalog on APIs.io includes 1 Spectral governance ruleset.


  Komuta''s developer surface includes support, changelog, getting-started guide, documentation, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Komuta Plans Pricing
  plan_count: 29
  slug: komuta-io-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Komuta API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: komuta-io-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 17.9
      score: 30.0
      weight: 0.15
    base: 37.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.68
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 11.2
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 38.1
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
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Komuta Domain Security
  slug: komuta-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Komuta Vulnerability Disclosure
  slug: komuta-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Komuta Trust Center
  slug: komuta-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: komuta-io
tags:
- Platform-as-a-Service
- Deployment
- Managed Database
- Monitoring
- Security
- AI Assistant
- Cloud Infrastructure
website: https://komuta.io/
---

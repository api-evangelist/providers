---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Simptel platform as described in documentation.
  name: Simptel API
  slug: simptel-api-2
- description: Simptel API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Simptel API
  slug: simptel-api
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/simptel/rate-limits/simptel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simptel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simptel/plans/simptel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simptel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/simptel/rules/simptel-rules.yml
  title: ''
  type: Spectral
  url: rules/simptel-rules.yml
- group: design
  href: https://artifacts.apis.io/simptel/vocabulary/simptel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/simptel-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.simptel.com/
- group: auth
  href: https://artifacts.apis.io/simptel/security/simptel-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/simptel-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/simptel/lifecycle/simptel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/simptel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/simptel/conformance/simptel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simptel-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simptel/llms/simptel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simptel-llms.txt
- group: auth
  href: https://artifacts.apis.io/simptel/well-known/simptel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simptel-security.txt
- group: auth
  href: https://artifacts.apis.io/simptel/well-known/simptel-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/simptel-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/simptel/well-known/simptel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/simptel-well-known.yml
- group: other
  href: https://artifacts.apis.io/simptel/hosts/simptel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simptel-hosts.yml
- group: other
  href: https://artifacts.apis.io/simptel/vendors/simptel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/simptel-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.simptel.com/legal/legal-notice
- group: operate
  title: ''
  type: StatusPage
  url: https://simptel.statuspage.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.simptel.com/legal/privacy-statement
- group: commercial
  title: ''
  type: Pricing
  url: https://www.simptel.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/simptel
- group: company
  title: ''
  type: Blog
  url: https://blog.simptel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.simptel.com/
- group: auth
  href: https://artifacts.apis.io/simptel/security/simptel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/simptel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/simptel/security/simptel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/simptel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/simptel/security/simptel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simptel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.simptel.com
coverage:
  checked: '2026-11-30'
  detail: Documentation is public but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://docs.simptel.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Simptel provides an Identity and Communication Platform offering self‑service building blocks for secure user authentication, account recovery, encrypted personal data storage, and communication tools. The platform enables developers to launch secure identity solutions quickly, with compliance certifications such as SOC2, ISO27001, and GDPR, and offers pricing plans for various needs.
layout: provider
modified: '2026-11-30'
name: Simptel
nav: Providers
network: true
overview: 'Simptel is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Identity, Authentication, Authorization, Secure Communication, and Data Federation.


  The Simptel catalog on APIs.io includes 1 Spectral governance ruleset.


  Simptel''s developer surface includes pricing, engineering blog, documentation, and 22 more developer resources.'
plans:
- name: Simptel Plans Pricing
  plan_count: 1
  slug: simptel-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Simptel Rate Limits
  slug: simptel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Simptel API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: simptel-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 33.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.06
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.8
    catalog_earned_first_party: 16.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 10.7
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 47.6
  previous_composite: 36.1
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
  name: Simptel Domain Security
  slug: simptel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Simptel Vulnerability Disclosure
  slug: simptel-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Simptel Trust Center
  slug: simptel-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: simptel
tags:
- Identity
- Authentication
- Authorization
- Secure Communication
- Data Federation
- Access Control
- PKI Management
website: https://www.simptel.com
---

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
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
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
  score: 26.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Unified API to access bank account data across European banks under PSD2. Docs at the developer portal provide usage details but no machine‑readable contract was found.
  name: Open Banking API
  slug: open-banking-api-2
- description: 'Tatic API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-10-18); not the provider''s own document.'
  name: Tatic API
  slug: open-banking-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/open-banking/capabilities/open-banking-capability-edges.yml
  title: Tatic Business Capability Map
  type: CapabilityMap
  url: capabilities/open-banking-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/open-banking/plans/open-banking-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/open-banking-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/open-banking/rules/open-banking-rules.yml
  title: ''
  type: Spectral
  url: rules/open-banking-rules.yml
- group: design
  href: https://artifacts.apis.io/open-banking/vocabulary/open-banking-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/open-banking-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/open-banking/cli/open-banking-cli.yml
  title: ''
  type: CLI
  url: cli/open-banking-cli.yml
- group: design
  href: https://artifacts.apis.io/open-banking/conformance/open-banking-conformance.yml
  title: ''
  type: Conformance
  url: conformance/open-banking-conformance.yml
- group: auth
  href: https://artifacts.apis.io/open-banking/well-known/open-banking-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/open-banking-security.txt
- group: agent
  href: https://artifacts.apis.io/open-banking/well-known/open-banking-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/open-banking-well-known.yml
- group: other
  href: https://artifacts.apis.io/open-banking/hosts/open-banking-hosts.yml
  title: ''
  type: Hosts
  url: hosts/open-banking-hosts.yml
- group: other
  href: https://artifacts.apis.io/open-banking/vendors/open-banking-vendors.yml
  title: ''
  type: Vendors
  url: vendors/open-banking-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://open-banking.io/en/security
- group: company
  title: ''
  type: Blog
  url: https://open-banking.io/en/blog
- group: auth
  href: https://artifacts.apis.io/open-banking/security/open-banking-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/open-banking-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/open-banking/security/open-banking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/open-banking-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://open-banking.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://open-banking.io/en/developers
- group: docs
  title: ''
  type: Documentation
  url: https://open-banking.io/en
- group: start
  title: ''
  type: GettingStarted
  url: https://open-banking.io/en
- group: commercial
  title: ''
  type: Pricing
  url: https://open-banking.io/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://open-banking.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://open-banking.io/en/privacy
- group: commercial
  href: https://artifacts.apis.io/open-banking/terms/open-banking-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/open-banking-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/open-banking/privacy/open-banking-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/open-banking-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/open-banking/eligibility/open-banking-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/open-banking-eligibility.yml
coverage:
  checked: '2026-10-18'
  detail: The developer portal provides documentation but no OpenAPI or other machine‑readable contract was discovered.
  evidence:
  - status: 200
    url: https://open-banking.io/en/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-18'
description: Tatic ApS operates the open-banking.io platform, providing a unified API to access bank account data across European banks under PSD2 regulations. Users can sign up, connect their banks via secure OAuth flows, and retrieve account balances, transactions, and metadata without needing individual bank integrations. The service offers SDKs in multiple languages, a CLI, and transparent pricing, targeting developers, fintechs, and businesses seeking streamlined financial data access.
image: https://open-banking.io/og-image.png
layout: provider
modified: '2026-10-18'
name: Open Banking .io
nav: Providers
network: true
overview: 'Open Banking .io is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Tatic API, and 1 more. Tagged areas include Company.


  The Open Banking .io catalog on APIs.io includes 1 Spectral governance ruleset.


  Open Banking .io''s developer surface includes CLI, engineering blog, documentation, getting-started guide, pricing, and 19 more developer resources.'
plans:
- name: Open Banking .io Plans Pricing
  plan_count: 2
  slug: open-banking-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Open Banking .io API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: open-banking-rules
score:
  band: thin
  composite: 34.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 31.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.25
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.8
    catalog_earned_first_party: 8.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 12.0
    developer_ergonomics: 41.9
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 34.3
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
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/open-banking/open-banking-2026-11-03T140620.png
security:
- kind: domain-security
  name: Open Banking .io Domain Security
  slug: open-banking-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Open Banking .io Vulnerability Disclosure
  slug: open-banking-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: open-banking
tags:
- Company
website: https://open-banking.io/
---

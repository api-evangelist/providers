---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
- description: Loan-domain API for streaming portfolio data into Waafir for investor monitoring.
  name: Waafir API
  slug: waafir-api
- baseURL: https://app.waafir.io
  baseurl_source: declared
  description: Waafir Data Room API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Waafir Data Room API
  slug: waafir-io-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/waafir-io/plans/waafir-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/waafir-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/waafir-io/rules/waafir-io-rules.yml
  title: ''
  type: Spectral
  url: rules/waafir-io-rules.yml
- group: design
  href: https://artifacts.apis.io/waafir-io/vocabulary/waafir-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/waafir-io-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.waafir.io/trust
- group: auth
  href: https://artifacts.apis.io/waafir-io/authentication/waafir-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/waafir-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/waafir-io/conformance/waafir-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/waafir-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/waafir-io/llms/waafir-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/waafir-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/waafir-io/well-known/waafir-io-waafir-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/waafir-io-waafir-security.txt
- group: auth
  href: https://artifacts.apis.io/waafir-io/well-known/waafir-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/waafir-io-security.txt
- group: agent
  href: https://artifacts.apis.io/waafir-io/well-known/waafir-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/waafir-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/waafir-io/hosts/waafir-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/waafir-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/waafir-io/vendors/waafir-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/waafir-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.waafir.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.waafir.io/help
- group: auth
  title: ''
  type: Security
  url: https://www.waafir.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.waafir.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.waafir.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.waafir.io/docs
- group: company
  title: ''
  type: Blog
  url: https://www.waafir.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.waafir.io/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.waafir.io/docs/connect-ai-tools/setup
- group: auth
  href: https://artifacts.apis.io/waafir-io/security/waafir-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/waafir-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/waafir-io/security/waafir-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/waafir-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/waafir-io/security/waafir-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waafir-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://waafir.io/
created: '2026-12-24'
description: Waafir provides an AI‑native virtual data room platform that enables secure, collaborative deal‑making. Its AI agents can organise, summarise, redact, translate and answer questions across uploaded documents, while enforcing enterprise‑grade security with TLS 1.3, AES‑256 encryption and granular permission controls. The service offers a searchable document viewer that prevents unauthorized copying, printing or downloading, and integrates pricing plans starting at $49 per month.
image: https://www.waafir.io/opengraph-image
layout: provider
modified: '2026-12-24'
name: Waafir Data Room
nav: Providers
network: true
overview: 'Waafir Data Room is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Data Rooms, Deal Tech, Artificial Intelligence, and Deal Intelligence.


  The Waafir Data Room catalog on APIs.io includes 1 Spectral governance ruleset.


  Waafir Data Room''s developer surface includes authentication, support, pricing, documentation, engineering blog, API reference, getting-started guide, and 18 more developer resources.'
plans:
- name: Waafir Data Room Plans Pricing
  plan_count: 3
  slug: waafir-io-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Waafir Data Room API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: waafir-io-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    base: 36.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.81
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Waafir Data Room Authentication
  slug: waafir-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Waafir Data Room Domain Security
  slug: waafir-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Waafir Data Room Vulnerability Disclosure
  slug: waafir-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Waafir Data Room Trust Center
  slug: waafir-io-trust-center
  summary_line: GDPR
slug: waafir-io
tags:
- Data Rooms
- Deal Tech
- Artificial Intelligence
- Deal Intelligence
website: https://waafir.io/
---

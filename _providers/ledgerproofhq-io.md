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
    agent_card: conformant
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for creating verifiable proof receipts and accessing LedgerProof services. Documentation is at the developer quickstart page.
  name: LedgerProof API
  slug: ledgerproof-api
- description: 'LedgerProof API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: LedgerProof API
  slug: ledgerproofhq-io-api
artifact_total: 6
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ledgerproofhq.io/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ledgerproofhq.io/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://app.ledgerproofhq.io/pricing.html
- group: commercial
  href: https://artifacts.apis.io/ledgerproofhq-io/plans/ledgerproofhq-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ledgerproofhq-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ledgerproofhq-io/rules/ledgerproofhq-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ledgerproofhq-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ledgerproofhq-io/vocabulary/ledgerproofhq-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ledgerproofhq-io-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/ledgerproofhq-io/security/ledgerproofhq-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ledgerproofhq-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ledgerproofhq-io/conformance/ledgerproofhq-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ledgerproofhq-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ledgerproofhq-io/llms/ledgerproofhq-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ledgerproofhq-io-llms.txt
- group: other
  href: https://artifacts.apis.io/ledgerproofhq-io/a2a/ledgerproofhq-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ledgerproofhq-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/ledgerproofhq-io/well-known/ledgerproofhq-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ledgerproofhq-io-security.txt
- group: agent
  href: https://artifacts.apis.io/ledgerproofhq-io/well-known/ledgerproofhq-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ledgerproofhq-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ledgerproofhq-io/hosts/ledgerproofhq-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ledgerproofhq-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ledgerproofhq-io/vendors/ledgerproofhq-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ledgerproofhq-io-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@ledgerproof/sdk
- group: auth
  href: https://artifacts.apis.io/ledgerproofhq-io/security/ledgerproofhq-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ledgerproofhq-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ledgerproofhq-io/security/ledgerproofhq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ledgerproofhq-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ledgerproofhq.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ledgerproofhq.io/developers/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://ledgerproofhq.io/developers/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://ledgerproofhq.io/developers/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://ledgerproofhq.io/developers/quickstart
coverage:
  checked: '2026-11-15'
  detail: Developer documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://ledgerproofhq.io/developers/quickstart
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: LedgerProof provides a verifiable, open‑source protocol for creating immutable proof receipts of digital files. Built to meet EU AI Act compliance, the platform lets users anchor file fingerprints to a public, tamper‑proof record without uploading the file itself. Users can generate receipts instantly via a browser‑based interface or integrate the service through developer SDKs and APIs. LedgerProof’s mission is to enable transparent, auditable proof of existence for any digital artifact, supporting regulatory requirements and fostering trust in digital transactions.
image: https://ledgerproofhq.io/assets/logo-card.png
layout: provider
modified: '2026-11-15'
name: LedgerProof
nav: Providers
network: true
overview: 'LedgerProof is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Compliance, Data Integrity, AIRegulation, and Open Source.


  The LedgerProof catalog on APIs.io includes 1 Spectral governance ruleset.


  LedgerProof''s developer surface includes pricing, documentation, API reference, getting-started guide, and 18 more developer resources.'
plans:
- name: LedgerProof Plans Pricing
  plan_count: 6
  slug: ledgerproofhq-io-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: LedgerProof API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: ledgerproofhq-io-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 33.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.66
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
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
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ledgerproofhq-io/ledgerproofhq-io-2026-12-08T224239.png
security:
- kind: domain-security
  name: LedgerProof Domain Security
  slug: ledgerproofhq-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LedgerProof Vulnerability Disclosure
  slug: ledgerproofhq-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ledgerproofhq-io
tags:
- Blockchain
- Compliance
- Data Integrity
- AIRegulation
- Open Source
website: https://ledgerproofhq.io/
---

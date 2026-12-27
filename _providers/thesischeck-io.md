---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
- description: API for ThesisCheck platform providing evidence ledger and thesis validation.
  name: ThesisCheck API
  slug: thesischeck-api
- description: ThesisCheck API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: ThesisCheck API
  slug: thesischeck-io-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/thesischeck-io/plans/thesischeck-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thesischeck-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/thesischeck-io/rules/thesischeck-io-rules.yml
  title: ''
  type: Spectral
  url: rules/thesischeck-io-rules.yml
- group: design
  href: https://artifacts.apis.io/thesischeck-io/vocabulary/thesischeck-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thesischeck-io-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/thesischeck-io/authentication/thesischeck-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thesischeck-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/thesischeck-io/conformance/thesischeck-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thesischeck-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thesischeck-io/llms/thesischeck-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thesischeck-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/thesischeck-io/well-known/thesischeck-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thesischeck-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/thesischeck-io/hosts/thesischeck-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thesischeck-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/thesischeck-io/vendors/thesischeck-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thesischeck-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thesischeck-io/security/thesischeck-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thesischeck-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thesischeck.io/
- group: docs
  title: ''
  type: Documentation
  url: https://thesischeck.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://thesischeck.io/docs/getting-started/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://thesischeck.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thesischeck.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thesischeck.io/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://thesischeck.io/blog
- group: operate
  title: ''
  type: Support
  url: https://thesischeck.io/contact
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://thesischeck.io/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: ThesisCheck provides a source‑backed thesis pressure‑test platform for serious self‑directed investors. It checks a stock thesis against public filings, returning a dated evidence ledger that separates supporting evidence, disconfirming findings, and visible gaps. The service helps investors validate their investment narratives with transparent, document‑linked research.
image: https://thesischeck.io/opengraph-image
layout: provider
modified: '2026-11-26'
name: ThesisCheck
nav: Providers
network: true
overview: 'ThesisCheck is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Research, Investment, and Data.


  The ThesisCheck catalog on APIs.io includes 1 Spectral governance ruleset.


  ThesisCheck''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: ThesisCheck Plans Pricing
  plan_count: 3
  slug: thesischeck-io-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: ThesisCheck API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: thesischeck-io-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 30.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.23
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 31.2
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
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ThesisCheck Authentication
  slug: thesischeck-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ThesisCheck Domain Security
  slug: thesischeck-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: thesischeck-io
tags:
- Company
- Finance
- Research
- Investment
- Data
website: https://thesischeck.io/
---

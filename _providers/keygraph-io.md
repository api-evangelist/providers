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
    auth_clarity: false
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 15.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Keygraph CVE MCP API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: Keygraph CVE MCP API
  slug: keygraph-io-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/keygraph-io/plans/keygraph-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keygraph-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keygraph-io/rules/keygraph-io-rules.yml
  title: ''
  type: Spectral
  url: rules/keygraph-io-rules.yml
- group: design
  href: https://artifacts.apis.io/keygraph-io/vocabulary/keygraph-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keygraph-io-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/keygraph-io/cli/keygraph-io-cli.yml
  title: ''
  type: CLI
  url: cli/keygraph-io-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://keygraph.io/trust
- group: auth
  href: https://artifacts.apis.io/keygraph-io/security/keygraph-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/keygraph-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/keygraph-io/conformance/keygraph-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keygraph-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keygraph-io/llms/keygraph-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keygraph-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/keygraph-io/well-known/keygraph-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keygraph-io-security.txt
- group: agent
  href: https://artifacts.apis.io/keygraph-io/well-known/keygraph-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keygraph-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/keygraph-io/hosts/keygraph-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/keygraph-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/keygraph-io/vendors/keygraph-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/keygraph-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keygraph.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keygraph.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://keygraph.io/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gitlab.com/ci/
- group: company
  title: ''
  type: Blog
  url: https://keygraph.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://keygraph.io/docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://keygraph.io/docs/tutorials/quick-start/
- group: auth
  href: https://artifacts.apis.io/keygraph-io/security/keygraph-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/keygraph-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/keygraph-io/security/keygraph-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keygraph-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keygraph-io/security/keygraph-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keygraph-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keygraph.io/
created: '2026-12-25'
description: Keygraph provides a continuous agentic pentesting platform for enterprises, allowing whitebox and blackbox testing of web applications and APIs. The platform includes agentic SAST, software composition analysis (SCA), and signed attestation reports for audit compliance. It is offered to enterprises as well as eligible startups and nonprofit organizations.
image: https://keygraph.io/public/og-image.png
layout: provider
modified: '2026-12-25'
name: Keygraph CVE MCP
nav: Providers
network: true
overview: 'Keygraph CVE MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Pentesting, SAST, Software Composition Analysis, and Security Scanning.


  The Keygraph CVE MCP catalog on APIs.io includes 1 Spectral governance ruleset.


  Keygraph CVE MCP''s developer surface includes CLI, pricing, documentation, engineering blog, API reference, getting-started guide, and 17 more developer resources.'
plans:
- name: Keygraph CVE MCP Plans Pricing
  plan_count: 3
  slug: keygraph-io-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Keygraph CVE MCP API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: keygraph-io-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 35.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.69
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 10.7
    developer_ergonomics: 39.5
    discoverability: 66.1
    operational_transparency: 9.5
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Keygraph CVE MCP Domain Security
  slug: keygraph-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Keygraph CVE MCP Vulnerability Disclosure
  slug: keygraph-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Keygraph CVE MCP Trust Center
  slug: keygraph-io-trust-center
  summary_line: SOC 2
slug: keygraph-io
tags:
- Pentesting
- SAST
- Software Composition Analysis
- Security Scanning
website: https://keygraph.io/
---

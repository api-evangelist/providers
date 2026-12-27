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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Use the API to sign in, manage Users and Teams, fund Teams, and manage bare metal servers and virtual machines.
  name: hotaisle Api API
  slug: hotaisle-api-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/hotaisle-xyz/plans/hotaisle-xyz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hotaisle-xyz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hotaisle-xyz/rules/hotaisle-xyz-rules.yml
  title: ''
  type: Spectral
  url: rules/hotaisle-xyz-rules.yml
- group: design
  href: https://artifacts.apis.io/hotaisle-xyz/vocabulary/hotaisle-xyz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hotaisle-xyz-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hotaisle-xyz/data-model/hotaisle-xyz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hotaisle-xyz-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://hotaisle.xyz/blog/soc2-is-broken
- group: auth
  href: https://artifacts.apis.io/hotaisle-xyz/security/hotaisle-xyz-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hotaisle-xyz-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/hotaisle-xyz/errors/hotaisle-xyz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hotaisle-xyz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hotaisle-xyz/conformance/hotaisle-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hotaisle-xyz-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hotaisle-xyz/well-known/hotaisle-xyz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hotaisle-xyz-security.txt
- group: agent
  href: https://artifacts.apis.io/hotaisle-xyz/well-known/hotaisle-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hotaisle-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/hotaisle-xyz/hosts/hotaisle-xyz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hotaisle-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/hotaisle-xyz/vendors/hotaisle-xyz-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hotaisle-xyz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hotaisle.xyz/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hotaisle.xyz/policies/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://hotaisle.xyz/pricing
- group: company
  title: ''
  type: Blog
  url: https://hotaisle.xyz/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://hotaisle.xyz/quick-start
- group: auth
  href: https://artifacts.apis.io/hotaisle-xyz/security/hotaisle-xyz-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hotaisle-xyz-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hotaisle-xyz/security/hotaisle-xyz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hotaisle-xyz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hotaisle-xyz/security/hotaisle-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotaisle-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hotaisle.xyz/
- group: docs
  title: ''
  type: Documentation
  url: https://admin.hotaisle.app/api/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://admin.hotaisle.app/api/docs/swagger.json
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://hotaisle.xyz/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Hot Aisle provides a developer‑first cloud platform that delivers isolated AMD GPU compute for production inference workloads. Users can provision virtual machines, reserve bare‑metal servers equipped with AMD Instinct GPUs, and manage team access and SSH keys via the API. The service emphasizes sovereign inference, SOC 2 Type 2 compliance, and a seamless CLI and UI experience for rapid GPU deployment.
image: https://hotaisle.xyz/assets/og/hotaisle-home-v1.png
layout: provider
modified: '2026-12-20'
name: Hot Aisle
nav: Providers
network: true
overview: 'Hot Aisle publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: hotaisle Api API. Tagged areas include Cloud, GPU, Compute, and Inference.


  The Hot Aisle catalog on APIs.io includes 1 Spectral governance ruleset.


  Hot Aisle''s developer surface includes pricing, engineering blog, getting-started guide, documentation, API reference, and 18 more developer resources.'
plans:
- name: Hot Aisle Plans Pricing
  plan_count: 2
  slug: hotaisle-xyz-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Hot Aisle API Rules
  rule_count: 35
  severity_counts:
    error: 23
    hint: 0
    info: 5
    warn: 7
  slug: hotaisle-xyz-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.86
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.8
    catalog_earned_first_party: 8.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 28.6
    developer_ergonomics: 30.2
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Hot Aisle Domain Security
  slug: hotaisle-xyz-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Hot Aisle Vulnerability Disclosure
  slug: hotaisle-xyz-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Hot Aisle Trust Center
  slug: hotaisle-xyz-trust-center
  summary_line: SOC 2
slug: hotaisle-xyz
tags:
- Cloud
- GPU
- Compute
- Inference
website: https://hotaisle.xyz/
---

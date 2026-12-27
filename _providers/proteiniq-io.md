---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Run ProteinIQ tools and workflows, inspect jobs, stream status updates, and fetch results.
  name: ProteinIQ Public API
  slug: proteiniq-public-api
- baseURL: https://proteiniq.io
  baseurl_source: declared
  description: Run ProteinIQ tools and workflows, inspect jobs, stream status updates, and fetch results from code.
  name: ProteinIQ Public API API
  slug: proteiniq-public-api-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/proteiniq-io/rules/proteiniq-io-rules.yml
  title: ''
  type: Spectral
  url: rules/proteiniq-io-rules.yml
- group: design
  href: https://artifacts.apis.io/proteiniq-io/json-ld/proteiniq-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/proteiniq-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/proteiniq-io/vocabulary/proteiniq-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proteiniq-io-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/proteiniq-io/rate-limits/proteiniq-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proteiniq-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/proteiniq-io/plans/proteiniq-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proteiniq-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/proteiniq-io/data-model/proteiniq-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proteiniq-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/proteiniq-io/changelog/proteiniq-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/proteiniq-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/proteiniq-io/conventions/proteiniq-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/proteiniq-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/proteiniq-io/conventions/proteiniq-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/proteiniq-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://proteiniq.io/security
- group: auth
  href: https://artifacts.apis.io/proteiniq-io/authentication/proteiniq-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proteiniq-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/proteiniq-io/errors/proteiniq-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/proteiniq-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/proteiniq-io/conformance/proteiniq-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proteiniq-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/proteiniq-io/llms/proteiniq-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proteiniq-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/proteiniq-io/well-known/proteiniq-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proteiniq-io-security.txt
- group: agent
  href: https://artifacts.apis.io/proteiniq-io/well-known/proteiniq-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proteiniq-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/proteiniq-io/hosts/proteiniq-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proteiniq-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/proteiniq-io/vendors/proteiniq-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/proteiniq-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proteiniq.io/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://proteiniq.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proteiniq.io/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://proteiniq.io/pricing
- group: start
  title: ''
  type: Login
  url: https://proteiniq.io/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://proteiniq.io/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://proteiniq.io/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://proteiniq.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://proteiniq.io/docs/api/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://proteiniq.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/proteiniq-io/security/proteiniq-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/proteiniq-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/proteiniq-io/security/proteiniq-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proteiniq-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proteiniq-io/security/proteiniq-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proteiniq-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proteiniq.io/
created: '2026-11-22'
description: ProteinIQ.io provides a cloud‑based platform for running bioinformatics tools and workflows directly in the browser. Users can submit jobs such as protein structure prediction, molecular docking, and sequence alignment, leveraging GPU‑accelerated compute without installing software. The service supports over 290 published tools, integrates with Python SDKs, and offers API access for automation. It serves researchers in academia and industry, with pricing plans for free trials and paid usage, and is trusted by thousands of scientists worldwide.
image: https://proteiniq.io/images/og/og-proteiniq-default.png
json_schemas:
- name: Account
  property_count: 4
  slug: proteiniq-io-account
- name: File
  property_count: 24
  slug: proteiniq-io-file
- name: JobQuote
  property_count: 8
  slug: proteiniq-io-job-quote
- name: JobResult
  property_count: 9
  slug: proteiniq-io-job-result
- name: Job
  property_count: 15
  slug: proteiniq-io-job
- name: ProjectDeletion
  property_count: 15
  slug: proteiniq-io-project-deletion
jsonld:
- class_count: 32
  name: Proteiniq Io Context
  property_count: 103
  slug: proteiniq-io-context
layout: provider
modified: '2026-11-22'
name: ProteinIQ.io
nav: Providers
network: true
overview: 'ProteinIQ.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including ProteinIQ Public API API, and 1 more. Tagged areas include Company, Bioinformatics, Cloud, GPU, and Platform.


  The ProteinIQ.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ProteinIQ.io''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 25 more developer resources.'
plans:
- name: ProteinIQ.io Plans Pricing
  plan_count: 4
  slug: proteiniq-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: ProteinIQ.io Rate Limits
  slug: proteiniq-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: ProteinIQ.io API Rules
  rule_count: 47
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 10
  slug: proteiniq-io-rules
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.13
  coverage:
    artifact_dirs: 23
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 41.9
    discoverability: 83.9
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.1
  provenance:
    conformance: first-party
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
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ProteinIQ.io Authentication
  slug: proteiniq-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ProteinIQ.io Domain Security
  slug: proteiniq-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ProteinIQ.io Vulnerability Disclosure
  slug: proteiniq-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ProteinIQ.io Trust Center
  slug: proteiniq-io-trust-center
  summary_line: GDPR
slug: proteiniq-io
tags:
- Company
- Bioinformatics
- Cloud
- GPU
- Platform
website: https://proteiniq.io/
---

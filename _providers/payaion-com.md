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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Payaion Agentic Access
  operation_count: 1
  slug: payaion-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://api.payaion.com
  baseurl_source: declared
  description: The Aion API from Payaion — 1 operation(s) for aion.
  name: Payaion Aion API
  slug: payaion-com-aion-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/payaion-com/vocabulary/payaion-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payaion-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/payaion-com/data-model/payaion-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payaion-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/payaion-com/conventions/payaion-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/payaion-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/payaion-com/conventions/payaion-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/payaion-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/payaion-com/agentic-access/payaion-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payaion-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/payaion-com/rate-limits/payaion-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/payaion-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/payaion-com/plans/payaion-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payaion-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/payaion-com/rules/payaion-com-rules.yml
  title: ''
  type: Spectral
  url: rules/payaion-com-rules.yml
- group: build
  href: https://artifacts.apis.io/payaion-com/cli/payaion-com-cli.yml
  title: ''
  type: CLI
  url: cli/payaion-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/payaion-com/authentication/payaion-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payaion-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/payaion-com/errors/payaion-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payaion-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/payaion-com/conformance/payaion-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payaion-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/payaion-com/llms/payaion-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payaion-com-llms.txt
- group: other
  href: https://artifacts.apis.io/payaion-com/hosts/payaion-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/payaion-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/payaion-com/vendors/payaion-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/payaion-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://payaion.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payaion.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://payaion.com/pricing
- group: start
  title: ''
  type: Login
  url: https://payaion.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://payaion.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://payaion.com/docs
- group: auth
  href: https://artifacts.apis.io/payaion-com/security/payaion-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payaion-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://payaion.com/
created: '2026-11-20'
description: Payaion is a privacy‑first file sharing platform that lets users upload, encrypt, and share files via private links. Files are encrypted in the browser before leaving the client, and keys are embedded in the link, ensuring the service cannot read the content. The platform offers a marketplace for paid file distribution, wallet‑based payments, and a subscription plan with storage limits. It provides a public API (api.payaion.com) and MCP tools for developers, with documentation, quickstart guides, and open API specifications available.
image: https://payaion.com/opengraph-image?428fdc437537ec8
json_schemas:
- name: UploadResult
  property_count: 0
  slug: payaion-com-upload-result
layout: provider
modified: '2026-11-20'
name: Payaion
nav: Providers
network: true
overview: 'Payaion publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Aion API. Tagged areas include File Sharing, Privacy, Encryption, and Marketplace.


  The Payaion catalog on APIs.io includes 1 Spectral governance ruleset.


  Payaion''s developer surface includes CLI, authentication, pricing, getting-started guide, API reference, and 18 more developer resources.'
plans:
- name: Payaion Plans Pricing
  plan_count: 3
  slug: payaion-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 9
  name: Payaion Rate Limits
  slug: payaion-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Payaion API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: payaion-com-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.04
  coverage:
    artifact_dirs: 22
    catalog_earned: 67.2
    catalog_earned_first_party: 24.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 56.7
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Payaion Authentication
  slug: payaion-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Payaion Domain Security
  slug: payaion-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: payaion-com
tags:
- File Sharing
- Privacy
- Encryption
- Marketplace
website: https://payaion.com/
---

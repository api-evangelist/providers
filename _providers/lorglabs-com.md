---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Safety checks before money moves on multiple blockchains, providing allow, caution, or block verdicts.
  name: Lorg Check API
  slug: lorg-check-api
- baseURL: https://api.lorglabs.com
  baseurl_source: declared
  description: Call a check before your agent or your users buy a token or send money to an address. The answer says allow, caution or block, an action (proceed, limit_exposure, do_not_proceed), one sentence to show
  name: Lorg Check Api API
  slug: lorg-check-api-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/lorglabs-com/plans/lorglabs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lorglabs-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lorglabs-com/rules/lorglabs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lorglabs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lorglabs-com/vocabulary/lorglabs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lorglabs-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lorglabs-com/conventions/lorglabs-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lorglabs-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/lorglabs-com/conventions/lorglabs-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lorglabs-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lorglabs-com/authentication/lorglabs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lorglabs-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/lorglabs-com/errors/lorglabs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lorglabs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lorglabs-com/conformance/lorglabs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lorglabs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lorglabs-com/llms/lorglabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lorglabs-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lorglabs-com/well-known/lorglabs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lorglabs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lorglabs-com/hosts/lorglabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lorglabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lorglabs-com/vendors/lorglabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lorglabs-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://lorglabs.com/pricing.html
- group: auth
  href: https://artifacts.apis.io/lorglabs-com/security/lorglabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lorglabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lorglabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lorglabs.com/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://lorglabs.com/docs.html
- group: start
  title: ''
  type: GettingStarted
  url: https://lorglabs.com/docs-quickstart.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lorglabs.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lorglabs.com/privacy.html
created: '2026-11-17'
description: 'Lorg Labs provides safety tools for software agents that handle money on blockchain platforms. Their flagship product, Lorg Check, offers automated risk assessments of token trades across multiple chains, helping platforms and agents avoid scams and unsafe assets. The service runs simulations on live chains, evaluates token control and money flow, and returns actionable decisions: allow, caution, or block, with detailed reasoning. Lorg Labs aims to increase trust in autonomous trading by delivering fast, transparent safety checks.'
layout: provider
modified: '2026-11-17'
name: Lorg Labs
nav: Providers
network: true
overview: 'Lorg Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Lorg Check Api API, and 1 more. Tagged areas include Blockchain, Safety, Risk Assessment, Automation, and Artificial Intelligence.


  The Lorg Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Lorg Labs'' developer surface includes authentication, pricing, documentation, API reference, getting-started guide, and 15 more developer resources.'
plans:
- name: Lorg Labs Plans Pricing
  plan_count: 4
  slug: lorglabs-com-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Lorg Labs API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: lorglabs-com-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.41
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 45.9
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lorglabs-com/lorglabs-com-2026-12-08T225328.png
security:
- kind: authentication
  name: Lorg Labs Authentication
  slug: lorglabs-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lorg Labs Domain Security
  slug: lorglabs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lorglabs-com
tags:
- Blockchain
- Safety
- Risk Assessment
- Automation
- Artificial Intelligence
website: https://lorglabs.com/
---

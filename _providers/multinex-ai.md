---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: signal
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
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Multinex AI provides local‑first AI memory and data‑guard products, including MemQ and Shield.
  name: Multinex AI API
  slug: multinex-ai-api-2
- baseURL: https://mcp.multinex.ai
  baseurl_source: declared
  description: 'Multinex AI API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Multinex AI API
  slug: multinex-ai-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/multinex-ai/plans/multinex-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/multinex-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/multinex-ai/rules/multinex-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/multinex-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/multinex-ai/vocabulary/multinex-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/multinex-ai-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/multinex-ai/security/multinex-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/multinex-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/multinex-ai/authentication/multinex-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/multinex-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/multinex-ai/conformance/multinex-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/multinex-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/multinex-ai/llms/multinex-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/multinex-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/multinex-ai/well-known/multinex-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/multinex-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/multinex-ai/well-known/multinex-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/multinex-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/multinex-ai/hosts/multinex-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/multinex-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/multinex-ai/vendors/multinex-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/multinex-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/multinex-ai/packages/multinex-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/multinex-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/multinex-ai/packages/multinex-ai-packages.yml
  title: ''
  type: Packages
  url: packages/multinex-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://multinex.ai/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.multinex.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://multinex.ai/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://multinex.ai/memq/pricing/
- group: start
  title: ''
  type: Login
  url: https://billing.multinex.ai/login
- group: other
  title: ''
  type: Leadership
  url: https://multinex.ai/team/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/multinex-ai
- group: docs
  title: ''
  type: Documentation
  url: https://multinex.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://multinex.ai/docs/memq/quickstart
- group: auth
  href: https://artifacts.apis.io/multinex-ai/security/multinex-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/multinex-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/multinex-ai/security/multinex-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/multinex-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://multinex.ai/
coverage:
  checked: '2026-11-19'
  detail: Documentation is available at https://multinex.ai/docs/ but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://multinex.ai/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Multinex AI provides local‑first AI memory and data‑guard products, including MemQ and Shield, enabling agents to save plans, decisions and checkpoints across sessions while keeping private data on‑device. Founded by Christopher Rijos in a garage in Milton, Florida, the company aims to make AI useful without compromising user data.
image: https://multinex.ai/social/v3-home.png
layout: provider
modified: '2026-11-18'
name: Multinex AI
nav: Providers
network: true
overview: 'Multinex AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Memory, Enterprise AI, and Data Protection.


  The Multinex AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Multinex AI''s developer surface includes authentication, pricing, documentation, getting-started guide, and 21 more developer resources.'
plans:
- name: Multinex AI Plans Pricing
  plan_count: 4
  slug: multinex-ai-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Multinex AI API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: multinex-ai-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 38.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.6
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 13.5
    developer_ergonomics: 39.5
    discoverability: 67.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Multinex AI Authentication
  slug: multinex-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Multinex AI Domain Security
  slug: multinex-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Multinex AI Vulnerability Disclosure
  slug: multinex-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: multinex-ai
tags:
- AI Memory
- Enterprise AI
- Data Protection
website: https://multinex.ai/
---

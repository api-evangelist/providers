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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://worker.rams.ai
  baseurl_source: declared
  description: 'Rams API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Rams API
  slug: rams-ai-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/rams-ai/plans/rams-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rams-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rams-ai/rules/rams-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/rams-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/rams-ai/vocabulary/rams-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rams-ai-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.rams.ai/security
- group: design
  href: https://artifacts.apis.io/rams-ai/conformance/rams-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rams-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rams-ai/llms/rams-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rams-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/rams-ai/well-known/rams-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rams-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/rams-ai/well-known/rams-ai-rams-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rams-ai-rams-security.txt
- group: agent
  href: https://artifacts.apis.io/rams-ai/well-known/rams-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rams-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/rams-ai/hosts/rams-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rams-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rams-ai/vendors/rams-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rams-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rams.ai/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://www.rams.ai/status
- group: auth
  title: ''
  type: Security
  url: https://www.rams.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rams.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://www.rams.ai/auth/login
- group: auth
  href: https://artifacts.apis.io/rams-ai/security/rams-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rams-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rams-ai/security/rams-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rams-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rams-ai/security/rams-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rams-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rams.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.rams.ai/#pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rams.ai/#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rams.ai/
coverage:
  checked: '2026-11-22'
  detail: The MCP page at https://www.rams.ai/mcp returns HTML with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.rams.ai/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Rams provides AI‑enhanced UI review tools that evaluate the user‑interface code of software agents against 365 design rules. Their platform offers a Skill for quick checks, an MCP for deeper integration, and a GitHub Action to enforce UI quality in CI pipelines. Users can sign up for various plans, explore framework‑specific guides, and view public score dashboards for open‑source projects.
image: https://www.rams.ai/opengraph-image?2b4f855fe01e9c4e
layout: provider
modified: '2026-11-22'
name: Rams
nav: Providers
network: true
overview: 'Rams is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, UI, Design, Code Review, and Software-as-a-Service.


  The Rams catalog on APIs.io includes 1 Spectral governance ruleset.


  Rams'' developer surface includes documentation, pricing, getting-started guide, and 20 more developer resources.'
plans:
- name: Rams Plans Pricing
  plan_count: 3
  slug: rams-ai-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Rams API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: rams-ai-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    base: 36.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.66
  coverage:
    artifact_dirs: 14
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 12.2
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.7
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
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rams Domain Security
  slug: rams-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rams Vulnerability Disclosure
  slug: rams-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Rams Trust Center
  slug: rams-ai-trust-center
  summary_line: SOC 2, GDPR
slug: rams-ai
tags:
- Artificial Intelligence
- UI
- Design
- Code Review
- Software-as-a-Service
website: https://rams.ai/
---

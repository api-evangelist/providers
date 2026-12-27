---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://flowleap.co
  baseurl_source: declared
  description: 'FlowLeap API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FlowLeap API
  slug: flowleap-co-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/flowleap-co/plans/flowleap-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flowleap-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flowleap-co/rules/flowleap-co-rules.yml
  title: ''
  type: Spectral
  url: rules/flowleap-co-rules.yml
- group: design
  href: https://artifacts.apis.io/flowleap-co/vocabulary/flowleap-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flowleap-co-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/flowleap-co/cli/flowleap-co-cli.yml
  title: ''
  type: CLI
  url: cli/flowleap-co-cli.yml
- group: auth
  href: https://artifacts.apis.io/flowleap-co/security/flowleap-co-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/flowleap-co-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/flowleap-co/conformance/flowleap-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flowleap-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flowleap-co/llms/flowleap-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flowleap-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/flowleap-co/well-known/flowleap-co-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flowleap-co-www-security.txt
- group: auth
  href: https://artifacts.apis.io/flowleap-co/well-known/flowleap-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flowleap-co-security.txt
- group: agent
  href: https://artifacts.apis.io/flowleap-co/well-known/flowleap-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowleap-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowleap-co/hosts/flowleap-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowleap-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/flowleap-co/vendors/flowleap-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowleap-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flowleap.co/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flowleap.co/en/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.flowleap.co/en/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.flowleap.co/en/releases
- group: company
  title: ''
  type: Blog
  url: https://www.flowleap.co/en/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.flowleap.co/en/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flowleap.co/en/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.flowleap.co/en/docs/getting-started/introduction
- group: auth
  href: https://artifacts.apis.io/flowleap-co/security/flowleap-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flowleap-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flowleap-co/security/flowleap-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowleap-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flowleap.co/
coverage:
  checked: '2026-11-08'
  detail: Documentation pages are JavaScript‑rendered SPAs, preventing machine‑readable extraction of an API contract.
  evidence:
  - status: 200
    url: https://www.flowleap.co/en/docs/getting-started/introduction
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: FlowLeap provides an AI‑powered workspace for patent research, drafting, prosecution and freedom‑to‑operate analysis. Users can run prior‑art searches, claim drafting, infringement charting and portfolio analytics within the FlowLeap platform or via integrations with Codex, Claude, Cursor and other MCP clients. Plans start at $39 monthly.
image: https://www.flowleap.co/og-image.jpg
layout: provider
modified: '2026-11-08'
name: FlowLeap
nav: Providers
network: true
overview: 'FlowLeap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Patents, Artificial Intelligence, Workspace, Research, and Drafting.


  The FlowLeap catalog on APIs.io includes 1 Spectral governance ruleset.


  FlowLeap''s developer surface includes CLI, documentation, changelog, engineering blog, signup flow, pricing, getting-started guide, and 16 more developer resources.'
plans:
- name: FlowLeap Plans Pricing
  plan_count: 3
  slug: flowleap-co-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: FlowLeap API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: flowleap-co-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 37.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.04
  coverage:
    artifact_dirs: 18
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 12.2
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.0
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
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flowleap-co/flowleap-co-2026-12-08T210050.png
security:
- kind: domain-security
  name: FlowLeap Domain Security
  slug: flowleap-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FlowLeap Vulnerability Disclosure
  slug: flowleap-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: flowleap-co
tags:
- Patents
- Artificial Intelligence
- Workspace
- Research
- Drafting
website: https://flowleap.co/
---

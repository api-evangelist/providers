---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: three_quarters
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
  score: 22.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://deploy.boxes.dev
  baseurl_source: declared
  description: Boxes.dev API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Boxes.dev API
  slug: boxesdev-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/boxesdev/plans/boxesdev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/boxesdev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/boxesdev/rules/boxesdev-rules.yml
  title: ''
  type: Spectral
  url: rules/boxesdev-rules.yml
- group: design
  href: https://artifacts.apis.io/boxesdev/vocabulary/boxesdev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/boxesdev-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/boxesdev/cli/boxesdev-cli.yml
  title: ''
  type: CLI
  url: cli/boxesdev-cli.yml
- group: operate
  href: https://artifacts.apis.io/boxesdev/changelog/boxesdev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/boxesdev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/boxesdev/authentication/boxesdev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/boxesdev-authentication.yml
- group: design
  href: https://artifacts.apis.io/boxesdev/conformance/boxesdev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boxesdev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/boxesdev/llms/boxesdev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boxesdev-llms.txt
- group: auth
  href: https://artifacts.apis.io/boxesdev/well-known/boxesdev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/boxesdev-security.txt
- group: agent
  href: https://artifacts.apis.io/boxesdev/well-known/boxesdev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boxesdev-well-known.yml
- group: other
  href: https://artifacts.apis.io/boxesdev/hosts/boxesdev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boxesdev-hosts.yml
- group: other
  href: https://artifacts.apis.io/boxesdev/vendors/boxesdev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boxesdev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boxes.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://boxes.dev/help
- group: auth
  title: ''
  type: Security
  url: https://boxes.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boxes.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://boxes.dev/help/plans-and-box-hours
- group: docs
  title: ''
  type: Documentation
  url: https://boxes.dev/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://boxes.dev/changelog
- group: company
  title: ''
  type: Blog
  url: https://boxes.dev/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://boxes.dev/tailscale-admin-setup
- group: auth
  href: https://artifacts.apis.io/boxesdev/security/boxesdev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/boxesdev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/boxesdev/security/boxesdev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boxesdev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boxes.dev
coverage:
  checked: '2026-12-14'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://boxes.dev/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-11'
description: Boxes.dev provides cloud-based development environments that let coding agents run with their own virtual machines. Backed by Y Combinator, the platform integrates with popular AI services like Claude and Codex, offering a unified interface via Slack, Linear, and a web app. Users can start agents, manage code, and collaborate across desktop, mobile, and terminal surfaces, with secure sign‑in options and team features.
image: https://boxes.dev/og-1200x630.png
layout: provider
modified: '2026-12-11'
name: Boxes.dev
nav: Providers
network: true
overview: 'Boxes.dev is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Development, Artificial Intelligence, Collaboration, and Y Combinator.


  The Boxes.dev catalog on APIs.io includes 1 Spectral governance ruleset.


  Boxes.dev''s developer surface includes CLI, changelog, authentication, support, pricing, documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Boxes.dev Plans Pricing
  plan_count: 4
  slug: boxesdev-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Boxes.dev API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: boxesdev-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 36.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.31
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 38.3
  provenance:
    conformance: derived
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
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Boxes.dev Authentication
  slug: boxesdev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Boxes.dev Domain Security
  slug: boxesdev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Boxes.dev Vulnerability Disclosure
  slug: boxesdev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: boxesdev
tags:
- Cloud
- Development
- Artificial Intelligence
- Collaboration
- Y Combinator
website: https://boxes.dev
---

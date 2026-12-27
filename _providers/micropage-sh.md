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
    cli: half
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
  score: 14.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Micropage provides a platform for creating static websites with AI features. Documentation is at https://docs.micropage.sh/. No public machine‑readable API contract was found.
  name: Micropage API
  slug: micropage-api
- description: 'Micropage API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: Micropage API
  slug: micropage-sh-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/micropage-sh/plans/micropage-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/micropage-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/micropage-sh/rules/micropage-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/micropage-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/micropage-sh/vocabulary/micropage-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/micropage-sh-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/micropage-sh/cli/micropage-sh-cli.yml
  title: ''
  type: CLI
  url: cli/micropage-sh-cli.yml
- group: design
  href: https://artifacts.apis.io/micropage-sh/conformance/micropage-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/micropage-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/micropage-sh/llms/micropage-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/micropage-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/micropage-sh/hosts/micropage-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/micropage-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/micropage-sh/vendors/micropage-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/micropage-sh-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/micropage-sh
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.micropage.sh/docs/category/getting-started
- group: auth
  href: https://artifacts.apis.io/micropage-sh/security/micropage-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/micropage-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://micropage.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.micropage.sh/
- group: company
  title: ''
  type: Blog
  url: https://micropage.sh/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://micropage.sh/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://micropage.sh/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://micropage.sh/privacy/
- group: operate
  title: ''
  type: Support
  url: https://micropage.sh/contact/
coverage:
  checked: '2026-11-18'
  detail: Docs site returns a JavaScript‑rendered HTML shell with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.micropage.sh/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Micropage is a platform that enables users to create and publish static websites using a simple .page file format. It emphasizes accessibility, SEO, and AI-powered features, offering free and paid plans with custom domains, CLI tools, and CI deployment tokens. The service includes form handling, newsletters, and integrates with various hosting options, targeting creators who prefer text‑based site building over visual editors.
image: https://files.micropage.sh/projects/14/ed425c3f-9db4-4fe7-b362-767a680cd6bc.png
layout: provider
modified: '2026-11-18'
name: Micropage
nav: Providers
network: true
overview: 'Micropage is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Platform, Accessibility, SEO, Static Sites, and Low-Code.


  The Micropage catalog on APIs.io includes 1 Spectral governance ruleset.


  Micropage''s developer surface includes CLI, getting-started guide, documentation, engineering blog, pricing, support, and 12 more developer resources.'
plans:
- name: Micropage Plans Pricing
  plan_count: 3
  slug: micropage-sh-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Micropage API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: micropage-sh-rules
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 30.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.73
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.7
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Micropage Domain Security
  slug: micropage-sh-domain-security
  summary_line: TLSv1.3
slug: micropage-sh
tags:
- Platform
- Accessibility
- SEO
- Static Sites
- Low-Code
website: https://micropage.sh/
---

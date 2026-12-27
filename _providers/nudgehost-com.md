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
  band: agent-aware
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for file upload, listing, retrieval and deletion.
  name: NudgeHost API
  slug: nudgehost-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/nudgehost-com/rules/nudgehost-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nudgehost-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nudgehost-com/json-ld/nudgehost-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nudgehost-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nudgehost-com/vocabulary/nudgehost-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nudgehost-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nudgehost-com/conformance/nudgehost-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nudgehost-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/nudgehost-com/plans/nudgehost-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nudgehost-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nudgehost-com/data-model/nudgehost-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nudgehost-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/nudgehost-com/authentication/nudgehost-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nudgehost-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/nudgehost-com/errors/nudgehost-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nudgehost-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/nudgehost-com/llms/nudgehost-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nudgehost-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nudgehost-com/well-known/nudgehost-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nudgehost-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nudgehost-com/hosts/nudgehost-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nudgehost-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nudgehost-com/vendors/nudgehost-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nudgehost-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/nudgehost-com/packages/nudgehost-com-packages.yml
  title: ''
  type: SDKs
  url: packages/nudgehost-com-packages.yml
- group: build
  href: https://artifacts.apis.io/nudgehost-com/packages/nudgehost-com-packages.yml
  title: ''
  type: Packages
  url: packages/nudgehost-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nudgehost.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.nudgehost.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nudgehost.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nudgehost.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.nudgehost.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.nudgehost.com/docs/api
- group: company
  title: ''
  type: Blog
  url: https://www.nudgehost.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.nudgehost.com/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NudgeHost
- group: auth
  href: https://artifacts.apis.io/nudgehost-com/security/nudgehost-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nudgehost-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nudgehost.com/
created: '2026-11-19'
description: NudgeHost provides a simple file hosting service that lets users upload files and instantly generate shareable links. It supports various file types up to 25 MB, offers free links that expire after 7 days, and includes paid plans for longer retention and additional features. The platform is designed for both people and AI agents, exposing an API and MCP for programmatic access. Use cases include sharing portfolios, resumes, PDFs, HTML pages, and even interactive web games via generated links.
image: https://www.nudgehost.com/og/home.png
jsonld:
- class_count: 10
  name: Nudgehost Com Context
  property_count: 24
  slug: nudgehost-com-context
layout: provider
modified: '2026-11-19'
name: NudgeHost
nav: Providers
network: true
overview: 'NudgeHost publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include File Hosting, Cloud, Artificial Intelligence, and Sharing.


  The NudgeHost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NudgeHost''s developer surface includes authentication, support, pricing, documentation, engineering blog, API reference, and 19 more developer resources.'
plans:
- name: NudgeHost Plans Pricing
  plan_count: 4
  slug: nudgehost-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: NudgeHost API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: nudgehost-com-rules
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.65
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NudgeHost Authentication
  slug: nudgehost-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NudgeHost Domain Security
  slug: nudgehost-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nudgehost-com
tags:
- File Hosting
- Cloud
- Artificial Intelligence
- Sharing
website: https://nudgehost.com/
---

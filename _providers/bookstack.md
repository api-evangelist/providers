---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The BookStack REST API provides programmatic access to manage the full content hierarchy of a BookStack instance including books, chapters, pages, shelves, attachments, image galleries, comments, role
  name: BookStack REST API
  slug: bookstack-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/bookstack/rules/bookstack-rules.yml
  title: ''
  type: Spectral
  url: rules/bookstack-rules.yml
- group: design
  href: https://artifacts.apis.io/bookstack/vocabulary/bookstack-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bookstack-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/bookstack/cli/bookstack-cli.yml
  title: ''
  type: CLI
  url: cli/bookstack-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://codeberg.org/bookstack/bookstack/src/branch/development/.forgejo/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/bookstack/authentication/bookstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bookstack-authentication.yml
- group: design
  href: https://artifacts.apis.io/bookstack/conformance/bookstack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bookstack-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bookstack/llms/bookstack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bookstack-llms.txt
- group: auth
  href: https://artifacts.apis.io/bookstack/well-known/bookstack-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bookstack-security.txt
- group: agent
  href: https://artifacts.apis.io/bookstack/well-known/bookstack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bookstack-well-known.yml
- group: other
  href: https://artifacts.apis.io/bookstack/hosts/bookstack-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bookstack-hosts.yml
- group: build
  href: https://artifacts.apis.io/bookstack/packages/bookstack-packages.yml
  title: ''
  type: SDKs
  url: packages/bookstack-packages.yml
- group: build
  href: https://artifacts.apis.io/bookstack/packages/bookstack-packages.yml
  title: ''
  type: Packages
  url: packages/bookstack-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.bookstackapp.com/support
- group: start
  title: ''
  type: SignUp
  url: https://updates.bookstackapp.com/signup/bookstack-security-updates
- group: company
  title: ''
  type: Newsroom
  url: https://www.bookstackapp.com/tags/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.bookstackapp.com/tags/releases/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bookstackapp.com/docs/admin/subdirectory-setup
- group: auth
  href: https://artifacts.apis.io/bookstack/security/bookstack-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bookstack-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bookstack/security/bookstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bookstack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bookstackapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.bookstackapp.com/docs/
- group: build
  title: ''
  type: GitHubOrg
  url: https://codeberg.org/bookstack/bookstack
- group: company
  title: ''
  type: Blog
  url: https://www.bookstackapp.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.bookstackapp.com/blog/index.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bookstackapp.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.bookstackapp.com/
- group: other
  title: ''
  type: X
  url: https://fosstodon.org/@bookstack
- group: commercial
  href: https://artifacts.apis.io/bookstack/plans/bookstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bookstack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bookstack/rate-limits/bookstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bookstack-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bookstack/finops/bookstack-finops.yml
  title: ''
  type: FinOps
  url: finops/bookstack-finops.yml
coverage:
  checked: '2026-12-21'
  detail: The provider’s documentation site returns HTML only and the attempted OpenAPI URL https://www.bookstackapp.com/openapi.json returns 404.
  evidence:
  - status: 404
    url: https://www.bookstackapp.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: BookStack is a free, open-source, self-hosted wiki and documentation platform built with PHP and Laravel. It provides a REST API for managing the full content hierarchy including books, chapters, pages, and shelves, as well as attachments, image galleries, comments, roles, users, audit logs, imports, search, tags, and content permissions across hierarchical knowledge bases.
finops:
- has_sources: false
  method: generated
  name: BookStack Finops
  primary_unit: ''
  service_category: ''
  slug: bookstack-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bookstack.png
layout: provider
modified: '2026-06-13'
name: BookStack
nav: Providers
network: true
overview: 'BookStack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Wiki, Documentation, Knowledge Base, Self-Hosted, and Open Source.


  The BookStack catalog on APIs.io includes 1 Spectral governance ruleset.


  BookStack''s developer surface includes CLI, authentication, support, signup flow, changelog, getting-started guide, documentation, and 23 more developer resources.'
plans:
- name: BookStack Plans Pricing
  plan_count: 1
  slug: bookstack-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: BookStack Rate Limits
  slug: bookstack-rate-limits
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: BookStack API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: bookstack-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 33.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.0
  coverage:
    artifact_dirs: 24
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 16.3
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 2.0
    developer_ergonomics: 55.8
    discoverability: 85.7
    operational_transparency: 47.6
  previous_composite: 18.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bookstack/bookstack-2026-06-20T173603.png
security:
- kind: authentication
  name: BookStack Authentication
  slug: bookstack-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: BookStack Domain Security
  slug: bookstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BookStack Vulnerability Disclosure
  slug: bookstack-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bookstack
tags:
- Wiki
- Documentation
- Knowledge Base
- Self-Hosted
- Open Source
- Content Management
website: https://www.bookstackapp.com/
---

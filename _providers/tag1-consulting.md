---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tag1-consulting/llms/tag1-consulting-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tag1-consulting-llms.txt
- group: other
  href: https://artifacts.apis.io/tag1-consulting/hosts/tag1-consulting-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tag1-consulting-hosts.yml
- group: other
  href: https://artifacts.apis.io/tag1-consulting/vendors/tag1-consulting-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tag1-consulting-vendors.yml
- group: build
  href: https://artifacts.apis.io/tag1-consulting/packages/tag1-consulting-packages.yml
  title: ''
  type: SDKs
  url: packages/tag1-consulting-packages.yml
- group: build
  href: https://artifacts.apis.io/tag1-consulting/packages/tag1-consulting-packages.yml
  title: ''
  type: Packages
  url: packages/tag1-consulting-packages.yml
- group: auth
  href: https://artifacts.apis.io/tag1-consulting/security/tag1-consulting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tag1-consulting-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tag1consulting.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tag1.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tag1consulting
- group: company
  title: ''
  type: Blog
  url: https://www.tag1.com/insights/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tag1.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tag1.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.tag1.com/contact/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.tag1.com/release-notes/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tag1consulting/claude-comprehensive-review
coverage:
  checked: '2026-11-24'
  detail: Tag1 is an engineering consultancy; its llms.txt states it is "not a SaaS product company" and docs.tag1.com is a Drupal 7 Extended Support knowledge base with no API reference.
  evidence:
  - status: 200
    url: https://www.tag1.com/llms.txt
  - status: 200
    url: https://docs.tag1.com/
  reason: not-a-software-company
  state: none
created: '2026-11-24'
description: Tag1 Consulting is a globally distributed open source engineering consultancy founded in 2007, working on Drupal, WordPress, web performance, migrations, infrastructure/DevOps and AI. Its engineers wrote Drupal core's Migrate subsystem, run infrastructure for Drupal.org, and publish open source tools including the Goose Rust load-testing framework, Gander, Scolta AI search and Drupal 7 Extended Support. It is a services firm and does not publish a public API.
layout: provider
modified: '2026-11-24'
name: Tag1 Consulting
nav: Providers
network: true
overview: 'Tag1 Consulting is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Drupal, Open Source, and Performance.


  Tag1 Consulting''s developer surface includes documentation, engineering blog, support, changelog, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 51.8
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tag1 Consulting Domain Security
  slug: tag1-consulting-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tag1-consulting
tags:
- Company
- Consulting
- Drupal
- Open Source
- Performance
- DevOps
- WordPress
website: https://tag1consulting.com/
---

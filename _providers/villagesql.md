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
    agent_skills: verified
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
    markdown_negotiation: true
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://villagesql.com/blog/rss/
- group: company
  title: ''
  type: Website
  url: https://villagesql.com
- group: docs
  title: ''
  type: Documentation
  url: https://villagesql.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://villagesql.com/docs/mysql-8.4/0.0.5/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://villagesql.com/docs/mysql-8.4/0.0.6-dev/extension-api-reference
- group: company
  title: ''
  type: Blog
  url: https://villagesql.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/villagesql
- group: operate
  title: ''
  type: Roadmap
  url: https://villagesql.com/roadmap
- group: operate
  title: ''
  type: Support
  url: https://villagesql.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://villagesql.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://villagesql.com/privacy
- group: other
  title: ''
  type: MediaKit
  url: https://villagesql.com/media-kit
- group: build
  href: https://artifacts.apis.io/villagesql/packages/villagesql-packages.yml
  title: ''
  type: Packages
  url: packages/villagesql-packages.yml
- group: build
  href: https://artifacts.apis.io/villagesql/packages/villagesql-packages.yml
  title: ''
  type: SDKs
  url: packages/villagesql-packages.yml
- group: design
  href: https://artifacts.apis.io/villagesql/lifecycle/villagesql-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/villagesql-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/villagesql/changelog/villagesql-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/villagesql-changelog.yml
- group: agent
  href: https://artifacts.apis.io/villagesql/llms/villagesql-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/villagesql-llms.txt
- group: agent
  href: https://artifacts.apis.io/villagesql/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/villagesql/security/villagesql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/villagesql-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/villagesql/terms/villagesql-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/villagesql-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/villagesql/privacy/villagesql-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/villagesql-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/villagesql/eligibility/villagesql-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/villagesql-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/villagesql/data-license/villagesql-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/villagesql-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/villagesql/villagesql-skills
created: '2026-07-17'
description: VillageSQL is an open-source, drop-in replacement for MySQL 8.4 that adds an extension framework (VEF) for custom SQL functions, custom data types, and custom indexes — capabilities MySQL lacks natively. Extensions install at runtime via SQL (INSTALL EXTENSION) with no server restart, and official extensions cover AI prompting and embeddings, UUIDs, crypto, network address types, HTTP clients, vectors, trigram search, and an embedded REST server. It is distributed as a server binary, Docker image, and one-line installer, with a Rust VEF SDK, C++/Rust extension templates, and provider-published agent skills.
image: https://villagesql.com/assets/pelican.png
layout: provider
modified: '2026-10-06'
name: VillageSQL
nav: Providers
network: true
overview: 'VillageSQL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Database, MySQL, and SQL.


  VillageSQL''s developer surface includes documentation, getting-started guide, API reference, engineering blog, support, changelog, and 18 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 24.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.59
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 23.6
  provenance:
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/villagesql/villagesql-2026-09-02T165912.png
security:
- kind: domain-security
  name: VillageSQL Domain Security
  slug: villagesql-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: vsql-extension-builder
  slug: villagesql-extension-builder
  url: https://artifacts.apis.io/villagesql/skills/villagesql-extension-builder.md
slug: villagesql
tags:
- Company
- Artificial Intelligence
- Database
- MySQL
- SQL
- Open Source
- Extensions
- Developer Tools
website: https://villagesql.com
---

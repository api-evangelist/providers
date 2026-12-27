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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://logseq.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://plugins-doc.logseq.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.logseq.com
- group: docs
  title: ''
  type: APIReference
  url: https://plugins-doc.logseq.com
- group: start
  title: ''
  type: GettingStarted
  url: https://logseq.github.io/plugins/
- group: company
  title: ''
  type: Blog
  url: https://blog.logseq.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/logseq
- group: operate
  title: ''
  type: Roadmap
  url: https://logseq.io/p/NX4mc_ggEV
- group: operate
  title: ''
  type: Support
  url: https://discuss.logseq.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blog.logseq.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/logseq/packages/logseq-packages.yml
  title: ''
  type: Packages
  url: packages/logseq-packages.yml
- group: build
  href: https://artifacts.apis.io/logseq/packages/logseq-packages.yml
  title: ''
  type: SDKs
  url: packages/logseq-packages.yml
- group: operate
  href: https://artifacts.apis.io/logseq/changelog/logseq-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/logseq-changelog.yml
- group: agent
  href: https://artifacts.apis.io/logseq/llms/logseq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/logseq-llms.txt
- group: auth
  href: https://artifacts.apis.io/logseq/security/logseq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logseq-domain-security.yml
- group: other
  href: https://artifacts.apis.io/logseq/privacy/logseq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/logseq-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/logseq/chatgpt-logseq-plugin
created: '2026-07-17'
description: Logseq is a privacy-first, open-source platform for knowledge management and collaboration, built around a local-first outliner that stores notes as plain Markdown and Org-mode files linked into a personal knowledge graph. Its developer surface is a JavaScript/TypeScript plugin SDK (@logseq/libs) plus an in-app HTTP APIs server that exposes the same Editor and App proxy methods to local automation; there is no hosted public REST API. The project is developed in Clojure/ClojureScript, licensed AGPL-3.0, and backed by a16z.
image: https://avatars.githubusercontent.com/u/63385289?v=4
layout: provider
modified: '2026-07-20'
name: Logseq
nav: Providers
network: true
overview: 'Logseq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Knowledge Management, Note Taking, Productivity, and Open Source.


  Logseq''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 22.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.96
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 57.4
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 21.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/logseq/logseq-2026-07-25T225502.png
security:
- kind: domain-security
  name: Logseq Domain Security
  slug: logseq-domain-security
  summary_line: TLSv1.3
slug: logseq
tags:
- Company
- Knowledge Management
- Note Taking
- Productivity
- Open Source
- Plugins
- SDK
- Knowledge Graph
- Markdown
- Local-First
- Developer Tools
website: https://logseq.com
---

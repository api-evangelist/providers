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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 8
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://wasp.sh/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://wasp.sh/
- group: auth
  href: https://artifacts.apis.io/wasp/security/wasp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wasp-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://wasp.sh
- group: docs
  title: ''
  type: Documentation
  url: https://wasp.sh/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://wasp.sh/docs/quick-start
- group: company
  title: ''
  type: Blog
  url: https://wasp.sh/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wasp-lang
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/rzdnErX
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/orgs/wasp-lang/projects/5
- group: agent
  href: https://artifacts.apis.io/wasp/llms/wasp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wasp-llms.txt
- group: build
  href: https://artifacts.apis.io/wasp/packages/wasp-packages.yml
  title: ''
  type: Packages
  url: packages/wasp-packages.yml
- group: build
  href: https://artifacts.apis.io/wasp/packages/wasp-packages.yml
  title: ''
  type: SDKs
  url: packages/wasp-packages.yml
- group: build
  href: https://artifacts.apis.io/wasp/cli/wasp-cli.yml
  title: ''
  type: CLI
  url: cli/wasp-cli.yml
- group: operate
  href: https://artifacts.apis.io/wasp/changelog/wasp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wasp-changelog.yml
- group: docs
  title: ''
  type: APIReference
  url: https://wasp.sh/docs/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wasp.sh/privacy-policy
- group: design
  href: https://artifacts.apis.io/wasp/lifecycle/wasp-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wasp-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/wasp/security/wasp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wasp-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/wasp-lang/wasp/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/wasp/components/wasp-components.yml
  title: ''
  type: Components
  url: components/wasp-components.yml
- group: agent
  href: https://artifacts.apis.io/wasp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/wasp/privacy/wasp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wasp-privacy-policy.yml
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/wasp-lang/wasp-agent-plugins
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/wasp-lang/open-saas
created: '2026-07-17'
description: Wasp is an open-source, batteries-included full-stack web framework for the AI era. It uses a declarative configuration (the Wasp Spec, main.wasp.ts) layered on top of React, Node.js, and Prisma to generate a complete application, handling authentication, database and data models, background jobs, RPC, email sending, end-to-end type safety, and single-command deployment out of the box. Wasp also lets developers define custom HTTP API endpoints (powered by Express) and auto-generates CRUD operations. Created by Y Combinator- and HV Capital-backed twin founders Matija and Martin Sosic, Wasp aims to let teams ship production-ready apps in a day while remaining friendly to both human and AI-assisted coding workflows.
image: https://github.com/wasp-lang.png
layout: provider
modified: '2026-10-06'
name: Wasp
nav: Providers
network: true
overview: 'Wasp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Enterprise Software, Web Framework, Full-Stack, and Developer Tools.


  Wasp''s developer surface includes developer portal, documentation, getting-started guide, engineering blog, support, CLI, changelog, and 18 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 25.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.0
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 67.4
    discoverability: 55.4
    operational_transparency: 33.3
  previous_composite: 25.9
  provenance:
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wasp/wasp-2026-09-02T170443.png
security:
- kind: domain-security
  name: Wasp Domain Security
  slug: wasp-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Wasp Vulnerability Disclosure
  slug: wasp-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 6
skills:
- name: add-feature
  slug: wasp-add-feature
- name: deploying-app
  slug: wasp-deploying-app
- name: expert-advice
  slug: wasp-expert-advice
- name: wasp-plugin-help
  slug: wasp-plugin-help
- name: wasp-plugin-init
  slug: wasp-plugin-init
- name: start-dev-server
  slug: wasp-start-dev-server
slug: wasp
tags:
- Company
- Ai Enterprise Software
- Web Framework
- Full-Stack
- Developer Tools
- React
- Node.js
- TypeScript
- Open Source
- AI Coding
website: https://wasp.sh/
---

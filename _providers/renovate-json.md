---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.mend.io/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mend.io/feed/
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/renovatebot/renovate
- group: docs
  title: ''
  type: Documentation
  url: https://docs.renovatebot.com
- group: company
  title: ''
  type: Website
  url: https://www.mend.io/renovate/
- group: build
  title: ''
  type: GitHubApp
  url: https://github.com/apps/renovate
- group: build
  title: ''
  type: GitHubAction
  url: https://github.com/renovatebot/github-action
- group: build
  title: ''
  type: SDK
  url: https://www.npmjs.com/package/renovate
- group: other
  title: ''
  type: ContainerImage
  url: https://hub.docker.com/r/renovate/renovate
- group: other
  title: ''
  type: ContainerImage
  url: https://ghcr.io/renovatebot/renovate
- group: other
  title: ''
  type: HelmChart
  url: https://github.com/renovatebot/helm-charts
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orgs/renovatebot/repositories
- group: learn
  title: ''
  type: Tutorial
  url: https://github.com/renovatebot/tutorial
- group: docs
  href: https://artifacts.apis.io/renovate-json/json-schema/renovate-config-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/renovate-config-schema.json
- group: design
  href: https://artifacts.apis.io/renovate-json/json-structure/renovate-config-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/renovate-config-structure.json
- group: design
  href: https://artifacts.apis.io/renovate-json/json-ld/renovate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/renovate-context.jsonld
- group: design
  href: https://artifacts.apis.io/renovate-json/vocabulary/renovate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/renovate-vocabulary.yml
created: '2025-01-01'
description: 'Renovate is an Open Source, cross-platform dependency automation tool by Mend.io that automatically creates pull requests to keep software dependencies up to date. It supports over 90 package managers and language ecosystems including npm, PyPI, Maven, Docker, Helm, Go modules, Ruby Gems, NuGet, and more. Renovate runs as a CLI, Docker container, GitHub Action, or hosted cloud service (Mend Renovate App). It integrates with GitHub, GitLab, Bitbucket, Azure DevOps, Gitea, Forgejo, and AWS CodeCommit. Configuration is done via a number of different locations in the repository: most commonly a `renovate.json` file in the repository root. The tool supports advanced scheduling, monorepo support, preset sharing, merge confidence scoring, and automatic replacement of deprecated packages.'
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
json_schemas:
- name: Renovate Configuration
  property_count: 23
  slug: renovate-config
json_structures:
- name: Renovate Config Structure
  property_count: 0
  slug: renovate-config-structure
jsonld:
- class_count: 22
  name: Renovate Context
  property_count: 5
  slug: renovate-context
layout: provider
modified: '2026-10-06'
name: Renovate
nav: Providers
network: true
overview: 'Renovate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automation, CI/CD, Configuration, Dependency Management, and Open Source.


  The Renovate catalog on APIs.io includes 1 JSON-LD context.


  Renovate''s developer surface includes engineering blog, documentation, SDKs, tutorials, and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 14.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.16
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 12.7
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: never_enriched
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/renovate-json/renovate-json-2026-09-02T153420.png
slug: renovate-json
tags:
- Automation
- CI/CD
- Configuration
- Dependency Management
- Open Source
- DevOps
website: https://www.mend.io/renovate/
---

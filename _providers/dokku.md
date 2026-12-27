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
    agent_skills: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/dokku/security/dokku-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dokku-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dokku.com
- group: docs
  title: ''
  type: Documentation
  url: https://dokku.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://dokku.com/docs/getting-started/installation/
- group: learn
  title: ''
  type: Tutorials
  url: https://dokku.com/tutorials/
- group: company
  title: ''
  type: Blog
  url: https://dokku.com/blog/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/dokku/dokku
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dokku/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/dokku/dokku/releases
- group: commercial
  title: ''
  type: License
  url: https://github.com/dokku/dokku/blob/master/LICENSE
- group: other
  title: ''
  type: Sponsorship
  url: https://github.com/sponsors/dokku
- group: other
  title: ''
  type: Pro
  url: https://pro.dokku.com/
- group: build
  title: ''
  type: GitHubAction
  url: https://github.com/dokku/github-action
- group: other
  title: ''
  type: AnsibleModules
  url: https://github.com/dokku/ansible-dokku
- group: build
  title: ''
  type: GitLabCI
  url: https://github.com/dokku/gitlab-ci
- group: other
  title: ''
  type: HomebrewTap
  url: https://github.com/dokku/homebrew-repo
- group: start
  title: ''
  type: AzureQuickstart
  url: https://github.com/dokku/azure-quickstart-templates
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/YQjANGMZ
- group: operate
  title: ''
  type: Slack
  url: https://slack.dokku.com/
- group: operate
  title: ''
  type: Forums
  url: https://github.com/dokku/dokku/discussions
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/dokku
- group: commercial
  href: https://artifacts.apis.io/dokku/terms/dokku-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dokku-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/dokku/data-license/dokku-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dokku-data-license.yml
created: '2026-05-25'
description: Dokku is an open-source Docker-powered self-hosted Platform-as-a-Service that helps you build and manage the lifecycle of applications from initial push to scaling out. Often described as "the smallest PaaS implementation you've ever seen" and a self-hosted mini-Heroku, Dokku turns a single Linux host (or a multi-host scheduler such as K3s or Nomad) into a git-push deployment target that builds applications from Heroku-compatible buildpacks, Cloud Native Buildpacks, Nixpacks, Railpack, Dockerfiles, or pre-built Docker images. Dokku is MIT licensed, written primarily in Bash, and maintained by the Dokku organization on GitHub since 2013. It ships an extensive plugin ecosystem covering data stores (Postgres, MySQL, MariaDB, Redis, MongoDB, RabbitMQ, Elasticsearch, ClickHouse, Meilisearch, Typesense), TLS via Let's Encrypt, HTTP basic auth, maintenance mode, redirects, schedulers for Docker, K3s and Nomad, multiple HTTP proxies (Nginx, HAProxy, Caddy, Traefik, OpenResty), CI integrations,
  and an official GitHub Action. Dokku's primary interface is the `dokku` CLI invoked over SSH; there is no first-party public HTTP REST API in core (the historical `dokku-api` Ruby wrapper is archived and unmaintained).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dokku.png
layout: provider
modified: '2026-05-25'
name: Dokku
nav: Providers
network: true
overview: 'Dokku is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Platform-as-a-Service, Self-Hosted, Docker, Containers, and Cloud Native Buildpacks.


  Dokku''s developer surface includes documentation, getting-started guide, engineering blog, GitHub presence, release notes, and 18 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 14.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.05
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dokku/dokku-2026-06-20T180131.png
security:
- kind: domain-security
  name: Dokku Domain Security
  slug: dokku-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dokku
tags:
- Platform-as-a-Service
- Self-Hosted
- Docker
- Containers
- Cloud Native Buildpacks
- Deployment
- DevOps
- Heroku Alternative
- Open Source
- Git Push Deploy
- Kubernetes
- Nomad
- K3s
- CLI
- Plugins
website: https://dokku.com
---

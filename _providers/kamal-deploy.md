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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Kamal CLI (`kamal`) is the primary command-line interface for packaging, shipping, and operating containerized web apps across one or more SSH-reachable servers. It reads `config/deploy.yml` (plus
  name: Kamal CLI
  slug: kamal
- description: Kamal Proxy is a minimal HTTP reverse proxy written in Go that powers the zero-downtime deploy switchover behind Kamal. It exposes a small `kamal-proxy` CLI with `run`, `deploy`, and `remove` commands
  name: Kamal Proxy
  slug: kamal-proxy
artifact_total: 3
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/basecamp/kamal/issues
- group: auth
  href: https://artifacts.apis.io/kamal-deploy/security/kamal-deploy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kamal-deploy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kamal-deploy.org
- group: docs
  title: ''
  type: Documentation
  url: https://kamal-deploy.org/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://kamal-deploy.org/docs/installation/
- group: other
  title: ''
  type: Source
  url: https://github.com/basecamp/kamal
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/basecamp/kamal
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/basecamp
- group: commercial
  title: MIT License
  type: License
  url: https://github.com/basecamp/kamal/blob/main/MIT-LICENSE
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/basecamp/kamal/releases
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/basecamp/kamal/releases
- group: operate
  title: GitHub Discussions
  type: Community
  url: https://github.com/basecamp/kamal/discussions
- group: operate
  title: Discord
  type: Community
  url: https://discord.gg/YgHVT7GCXS
- group: other
  title: ''
  type: Contributing
  url: https://github.com/basecamp/kamal/blob/main/CONTRIBUTING.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/basecamp/kamal/blob/main/CODE_OF_CONDUCT.md
- group: build
  title: kamal (RubyGem)
  type: SDKs
  url: https://rubygems.org/gems/kamal
- group: build
  title: kamal CLI
  type: CLI
  url: https://kamal-deploy.org/docs/commands/
- group: build
  title: kamal-proxy (Go)
  type: Integrations
  url: https://github.com/basecamp/kamal-proxy
- group: build
  title: kamal-skiff — static sites on nginx + SSI via Kamal
  type: Integrations
  url: https://github.com/basecamp/kamal-skiff
- group: build
  title: kamal-site — source for kamal-deploy.org
  type: Integrations
  url: https://github.com/basecamp/kamal-site
- group: other
  title: 37signals ONCE — single-tenant self-hosted apps deployed via Kamal
  type: UseCases
  url: https://once.com
- group: commercial
  href: https://artifacts.apis.io/kamal-deploy/data-license/kamal-deploy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kamal-deploy-data-license.yml
created: '2026-05-25'
description: Kamal is an open-source deployment tool from 37signals (DHH / Basecamp) for deploying containerized web applications to any infrastructure — bare metal, cloud VMs, or a mix — with zero-downtime rolling restarts. Originally built for Rails apps, Kamal works with any web application that can be packaged as a Docker container. It uses SSHKit to drive remote commands over SSH and pairs with kamal-proxy, a lightweight HTTP proxy written in Go that seamlessly switches request traffic between old and new containers during a deploy. Kamal is imperative and Capistrano-like in feel, with a single `config/deploy.yml` describing servers, image, registry, accessories, env, secrets, and proxy/SSL settings. Capabilities include auto-provisioning Docker on new servers, remote builds, asset bridging, accessory services (databases, Redis, cron sidecars), automatic TLS via Let's Encrypt, host- and path-based routing, and hooks for custom pre/post-deploy logic. Kamal is the operational backbone
  of 37signals' on-premises exit from major cloud providers and powers their ONCE product line. Kamal itself is a CLI tool, not a hosted service — there is no public REST API, no SDK, and no paid tier. The project is released under the MIT License and developed openly on GitHub under the `basecamp` organization.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kamal-deploy.png
layout: provider
modified: '2026-05-25'
name: Kamal
nav: Providers
network: true
overview: 'Kamal is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Deployment, DevOps, Docker, Containers, and Zero Downtime.


  Kamal''s developer surface includes documentation, getting-started guide, release notes, changelog, CLI, and 17 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: base
      contribution: 4.8
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 16.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.68
  coverage:
    artifact_dirs: 5
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 2.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 57.1
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 65.0
  previous_composite: 19.7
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
screenshot: https://apis.io/screenshots/kamal-deploy/kamal-deploy-2026-06-20T183906.png
security:
- kind: domain-security
  name: Kamal Domain Security
  slug: kamal-deploy-domain-security
  summary_line: TLSv1.3
slug: kamal-deploy
tags:
- Deployment
- DevOps
- Docker
- Containers
- Zero Downtime
- Rolling Deploys
- Ruby on Rails
- Ruby
- Open Source
- 37signals
- Basecamp
- On-Premises
- Infrastructure
- CLI
- SSH
website: https://kamal-deploy.org
---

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
    consent_identity: signal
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/easypanel/security/easypanel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easypanel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://easypanel.io
- group: docs
  title: ''
  type: Documentation
  url: https://easypanel.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://easypanel.io/pricing
- group: other
  title: ''
  type: Templates
  url: https://easypanel.io/templates
- group: other
  title: ''
  type: Hub
  url: https://hub.easypanel.io
- group: other
  title: ''
  type: Dockerizer
  url: https://dockerizer.com
- group: company
  title: ''
  type: Blog
  url: https://easypanel.io/blog
- group: start
  title: ''
  type: Demo
  url: https://demo.easypanel.io
- group: build
  title: ''
  type: GitHub
  url: https://github.com/easypanel-io
- group: operate
  title: ''
  type: CommunityRepo
  url: https://github.com/easypanel-io/community
- group: other
  title: ''
  type: TemplatesRepo
  url: https://github.com/easypanel-io/templates
- group: other
  title: ''
  type: ComposeRepo
  url: https://github.com/easypanel-io/compose
- group: other
  title: ''
  type: DockerizerRepo
  url: https://github.com/easypanel-io/dockerizer
- group: build
  title: ''
  type: WHMCSPlugin
  url: https://github.com/easypanel-io/whmcs-plugin
- group: other
  title: ''
  type: Installer
  url: https://get.easypanel.io
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/9bcDSXcZQ7
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/easypanel_io
created: '2026-05-25'
description: Easypanel is a modern, self-hosted server control panel powered by Docker and Docker Swarm that simplifies application deployment, database provisioning, and server management through an intuitive web interface. Operators can deploy applications from GitHub repositories using Heroku Buildpacks (Node.js, Ruby, Python, PHP, Go, Java), custom Dockerfiles, or Cloud Native Buildpacks; provision managed services for MySQL, MariaDB, Postgres, MongoDB, and Redis based on official Docker images; and launch 1-click templates from a community library of 100+ applications including WordPress, Ghost, Strapi, Directus, Appsmith, Appwrite, n8n, Activepieces, Anything-LLM, and AdGuard Home. The platform automates Let's Encrypt SSL certificate provisioning, supports zero-downtime deployments, exposes in-browser terminal, database CLI, and log inspection tools, and provides database backup automation. Easypanel is available as a one-click install on DigitalOcean, AWS, Vultr, Linode, Hostinger,
  and Kamatera marketplaces, or via manual Docker install on any Linux VPS. Commercial plans range from a generous Free tier through Hobby, Growth, and Business tiers with multi-user access control, white-labeling, and clustering. Easypanel exposes a web UI, a Hub for shared templates, and the Dockerizer tool, but does not currently publish a public REST API or first-party developer SDK for programmatic panel control.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/easypanel.png
layout: provider
modified: '2026-05-25'
name: Easypanel
nav: Providers
network: true
overview: 'Easypanel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Server Control Panel, Platform-as-a-Service, Self-Hosted, Docker, and Docker Swarm.


  Easypanel''s developer surface includes documentation, pricing, engineering blog, GitHub presence, and 14 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.02
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.0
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
screenshot: https://apis.io/screenshots/easypanel/easypanel-2026-06-20T180400.png
security:
- kind: domain-security
  name: Easypanel Domain Security
  slug: easypanel-domain-security
  summary_line: TLSv1.3 · DMARC
slug: easypanel
tags:
- Server Control Panel
- Platform-as-a-Service
- Self-Hosted
- Docker
- Docker Swarm
- Container Orchestration
- Application Deployment
- Git Deployment
- Heroku Buildpacks
- Cloud Native Buildpacks
- Dockerfile
- Compose
- Templates
- One-Click Install
- SSL
- Let's Encrypt
- Zero Downtime Deployment
- Database Backup
- VPS
- DevOps
- Infrastructure
website: https://easypanel.io
---

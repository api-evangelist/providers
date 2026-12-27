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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The SST framework is an open source CLI and component library distributed via npm (`sst`) and as a Go-based CLI. Developers describe their full-stack application in a single `sst.config.ts` file using
  name: SST Framework
  slug: sst-framework
- description: SST Console is a hosted SaaS dashboard at console.sst.dev that connects to SST apps deployed to AWS. It surfaces CloudWatch logs, real-time issue detection for Node.js Lambdas and containers (with sou
  name: SST Console
  slug: sst-console
artifact_total: 21
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/sst/console/issues
- group: auth
  href: https://artifacts.apis.io/sst-dev/security/sst-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sst-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sst.dev
- group: docs
  title: ''
  type: Documentation
  url: https://sst.dev/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sst
- group: build
  title: SST Framework
  type: GitHubRepo
  url: https://github.com/sst/sst
- group: build
  title: SST Console
  type: GitHubRepo
  url: https://github.com/sst/console
- group: build
  title: OpenAuth
  type: GitHubRepo
  url: https://github.com/sst/openauth
- group: build
  title: OpenCode
  type: GitHubRepo
  url: https://github.com/sst/opencode
- group: build
  title: OpenControl
  type: GitHubRepo
  url: https://github.com/sst/opencontrol
- group: company
  title: ''
  type: Blog
  url: https://sst.dev/blog
- group: operate
  title: ''
  type: Discord
  url: https://sst.dev/discord
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/SST_dev
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/sst-dev
- group: learn
  title: Guide
  type: Tutorial
  url: https://guide.sst.dev
- group: build
  title: ''
  type: Examples
  url: https://sst.dev/docs/examples
- group: build
  title: npm package
  type: NPM
  url: https://www.npmjs.com/package/sst
- group: other
  title: ''
  type: HomebrewTap
  url: https://github.com/sst/homebrew-tap
- group: commercial
  title: MIT
  type: License
  url: https://github.com/sst/sst/blob/dev/LICENSE
- group: commercial
  href: https://artifacts.apis.io/sst-dev/terms/sst-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sst-dev-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/sst-dev/data-license/sst-dev-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sst-dev-data-license.yml
created: '2026-05-25'
description: SST is an open source TypeScript framework for building full-stack applications on your own infrastructure. Originally known as Serverless Stack, it now ships as a single `sst.config.ts` file that uses Pulumi and Terraform providers under the hood to deploy components across AWS, Cloudflare, and 150+ other providers. SST covers Lambda functions, containers, queues, buckets, databases, cron jobs, and front-end frameworks like Next.js, Remix, Astro, and SvelteKit, with resource linking that wires components together without hardcoded ARNs. SST Console adds a hosted dashboard for logs, issues, deployments, and autodeploy from Git.
features:
- Single `sst.config.ts` declarative configuration for full-stack applications
- Built on Pulumi and Terraform providers (150+ supported providers)
- First-class AWS support — Lambda, Containers (ECS/Fargate), S3, SQS, SNS, EventBridge, DynamoDB, Postgres, VPC, Router, EFS, Workflow
- First-class Cloudflare support — Workers, R2, KV, D1, DNS
- Front-end framework components — Next.js, Remix, Astro, SvelteKit, SolidStart, React Router, Static Site
- Resource linking with typed SDK access at runtime — no hardcoded ARNs
- '`sst dev` live mode with Lambda live tunneling and VPC tunneling'
- Stage-based deployment model (`sst deploy --stage <name>`) with personal vs production stages
- Encrypted secrets management via `sst secret`
- SST Console — logs, issues, updates, autodeploy from GitHub branches & PRs
- Console issue detection for Node.js Lambdas and containers with source maps
- Per-update permalinks showing input/output diffs and build logs
- Autodeploy configured in `sst.config.ts` for branch and pull-request workflows
- Local `sst dev` logs streamed into the Console
- Open source MIT-licensed framework (sst/sst, sst/console)
- Sibling open source projects from Anomaly Innovations — OpenAuth, OpenCode, OpenControl, models.dev
- Cross-platform CLI — macOS, Linux, Windows (beta) via npm, Homebrew, Scoop
- Telemetry opt-out via `sst telemetry disable`
image: https://sst.dev/favicon.svg
layout: provider
modified: '2026-05-25'
name: SST
nav: Providers
network: true
overview: 'SST is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Serverless, Infrastructure as Code, Amazon Web Services, Cloudflare, and TypeScript.


  SST''s developer surface includes documentation, engineering blog, YouTube channel, tutorials, code examples, and 16 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: base
      contribution: -2.67
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 26.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 53.5
    discoverability: 64.3
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 0.0
  previous_composite: 21.9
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
screenshot: https://apis.io/screenshots/sst-dev/sst-dev-2026-09-02T160650.png
security:
- kind: domain-security
  name: SST Domain Security
  slug: sst-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sst-dev
tags:
- Serverless
- Infrastructure as Code
- Amazon Web Services
- Cloudflare
- TypeScript
- Full-Stack
- Functions
- Containers
- Open Source
- Framework
website: https://sst.dev
---

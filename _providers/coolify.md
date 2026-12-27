---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 74
  human_in_the_loop: 1
  name: Coolify Agentic Access
  operation_count: 136
  slug: coolify-agentic-access
  summary_line: 136 operations · 74 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Coolify platform - an open-source, Apache-2.0 licensed, self-hostable PaaS written in PHP (Laravel) that automates deployment of applications, databases, and services to user-controlled servers vi
  name: Coolify
  slug: coolify
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: Applications
  name: Coolify Applications API
  phrasing_intents:
  - id: list-applications
    intent: List applications
    question: Which applications are deployed on my servers?
  - id: create-public-application
    intent: Deploy an application from a public repository
    question: How do I deploy a public GitHub repository as an application?
  - id: create-private-github-app-application
    intent: Deploy an application from a private repo via GitHub App
    question: How do I deploy a private GitHub repository using a GitHub App?
  - id: create-private-deploy-key-application
    intent: Deploy an application from a private repo via deploy key
    question: How do I deploy a private repository using a deploy key?
  - id: create-dockerfile-application
    intent: Create an app from a Dockerfile
    question: How do I deploy an app from a Dockerfile without a git repo?
  - id: create-dockerimage-application
    intent: Create an app from a prebuilt image
    question: Can I deploy an existing Docker image without any git repository?
  - id: get-application-by-uuid
    intent: Get an application
    question: What are the details of a deployed application?
  - id: delete-application-by-uuid
    intent: Delete an application
    question: How do I remove an application and its volumes?
  phrasing_ops: 23
  slug: coolify-applications-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: Cloud Tokens
  name: Coolify Cloud Tokens API
  phrasing_intents:
  - id: list-cloud-tokens
    intent: List cloud provider tokens
    question: Which cloud provider tokens does my team have stored?
  - id: create-cloud-token
    intent: Add a cloud provider token
    question: How do I add a new cloud provider API key?
  - id: get-cloud-token-by-uuid
    intent: Get a cloud provider token
    question: What provider and name does a stored cloud token have?
  - id: delete-cloud-token-by-uuid
    intent: Delete a cloud provider token
    question: Can I delete a cloud provider token?
  - id: update-cloud-token-by-uuid
    intent: Rename a cloud provider token
    question: Can I rename a stored cloud provider token?
  - id: validate-cloud-token-by-uuid
    intent: Validate a cloud provider token
    question: Can I check that a stored cloud API key actually works?
  phrasing_ops: 6
  slug: coolify-cloud-tokens-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: Databases
  name: Coolify Databases API
  phrasing_intents:
  - id: list-databases
    intent: List databases
    question: Which databases are running on my Coolify server?
  - id: get-database-backups-by-uuid
    intent: Get a database's backup schedule
    question: What backup schedule is configured for one of my databases?
  - id: create-database-backup
    intent: Schedule a new database backup
    question: How do I schedule regular backups for a database?
  - id: get-database-by-uuid
    intent: Get a database's details
    question: What are the details of a specific database instance?
  - id: delete-database-by-uuid
    intent: Delete a database
    question: How do I delete a database and its volumes?
  - id: update-database-by-uuid
    intent: Update a database's settings
    question: Can I change the password or CPU limits of an existing database?
  - id: delete-backup-configuration-by-uuid
    intent: Delete a scheduled backup
    question: How do I stop a scheduled backup and remove all its executions?
  - id: update-database-backup
    intent: Update a scheduled backup
    question: Can I change the frequency of an existing scheduled backup?
  phrasing_ops: 30
  slug: coolify-databases-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: Deployments
  name: Coolify Deployments API
  phrasing_intents:
  - id: list-deployments
    intent: List running deployments
    question: Which deployments are currently running on my Coolify instance?
  - id: get-deployment-by-uuid
    intent: Get a deployment by UUID
    question: How do I look up one deployment when I have its UUID?
  - id: cancel-deployment-by-uuid
    intent: Cancel a running deployment
    question: Can I stop a deployment that is still in progress?
  - id: deploy-by-tag-or-uuid
    intent: Deploy an application by tag or UUID
    question: How do I redeploy an application from a specific Git tag?
  - id: list-deployments-by-app-uuid
    intent: List deployments of one application
    question: Which deployments have been made for a single application?
  phrasing_ops: 5
  slug: coolify-deployments-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: The Disable API from Coolify — 1 operation(s) for disable.
  name: Coolify Disable API
  phrasing_intents:
  - id: disable-api
    intent: Disable the API
    question: How do I turn off the API for everyone?
  phrasing_ops: 1
  slug: coolify-disable-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: The Enable API from Coolify — 1 operation(s) for enable.
  name: Coolify Enable API
  phrasing_intents:
  - id: enable-api
    intent: Enable the API
    question: How do I turn on the API for my organization?
  phrasing_ops: 1
  slug: coolify-enable-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: GitHub Apps
  name: Coolify GitHub Apps API
  phrasing_intents:
  - id: list-github-apps
    intent: List GitHub apps
    question: Which GitHub apps are registered in Coolify?
  - id: create-github-app
    intent: Register a GitHub app
    question: How do I register a new GitHub app?
  - id: load-repositories
    intent: List repositories for a GitHub app
    question: Which repositories does a GitHub app have access to?
  - id: load-branches
    intent: List branches of a GitHub repository
    question: What branches exist in a GitHub repository?
  - id: deleteGithubApp
    intent: Delete a GitHub app
    question: Can I delete a GitHub app that no application uses?
  - id: updateGithubApp
    intent: Update a GitHub app
    question: Can I change the webhook secret on an existing GitHub app?
  phrasing_ops: 6
  slug: coolify-github-apps-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: The Health API from Coolify — 1 operation(s) for health.
  name: Coolify Health API
  phrasing_intents:
  - id: healthcheck
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: coolify-health-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: Hetzner
  name: Coolify Hetzner API
  phrasing_intents:
  - id: get-hetzner-locations
    intent: List Hetzner datacenter locations
    question: Which Hetzner datacenters can I deploy servers into?
  - id: get-hetzner-server-types
    intent: List Hetzner server types
    question: What Hetzner server sizes are available?
  - id: get-hetzner-images
    intent: List Hetzner system images
    question: Which operating systems can I install on Hetzner?
  - id: get-hetzner-ssh-keys
    intent: List Hetzner SSH keys
    question: What SSH keys are stored in my Hetzner account?
  - id: create-hetzner-server
    intent: Create a Hetzner server
    question: How do I spin up a new Hetzner server through Coolify?
  phrasing_ops: 5
  slug: coolify-hetzner-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: The Mcp API from Coolify — 2 operation(s) for mcp.
  name: Coolify Mcp API
  phrasing_intents:
  - id: enable-mcp
    intent: Enable the MCP server endpoint
    question: How do I turn on the MCP server endpoint at /mcp?
  - id: disable-mcp
    intent: Disable the MCP server endpoint
    question: How do I turn off the MCP server endpoint at /mcp?
  phrasing_ops: 2
  slug: coolify-mcp-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: Private Keys
  name: Coolify Private Keys API
  phrasing_intents:
  - id: list-private-keys
    intent: List private keys
    question: Which private keys have I stored for SSH access?
  - id: create-private-key
    intent: Store a private key
    question: How do I store a new private key for a server?
  - id: update-private-key
    intent: Replace a stored private key
    question: Can I rotate a private key I already stored?
  - id: get-private-key-by-uuid
    intent: Get a private key by UUID
    question: How do I fetch one private key when I know its UUID?
  - id: delete-private-key-by-uuid
    intent: Delete a private key
    question: How do I delete a private key I no longer need?
  phrasing_ops: 5
  slug: coolify-private-keys-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: Projects
  name: Coolify Projects API
  phrasing_intents:
  - id: list-projects
    intent: List projects
    question: Which projects do I have?
  - id: create-project
    intent: Create a project
    question: How do I create a new project?
  - id: get-project-by-uuid
    intent: Get a project by UUID
    question: What are the details of a project?
  - id: delete-project-by-uuid
    intent: Delete a project
    question: How do I delete a project?
  - id: update-project-by-uuid
    intent: Update a project
    question: Can I rename a project?
  - id: get-environment-by-name-or-uuid
    intent: Get an environment by name or UUID
    question: What are the details of one environment?
  - id: get-environments
    intent: List environments in a project
    question: Which environments exist in a project?
  - id: create-environment
    intent: Create an environment in a project
    question: How do I add a new environment to a project?
  phrasing_ops: 9
  slug: coolify-projects-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: Resources
  name: Coolify Resources API
  phrasing_intents:
  - id: list-resources
    intent: List all resources
    question: What resources are available in my account?
  phrasing_ops: 1
  slug: coolify-resources-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: Scheduled Tasks
  name: Coolify Scheduled Tasks API
  phrasing_intents:
  - id: list-scheduled-tasks-by-application-uuid
    intent: List an application's scheduled tasks
    question: What cron tasks are scheduled on my application?
  - id: create-scheduled-task-by-application-uuid
    intent: Schedule a command on an application
    question: How do I run a cron command on my application?
  - id: delete-scheduled-task-by-application-uuid
    intent: Delete an application's scheduled task
    question: How do I remove a cron job from an application?
  - id: update-scheduled-task-by-application-uuid
    intent: Update an application's scheduled task
    question: Can I change the frequency of a cron job on an application?
  - id: list-scheduled-task-executions-by-application-uuid
    intent: List an application task's executions
    question: Did my scheduled task on an application run successfully?
  - id: list-scheduled-tasks-by-service-uuid
    intent: List a service's scheduled tasks
    question: What cron tasks are scheduled on my service?
  - id: create-scheduled-task-by-service-uuid
    intent: Schedule a recurring task
    question: How do I run a cron job on my Coolify service?
  - id: delete-scheduled-task-by-service-uuid
    intent: Delete a scheduled task
    question: Can I remove a scheduled job I no longer need?
  phrasing_ops: 10
  slug: coolify-scheduled-tasks-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: Servers
  name: Coolify Servers API
  phrasing_intents:
  - id: list-servers
    intent: List servers
    question: Which servers are set up in Coolify?
  - id: create-server
    intent: Create a server
    question: How do I add a new server to Coolify?
  - id: get-server-by-uuid
    intent: Get a server
    question: What IP and port does a particular server have?
  - id: delete-server-by-uuid
    intent: Delete a server
    question: How do I remove a server I no longer use?
  - id: update-server-by-uuid
    intent: Update a server
    question: How do I change a server's IP or port?
  - id: get-resources-by-server-uuid
    intent: List a server's resources
    question: What resources are running on a given server?
  - id: get-domains-by-server-uuid
    intent: List a server's domains
    question: Which domains are attached to a server?
  - id: validate-server-by-uuid
    intent: Validate a server
    question: Is a server reachable and its credentials correct?
  phrasing_ops: 8
  slug: coolify-servers-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: Services
  name: Coolify Services API
  phrasing_intents:
  - id: list-services
    intent: List all services
    question: Which services are running on my Coolify account?
  - id: create-service
    intent: Create a one-click or custom service
    question: How do I deploy a one-click app like Gitea or Calibre Web?
  - id: get-service-by-uuid
    intent: Get a service by UUID
    question: How do I look up one service's details from its UUID?
  - id: delete-service-by-uuid
    intent: Delete a service
    question: How do I remove a service I no longer need?
  - id: update-service-by-uuid
    intent: Update a service
    question: How do I rename a service or change its environment?
  - id: list-envs-by-service-uuid
    intent: List a service's environment variables
    question: Which environment variables are set on a service?
  - id: create-env-by-service-uuid
    intent: Add an environment variable to a service
    question: How do I add a new environment variable to a service?
  - id: update-env-by-service-uuid
    intent: Update one environment variable on a service
    question: How do I change the value of a single env var on a service?
  phrasing_ops: 17
  slug: coolify-services-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: Teams
  name: Coolify Teams API
  phrasing_intents:
  - id: list-teams
    intent: List all teams
    question: Which teams exist in my organization?
  - id: get-team-by-id
    intent: Get a team by ID
    question: How do I look up a team when I know its ID?
  - id: get-members-by-team-id
    intent: List a team's members
    question: Who are the members of a particular team?
  - id: get-current-team
    intent: Get my team
    question: Which team am I currently on?
  - id: get-current-team-members
    intent: List my team's members
    question: Who are the people on the team I'm signed in to?
  phrasing_ops: 5
  slug: coolify-teams-api
- baseURL: https://app.coolify.io/api/v1
  baseurl_source: declared
  description: The Version API from Coolify — 1 operation(s) for version.
  name: Coolify Version API
  phrasing_intents:
  - id: version
    intent: Get the Coolify version
    question: Which version of Coolify is my server running?
  phrasing_ops: 1
  slug: coolify-version-api
artifact_total: 61
collections:
- collection_type: open
  name: Coolify Applications API
  slug: open-coolify-applications-api
- collection_type: open
  name: Coolify Applications Cloud Tokens API
  slug: open-coolify-cloud-tokens-api
- collection_type: open
  name: Coolify Applications Databases API
  slug: open-coolify-databases-api
- collection_type: open
  name: Coolify Applications Deployments API
  slug: open-coolify-deployments-api
- collection_type: open
  name: Coolify Applications Disable API
  slug: open-coolify-disable-api
- collection_type: open
  name: Coolify Applications Enable API
  slug: open-coolify-enable-api
- collection_type: open
  name: Coolify Applications GitHub Apps API
  slug: open-coolify-github-apps-api
- collection_type: open
  name: Coolify Applications Health API
  slug: open-coolify-health-api
- collection_type: open
  name: Coolify Applications Hetzner API
  slug: open-coolify-hetzner-api
- collection_type: open
  name: Coolify Applications Mcp API
  slug: open-coolify-mcp-api
- collection_type: open
  name: Coolify Applications Private Keys API
  slug: open-coolify-private-keys-api
- collection_type: open
  name: Coolify Applications Projects API
  slug: open-coolify-projects-api
- collection_type: open
  name: Coolify Applications Resources API
  slug: open-coolify-resources-api
- collection_type: open
  name: Coolify Applications Scheduled Tasks API
  slug: open-coolify-scheduled-tasks-api
- collection_type: open
  name: Coolify Applications Servers API
  slug: open-coolify-servers-api
- collection_type: open
  name: Coolify Applications Services API
  slug: open-coolify-services-api
- collection_type: open
  name: Coolify Applications Teams API
  slug: open-coolify-teams-api
- collection_type: open
  name: Coolify Applications Version API
  slug: open-coolify-version-api
- collection_type: open
  name: Coolify
  slug: open-coolify
common:
- group: commercial
  href: https://artifacts.apis.io/coolify/plans/coolify-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coolify-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/coolify/capabilities/coolify-capability-edges.yml
  title: Coolify Business Capability Map
  type: CapabilityMap
  url: capabilities/coolify-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.coolify.io/
- group: agent
  href: https://artifacts.apis.io/coolify/agentic-access/coolify-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coolify-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coolify/security/coolify-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coolify-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coolify/authentication/coolify-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coolify-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coollabsio
- group: start
  title: ''
  type: Portal
  url: https://coolify.io/
- group: docs
  title: ''
  type: Documentation
  url: https://coolify.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://coolify.io/docs/installation
- group: start
  title: ''
  type: Login
  url: https://app.coolify.io/login
- group: start
  title: ''
  type: Signup
  url: https://app.coolify.io/register
- group: commercial
  title: ''
  type: Pricing
  url: https://coolify.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://coolify.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/coollabsio/coolify/releases
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coollabsio/coolify
- group: operate
  title: ''
  type: Support
  url: https://coolify.io/docs/contact
- group: operate
  title: ''
  type: Discord
  url: https://coolify.io/discord
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/coolifyio
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coollabsio
- group: other
  title: ''
  type: OpenCollective
  url: https://opencollective.com/coollabsio
- group: commercial
  title: ''
  type: License
  url: https://github.com/coollabsio/coolify/blob/main/LICENSE
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coolify.io/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coolify.io/legal/terms
- group: commercial
  title: ''
  type: Plans
  url: ''
- group: build
  title: Coolify CLI
  type: CLI
  url: https://github.com/coollabsio/coolify-cli
- group: other
  title: Sentinel
  type: Agent
  url: https://github.com/coollabsio/sentinel
- group: build
  title: Coolify Examples
  type: Examples
  url: https://github.com/coollabsio/coolify-examples
- group: docs
  title: Coolify Docs
  type: Documentation
  url: https://github.com/coollabsio/coolify-docs
- group: other
  title: Coolpack
  type: BuildPack
  url: https://github.com/coollabsio/coolpack
- group: commercial
  href: https://artifacts.apis.io/coolify/terms/coolify-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coolify-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/coolify/data-license/coolify-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coolify-data-license.yml
created: '2026-05-25'
description: Coolify is an open-source, self-hostable Platform-as-a-Service alternative to Vercel, Heroku, Netlify, and Railway. It lets you deploy static sites, APIs, full-stack applications, databases, and 280+ one-click services to any SSH-accessible server (VPS, bare-metal, Raspberry Pi, EC2, Hetzner, DigitalOcean) while keeping every configuration value, deployment, and dataset on infrastructure you own.
features:
- Apache-2.0 licensed, self-hostable PaaS
- One-line bash installer for any SSH-accessible Linux server
- Deploy from GitHub, GitLab, Bitbucket, Gitea, or any Git repo
- 280+ one-click services (databases, CMSes, analytics, observability)
- Native Docker and Docker Compose support
- Built-in databases - PostgreSQL, MySQL, MariaDB, MongoDB, Redis, KeyDB, Dragonfly, ClickHouse
- Automatic Let's Encrypt SSL certificates
- Scheduled database backups to any S3-compatible storage
- Pull-request preview deployments
- Real-time terminal access through the browser
- Team-based access control with role-based permissions
- Webhooks, notifications across Discord/Slack/Telegram/email
- REST API and CLI for full programmatic control
- GitHub App integration for private repositories
- Hetzner Cloud provisioning built in
- Free forever when self-hosted; managed cloud at app.coolify.io
finops:
- has_sources: true
  method: derived
  name: Coolify Finops
  primary_unit: base price (2 servers)
  service_category: ''
  slug: coolify-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coolify.png
layout: provider
modified: '2026-05-25'
name: Coolify
nav: Providers
network: true
overview: 'Coolify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Applications API, Cloud Tokens API, Databases API, and 16 more. Tagged areas include Platform-as-a-Service, Self-Hosting, Deployment, Open Source, and Containers.


  The Coolify catalog on APIs.io includes 1 Spectral governance ruleset.


  Coolify''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: Coolify Plans Pricing
  plan_count: 2
  slug: coolify-plans-pricing
- name: Coolify Price Estimates
  plan_count: 0
  slug: coolify-price-estimates
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Coolify API Rules
  rule_count: 62
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 10
  slug: coolify-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.04
  coverage:
    artifact_dirs: 22
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 13.6
    contract_quality: 63.9
    developer_ergonomics: 65.1
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 52.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coolify/coolify-2026-06-20T175004.png
security:
- kind: authentication
  name: Coolify Authentication
  slug: coolify-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Coolify Domain Security
  slug: coolify-domain-security
  summary_line: TLSv1.3 · DMARC
slug: coolify
tags:
- Platform-as-a-Service
- Self-Hosting
- Deployment
- Open Source
- Containers
- Docker
website: https://www.coolify.io/
---

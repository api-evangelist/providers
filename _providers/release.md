---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 1
  name: Release Agentic Access
  operation_count: 79
  slug: release-agentic-access
  summary_line: 79 operations · 35 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.release.com
  baseurl_source: declared
  description: The Accounts API from Release — 11 operation(s) for accounts.
  name: Release Accounts API
  phrasing_intents:
  - id: settings_accounts_create_or_update
    intent: Create or update an account's settings
    question: How do I save settings for an account?
  - id: settings_accounts_index
    intent: Get an account's settings
    question: What settings are configured for a given account?
  - id: settings_accounts_delete_all
    intent: Delete all settings for an account
    question: Can I wipe every setting from an account?
  - id: accounts_validate
    intent: Validate an account
    question: How do I check that an account is valid?
  - id: accounts_avatar
    intent: Set an account's avatar
    question: How do I upload a profile picture for an account?
  - id: accounts_resources
    intent: List resources for an account
    question: What resources does an account have?
  - id: accounts_invite_users
    intent: Invite users to an account
    question: How do I invite new people to an account?
  - id: accounts_index
    intent: List accounts
    question: Which accounts exist in the platform?
  phrasing_ops: 16
  slug: release-accounts-api
- baseURL: https://api.release.com
  baseurl_source: declared
  description: The Apps API from Release — 8 operation(s) for apps.
  name: Release Apps API
  phrasing_intents:
  - id: apps_clone
    intent: Clone an app
    question: How do I make a copy of an existing app?
  - id: apps_branches_and_tags
    intent: List an app's branches and tags
    question: Which branches and tags exist on an app?
  - id: apps_check_app_name
    intent: Check if an app name is available
    question: Is a particular app name still free?
  - id: apps_services
    intent: List an app's services
    question: What services does an app have?
  - id: apps_index
    intent: List all apps
    question: Which apps exist in my account?
  - id: apps_create
    intent: Create an app
    question: How do I create a new app?
  - id: apps_new
    intent: Get the new app form
    question: What does the new app form look like?
  - id: apps_edit
    intent: Get the edit app form
    question: What does the edit app form contain?
  phrasing_ops: 12
  slug: release-apps-api
- baseURL: https://api.release.com
  baseurl_source: declared
  description: The Builds API from Release — 5 operation(s) for builds.
  name: Release Builds API
  phrasing_intents:
  - id: builds_log
    intent: Download a build's log
    question: How do I see the build log for a failed build?
  - id: builds_rebuild
    intent: Rebuild a build
    question: How do I kick off a fresh build of a commit?
  - id: builds_cancel
    intent: Cancel a build
    question: How do I stop a build that is still running?
  - id: builds_index
    intent: List an app's builds
    question: Which builds have been run on an app?
  - id: builds_create
    intent: Create a build
    question: How do I trigger a new build of an app?
  - id: builds_show
    intent: Get a build
    question: What is the status of a particular build?
  phrasing_ops: 6
  slug: release-builds-api
- baseURL: https://api.release.com
  baseurl_source: declared
  description: The Clusters API from Release — 10 operation(s) for clusters.
  name: Release Clusters API
  phrasing_intents:
  - id: clusters_kubeconfig
    intent: Download a cluster's kubeconfig
    question: How do I get a kubeconfig file for a cluster to connect kubectl to it?
  - id: clusters_database_snapshots
    intent: List a cluster's database snapshots
    question: What database snapshots exist for my cluster?
  - id: clusters_verify
    intent: Verify a cluster
    question: How do I check that a cluster is healthy and reachable?
  - id: clusters_certificate
    intent: Generate a cluster certificate
    question: How do I generate a certificate for a cluster?
  - id: clusters_upgrade
    intent: Upgrade a cluster
    question: How do I upgrade a cluster to a newer version?
  - id: clusters_patch_refresh_node_groups
    intent: Refresh a cluster's node groups
    question: How do I force a cluster to refresh its node groups?
  - id: clusters_index
    intent: List clusters in an account
    question: Which clusters exist in my account?
  - id: clusters_create
    intent: Create a cluster
    question: How do I create a new cluster?
  phrasing_ops: 14
  slug: release-clusters-api
- baseURL: https://api.release.com
  baseurl_source: declared
  description: The Configs API from Release — 9 operation(s) for configs.
  name: Release Configs API
  phrasing_intents:
  - id: configs_validate
    intent: Validate a serialized config
    question: How do I check a serialized config for errors before saving it?
  - id: serialized_configs_index
    intent: List serialized configs for an environment
    question: Which serialized configs exist in a given environment?
  - id: serialized_configs_create
    intent: Create a serialized config for an environment
    question: How do I save a serialized config to an environment?
  - id: serialized_configs_show
    intent: Get a serialized config
    question: How do I fetch one serialized config by ID?
  - id: serialized_configs_latest_config
    intent: Get the latest app config for an environment
    question: What is the most recent app config deployed to an environment?
  - id: serialized_configs_latest_env_config
    intent: Get an environment's latest config
    question: What's the most recent environment config of my staging space?
  - id: serialized_configs_get_index
    intent: List serialized configs for an app
    question: Which serialized configs exist across all environments of an app?
  - id: serialized_configs_post_create
    intent: Create a serialized config for an app
    question: How do I create a serialized config at the app level?
  phrasing_ops: 11
  slug: release-configs-api
- baseURL: https://api.release.com
  baseurl_source: declared
  description: The Deploys API from Release — 5 operation(s) for deploys.
  name: Release Deploys API
  phrasing_intents:
  - id: pipelines_abort
    intent: Abort a pipeline deploy
    question: How do I stop a running deploy pipeline?
  - id: pipelines_index
    intent: List pipelines in a space
    question: Which pipelines are running in my staging space?
  - id: pipelines_create
    intent: Create a pipeline deploy
    question: How do I kick off a new deploy pipeline?
  - id: pipelines_show
    intent: Get a pipeline
    question: What is the status of one pipeline?
  - id: pipelines_get_index
    intent: List pipelines across an app
    question: Can I list all pipelines in an app regardless of environment?
  - id: pipelines_get_show
    intent: Get a pipeline across an app
    question: Can I fetch a pipeline by ID without naming an environment?
  phrasing_ops: 6
  slug: release-deploys-api
- baseURL: https://api.release.com
  baseurl_source: declared
  description: The Environments API from Release — 6 operation(s) for environments.
  name: Release Environments API
  phrasing_intents:
  - id: spaces_extend_expiration
    intent: Extend an ephemeral environment's expiration
    question: How do I keep an ephemeral environment alive a few more hours?
  - id: spaces_pause
    intent: Pause an ephemeral environment
    question: How do I pause a Space so it stops consuming resources?
  - id: spaces_resume
    intent: Resume a paused ephemeral environment
    question: How do I restart a Space I paused earlier?
  - id: spaces_override_schedule
    intent: Override an ephemeral environment's schedule
    question: How do I force an ephemeral environment to stay on regardless of its schedule?
  - id: spaces_index
    intent: List ephemeral environments
    question: What ephemeral environments exist for my app?
  - id: spaces_create
    intent: Create an ephemeral environment
    question: How do I spin up a new ephemeral environment for testing?
  - id: spaces_show
    intent: Get an ephemeral environment
    question: What are the details of one ephemeral environment?
  - id: spaces_destroy
    intent: Delete an ephemeral environment
    question: How do I tear down an ephemeral environment?
  phrasing_ops: 8
  slug: release-environments-api
- baseURL: https://api.release.com
  baseurl_source: declared
  description: The Instances API from Release — 2 operation(s) for instances.
  name: Release Instances API
  phrasing_intents:
  - id: instances_show
    intent: Get an ephemeral instance
    question: What is the status of a specific ephemeral instance?
  - id: instances_index
    intent: List ephemeral instances in a space
    question: Which ephemeral instances exist in my staging space?
  phrasing_ops: 2
  slug: release-instances-api
- baseURL: https://api.release.com
  baseurl_source: declared
  description: The Remote Development API from Release — 2 operation(s) for remote development.
  name: Release Remote Development API
  phrasing_intents:
  - id: remote_developments_kubeconfig
    intent: Download the kubeconfig for a remote dev session
    question: How do I get a kubeconfig file for a remote development session?
  - id: remote_developments_show
    intent: Get the remote development session
    question: Is there a remote development session open for my app's space?
  - id: remote_developments_destroy
    intent: Delete a remote development session
    question: How do I tear down a remote development session?
  - id: remote_developments_create
    intent: Start a remote development session
    question: How do I open a remote development session for a space?
  phrasing_ops: 4
  slug: release-remote-development-api
artifact_total: 29
collections:
- collection_type: open
  name: Release.com Platform Accounts API
  slug: open-release-accounts-api
- collection_type: open
  name: Release.com Platform Accounts Apps API
  slug: open-release-apps-api
- collection_type: open
  name: Release.com Platform Accounts Builds API
  slug: open-release-builds-api
- collection_type: open
  name: Release.com Platform Accounts Clusters API
  slug: open-release-clusters-api
- collection_type: open
  name: Release.com Platform Accounts Configs API
  slug: open-release-configs-api
- collection_type: open
  name: Release.com Platform Accounts Deploys API
  slug: open-release-deploys-api
- collection_type: open
  name: Release.com Platform Accounts Environments API
  slug: open-release-environments-api
- collection_type: open
  name: Release.com Platform Accounts Instances API
  slug: open-release-instances-api
- collection_type: open
  name: Release.com Platform Accounts Remote Development API
  slug: open-release-remote-development-api
common:
- group: commercial
  href: https://artifacts.apis.io/release/plans/release-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/release-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/release/capabilities/release-capability-edges.yml
  title: Release Business Capability Map
  type: CapabilityMap
  url: capabilities/release-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/release/overlays/release-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/release-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/release/security/release-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/release-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/release/security/release-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/release-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/release/security/release-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/release-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/release/agentic-access/release-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/release-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/release/authentication/release-authentication.yml
  title: ''
  type: Authentication
  url: authentication/release-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://release.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.release.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.release.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.release.com/reference-documentation/release-api.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.release.com/getting-started/quickstart.md
- group: operate
  title: ''
  type: Support
  url: mailto:hello@release.com
- group: company
  title: ''
  type: Blog
  url: https://release.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/releasehub-com
- group: commercial
  title: ''
  type: Pricing
  url: https://release.com/pricing
- group: start
  title: ''
  type: Login
  url: https://web.release.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://release.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://release.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.release.com/
- group: auth
  title: ''
  type: Security
  url: https://release.com/legal/security
- group: auth
  title: ''
  type: Compliance
  url: https://release.com/legal/security
- group: agent
  href: https://artifacts.apis.io/release/llms/release-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/release-llms.txt
- group: build
  href: https://artifacts.apis.io/release/packages/release-packages.yml
  title: ''
  type: Packages
  url: packages/release-packages.yml
- group: build
  href: https://artifacts.apis.io/release/cli/release-cli.yml
  title: ''
  type: CLI
  url: cli/release-cli.yml
- group: agent
  href: https://artifacts.apis.io/release/mcp/release-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/release-mcp.yml
- group: agent
  href: https://artifacts.apis.io/release/well-known/release-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/release-well-known.yml
- group: design
  href: https://artifacts.apis.io/release/conformance/release-conformance.yml
  title: ''
  type: Conformance
  url: conformance/release-conformance.yml
- group: design
  href: https://artifacts.apis.io/release/errors/release-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/release-problem-types.yml
- group: design
  href: https://artifacts.apis.io/release/lifecycle/release-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/release-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.release.com/reference-documentation/release-api/environments-api.md
- group: design
  href: https://artifacts.apis.io/release/conventions/release-conventions.yml
  title: ''
  type: Conventions
  url: conventions/release-conventions.yml
- group: design
  href: https://artifacts.apis.io/release/data-model/release-data-model.yml
  title: ''
  type: DataModel
  url: data-model/release-data-model.yml
- group: agent
  href: https://artifacts.apis.io/release/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/release/terms/release-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/release-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/release/privacy/release-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/release-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/release/compliance/release-compliance.yml
  title: ''
  type: Attestations
  url: compliance/release-compliance.yml
- group: other
  href: https://artifacts.apis.io/release/eligibility/release-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/release-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/release/ai-preferences/release-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/release-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/release/data-license/release-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/release-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/releasehub-com/skill-fixtures
created: '2026-07-17'
description: Release is a developer-tools platform that provisions on-demand, full-stack ephemeral environments inside your own AWS or GCP cloud accounts. Positioned as a Heroku replacement and a Vercel alternative for full-stack apps, Release turns a repository plus a .release.yaml (or Docker Compose) file into reproducible environments spun up per pull request, per branch, or on demand, with managed Kubernetes clusters, datasets, remote development, and a Release.ai AI sandbox. Teams automate it through a REST Platform API (accounts, apps, environments, deploys, clusters, builds), a GraphQL API, an AI Sandbox API, and a first-party CLI, all authenticated with X-User-Email and X-User-Token headers and described by a canonical OpenAPI contract at https://api.release.com/openapi.json.
finops:
- has_sources: true
  method: derived
  name: Release Finops
  primary_unit: ''
  service_category: ''
  slug: release-finops
  template: true
image: https://release.com/og/og-image.png
layout: provider
modified: '2026-07-21'
name: Release
nav: Providers
network: true
overview: 'Release publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Accounts API, Apps API, Builds API, and 6 more. Tagged areas include Company, Developer Tools, Ephemeral Environments, Platform Engineering, and Deployment.


  The Release catalog on APIs.io includes 1 Spectral governance ruleset.


  Release''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Release Plans Pricing
  plan_count: 1
  slug: release-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Release API Rules
  rule_count: 60
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 4
  slug: release-rules
score:
  band: strong
  composite: 63.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 58.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.21
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 60.0
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 63.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/release/release-2026-08-17T081509.png
security:
- kind: authentication
  name: Release Authentication
  slug: release-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Release Domain Security
  slug: release-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Release Vulnerability Disclosure
  slug: release-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Release Trust Center
  slug: release-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: Trigger a build and monitor a deploy
  slug: release-build-and-deploy
  url: https://artifacts.apis.io/release/skills/release-build-and-deploy.md
- name: Create an app and spin up an ephemeral environment
  slug: release-create-environment
  url: https://artifacts.apis.io/release/skills/release-create-environment.md
- name: Pause, resume, extend, and tear down an environment
  slug: release-manage-environment-lifecycle
  url: https://artifacts.apis.io/release/skills/release-manage-environment-lifecycle.md
slug: release
tags:
- Company
- Developer Tools
- Ephemeral Environments
- Platform Engineering
- Deployment
- Kubernetes
- Environments as a Service
- DevOps
- CI/CD
- AI Sandbox
website: https://release.com/
---

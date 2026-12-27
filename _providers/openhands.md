---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 2
  name: OpenHands Agentic Access
  operation_count: 43
  slug: openhands-agentic-access
  summary_line: 43 operations · 15 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Composable Python SDK for defining, running, and orchestrating agents locally or scaled to thousands in the cloud. Source at github.com/All-Hands-AI/agent-sdk.
  name: OpenHands Agent SDK
  slug: agent-sdk
- description: Command-line interface for running OpenHands agents with Claude, GPT, or any other LLM. Source at github.com/OpenHands/OpenHands-CLI.
  name: OpenHands CLI
  slug: cli
- description: Local React application with a REST API behind it for driving agents from the desktop. Shipped via Docker and the main OpenHands repo.
  name: OpenHands Local GUI REST API
  slug: local-gui-rest
- description: Hosted OpenHands platform at app.all-hands.dev with a free tier (Minimax model), GitHub/GitLab/Bitbucket integrations, and Slack/Jira/Linear connectors.
  name: OpenHands Cloud
  slug: cloud
- baseURL: https://app.all-hands.dev
  baseurl_source: spec
  description: The Add Git Providers API from OpenHands — 1 operation(s) for add git providers.
  name: OpenHands Add Git Providers API
  slug: openhands-add-git-providers-api
- baseURL: https://app.all-hands.dev
  baseurl_source: spec
  conformant_ops: 0
  description: The Alive API from OpenHands — 1 operation(s) for alive.
  name: OpenHands Alive API
  slug: openhands-alive-api
- baseURL: https://app.all-hands.dev
  baseurl_source: spec
  description: The Conversations API from OpenHands — 16 operation(s) for conversations.
  name: OpenHands Conversations API
  slug: openhands-conversations-api
- baseURL: https://app.all-hands.dev
  baseurl_source: spec
  conformant_ops: 0
  description: The Health API from OpenHands — 1 operation(s) for health.
  name: OpenHands Health API
  slug: openhands-health-api
- baseURL: https://app.all-hands.dev
  baseurl_source: spec
  description: The Options API from OpenHands — 4 operation(s) for options.
  name: OpenHands Options API
  slug: openhands-options-api
- baseURL: https://app.all-hands.dev
  baseurl_source: spec
  description: The Reset Settings API from OpenHands — 1 operation(s) for reset settings.
  name: OpenHands Reset Settings API
  slug: openhands-reset-settings-api
- baseURL: https://app.all-hands.dev
  baseurl_source: spec
  description: The Secrets API from OpenHands — 2 operation(s) for secrets.
  name: OpenHands Secrets API
  slug: openhands-secrets-api
- baseURL: https://app.all-hands.dev
  baseurl_source: spec
  description: The Settings API from OpenHands — 1 operation(s) for settings.
  name: OpenHands Settings API
  slug: openhands-settings-api
- baseURL: https://app.all-hands.dev
  baseurl_source: spec
  description: The Unset Provider Tokens API from OpenHands — 1 operation(s) for unset provider tokens.
  name: OpenHands Unset Provider Tokens API
  slug: openhands-unset-provider-tokens-api
- baseURL: https://app.all-hands.dev
  baseurl_source: spec
  description: The User API from OpenHands — 8 operation(s) for user.
  name: OpenHands User API
  slug: openhands-user-api
artifact_total: 48
collections:
- collection_type: open
  name: OpenHands Add Git Providers API
  slug: open-openhands-add-git-providers-api
- collection_type: open
  name: OpenHands Add Git Providers Alive API
  slug: open-openhands-alive-api
- collection_type: open
  name: OpenHands Add Git Providers Conversations API
  slug: open-openhands-conversations-api
- collection_type: open
  name: OpenHands Add Git Providers Health API
  slug: open-openhands-health-api
- collection_type: open
  name: OpenHands Add Git Providers Options API
  slug: open-openhands-options-api
- collection_type: open
  name: OpenHands Add Git Providers Reset Settings API
  slug: open-openhands-reset-settings-api
- collection_type: open
  name: OpenHands Add Git Providers Secrets API
  slug: open-openhands-secrets-api
- collection_type: open
  name: OpenHands Add Git Providers Settings API
  slug: open-openhands-settings-api
- collection_type: open
  name: OpenHands Add Git Providers Unset Provider Tokens API
  slug: open-openhands-unset-provider-tokens-api
- collection_type: open
  name: OpenHands Add Git Providers User API
  slug: open-openhands-user-api
- collection_type: open
  name: OpenHands
  slug: open-openhands
common:
- group: commercial
  href: https://artifacts.apis.io/openhands/plans/openhands-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openhands-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openhands/rate-limits/openhands-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openhands-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openhands/finops/openhands-finops.yml
  title: ''
  type: FinOps
  url: finops/openhands-finops.yml
- group: other
  href: https://artifacts.apis.io/openhands/capabilities/openhands-capability-edges.yml
  title: OpenHands Business Capability Map
  type: CapabilityMap
  url: capabilities/openhands-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openhands/agentic-access/openhands-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openhands-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openhands/security/openhands-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openhands-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openhands/security/openhands-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openhands-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openhands/authentication/openhands-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openhands-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.openhands.dev/
- group: start
  title: ''
  type: Portal
  url: https://app.all-hands.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openhands.dev/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.openhands.dev/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openhands.dev/usage/getting-started
- group: build
  title: ''
  type: SDKs
  url: https://docs.openhands.dev/sdk
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/OpenHands/OpenHands
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/All-Hands-AI/OpenHands
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/All-Hands-AI/agent-sdk
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/OpenHands/OpenHands-CLI
- group: operate
  title: ''
  type: RoadMap
  url: https://github.com/orgs/openhands/projects/1
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenHands
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/All-Hands-AI
- group: operate
  title: ''
  type: Slack
  url: https://dub.sh/openhands
- group: operate
  title: ''
  type: Contact
  url: https://www.openhands.dev/contact
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/OpenHands
- group: company
  title: ''
  type: Blog
  url: https://www.openhands.dev/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openhands.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openhands.dev/terms
- group: company
  title: ''
  type: X (Twitter)
  url: https://x.com/OpenHandsDev
- group: commercial
  title: ''
  type: License
  url: https://github.com/OpenHands/OpenHands/blob/main/LICENSE
- group: commercial
  href: https://artifacts.apis.io/openhands/terms/openhands-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openhands-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openhands/privacy/openhands-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openhands-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/openhands/data-license/openhands-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openhands-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openhands/SkillRefiner
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openhands/OpenHands
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openhands/software-agent-sdk
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openhands/oss-agent-canvas
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openhands/docs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openhands/skin-datadog-monitor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/openhands/skin-linear-admin
created: '2026-05-23'
description: OpenHands (by All Hands AI, formerly OpenDevin) is an open-source autonomous coding agent platform. Ships as a Python Agent SDK, CLI, local GUI with a REST API, Docker images, and a hosted cloud at app.all-hands.dev plus a self-hosted Kubernetes Enterprise tier. Core code is MIT licensed at github.com/OpenHands/OpenHands with 75K+ stars.
features:
- Open-source autonomous coding agent under MIT license
- Python Agent SDK for embedding agents into custom apps
- CLI for terminal-based agent pair programming
- Local desktop GUI with REST API
- Docker images for one-command local deploy
- Hosted cloud with free tier (Minimax model)
- Self-hosted Enterprise on Kubernetes in private VPC
- Works with Claude, GPT, and any LLM provider
- GitHub, GitLab, Bitbucket integrations
- Slack, Jira, Linear connectors (Cloud/Enterprise)
- Multi-user RBAC for Enterprise
- Conversation sharing and collaboration
- Sandboxed, auditable execution environments
- 75K+ GitHub stars, 9.5K+ forks, 100+ releases
- Use cases include vuln scanning, PR review, legacy migration, incident triage, test expansion, docs automation
finops:
- has_sources: false
  method: generated
  name: OpenHands Finops
  primary_unit: ''
  service_category: API
  slug: openhands-finops
  template: true
image: https://www.openhands.dev/og-image.png
layout: provider
modified: '2026-05-23'
name: OpenHands
nav: Providers
network: true
overview: 'OpenHands publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Add Git Providers API, Alive API, Conversations API, and 11 more. Tagged areas include Artificial Intelligence, Agents, Autonomous, Open Source, and Developer Tools.


  The OpenHands catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenHands'' developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, and 34 more developer resources.'
plans:
- name: OpenHands Plans Pricing
  plan_count: 1
  slug: openhands-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: OpenHands Rate Limits
  slug: openhands-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: OpenHands API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 5
  slug: openhands-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.5
  coverage:
    artifact_dirs: 23
    catalog_earned: 35.5
    catalog_earned_first_party: 0.0
    catalog_gap: 79.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 13.6
    contract_quality: 58.9
    developer_ergonomics: 62.1
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openhands/openhands-2026-06-20T191005.png
security:
- kind: authentication
  name: OpenHands Authentication
  slug: openhands-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenHands Domain Security
  slug: openhands-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OpenHands Vulnerability Disclosure
  slug: openhands-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: openhands
tags:
- Artificial Intelligence
- Agents
- Autonomous
- Open Source
- Developer Tools
- Software Engineering
- Code Generation
website: https://www.openhands.dev/
---

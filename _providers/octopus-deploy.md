---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Octopus Deploy Agentic Access
  operation_count: 6
  slug: octopus-deploy-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: REST API exposing projects, environments, releases, deployments, runbooks, accounts, certificates, tenants, variables, packages, and tasks managed by an Octopus Deploy server or Octopus Cloud instance
  name: Octopus Deploy REST API
  slug: rest-api
- baseURL: https://your-octopus.example/api
  baseurl_source: declared
  description: The Accounts API from Octopus Deploy — 1 operation(s) for accounts.
  name: Octopus Deploy Accounts API
  phrasing_intents:
  - id: getSpaces1Accounts
    intent: List accounts in the default space
    question: What accounts are defined in the default space?
  phrasing_ops: 1
  slug: octopus-deploy-accounts-api
- baseURL: https://your-octopus.example/api
  baseurl_source: declared
  description: The Environments API from Octopus Deploy — 1 operation(s) for environments.
  name: Octopus Deploy Environments API
  phrasing_intents:
  - id: getSpaces1Environments
    intent: List environments in the default space
    question: What environments are defined in my default space?
  phrasing_ops: 1
  slug: octopus-deploy-environments-api
- baseURL: https://your-octopus.example/api
  baseurl_source: declared
  description: The Feeds API from Octopus Deploy — 1 operation(s) for feeds.
  name: Octopus Deploy Feeds API
  phrasing_intents:
  - id: getFeeds
    intent: List package feeds
    question: Which package feeds are configured in Octopus Deploy?
  phrasing_ops: 1
  slug: octopus-deploy-feeds-api
- baseURL: https://your-octopus.example/api
  baseurl_source: declared
  description: The Machines API from Octopus Deploy — 1 operation(s) for machines.
  name: Octopus Deploy Machines API
  phrasing_intents:
  - id: getSpaces1Machines
    intent: List deployment targets in the default space
    question: Which deployment targets are registered in the default space?
  phrasing_ops: 1
  slug: octopus-deploy-machines-api
- baseURL: https://your-octopus.example/api
  baseurl_source: declared
  description: The Projects API from Octopus Deploy — 1 operation(s) for projects.
  name: Octopus Deploy Projects API
  phrasing_intents:
  - id: getSpaces1Projects
    intent: List projects in the default space
    question: What projects are in the default space?
  phrasing_ops: 1
  slug: octopus-deploy-projects-api
- baseURL: https://your-octopus.example/api
  baseurl_source: declared
  description: The Root API from Octopus Deploy — 1 operation(s) for root.
  name: Octopus Deploy Root API
  phrasing_intents:
  - id: getRoot
    intent: Get the API root hypermedia document
    question: Where do I start when calling the Octopus Deploy REST API?
  phrasing_ops: 1
  slug: octopus-deploy-root-api
artifact_total: 26
collections:
- collection_type: open
  name: Octopus Deploy REST Accounts API
  slug: open-octopus-deploy-accounts-api
- collection_type: open
  name: Octopus Deploy REST Accounts Environments API
  slug: open-octopus-deploy-environments-api
- collection_type: open
  name: Octopus Deploy REST Accounts Feeds API
  slug: open-octopus-deploy-feeds-api
- collection_type: open
  name: Octopus Deploy REST Accounts Machines API
  slug: open-octopus-deploy-machines-api
- collection_type: open
  name: Octopus Deploy REST Accounts Projects API
  slug: open-octopus-deploy-projects-api
- collection_type: open
  name: Octopus Deploy REST Accounts Root API
  slug: open-octopus-deploy-root-api
- collection_type: open
  name: Octopus Deploy REST API
  slug: open-octopus-deploy
common:
- group: auth
  href: https://artifacts.apis.io/octopus-deploy/well-known/octopus-deploy-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/octopus-deploy-status-security.txt
- group: operate
  href: https://artifacts.apis.io/octopus-deploy/rate-limits/octopus-deploy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/octopus-deploy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/octopus-deploy/plans/octopus-deploy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/octopus-deploy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/octopus-deploy/rules/octopus-deploy-rules.yml
  title: ''
  type: Spectral
  url: rules/octopus-deploy-rules.yml
- group: build
  href: https://artifacts.apis.io/octopus-deploy/cli/octopus-deploy-cli.yml
  title: ''
  type: CLI
  url: cli/octopus-deploy-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://octopus.com/company/trust
- group: design
  href: https://artifacts.apis.io/octopus-deploy/conformance/octopus-deploy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/octopus-deploy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/octopus-deploy/llms/octopus-deploy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/octopus-deploy-llms.txt
- group: auth
  href: https://artifacts.apis.io/octopus-deploy/well-known/octopus-deploy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/octopus-deploy-security.txt
- group: agent
  href: https://artifacts.apis.io/octopus-deploy/well-known/octopus-deploy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/octopus-deploy-well-known.yml
- group: other
  href: https://artifacts.apis.io/octopus-deploy/hosts/octopus-deploy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/octopus-deploy-hosts.yml
- group: build
  href: https://artifacts.apis.io/octopus-deploy/packages/octopus-deploy-packages.yml
  title: ''
  type: Packages
  url: packages/octopus-deploy-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://octopus.com/lp/confirm/terms-updates-confirmation
- group: operate
  title: ''
  type: StatusPage
  url: https://status.octopus.com/
- group: auth
  title: ''
  type: Security
  url: https://octopus.com/devops/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://octopus.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://octopus.com/news
- group: other
  title: ''
  type: Leadership
  url: https://octopus.com/devops/reading-list/leadership/
- group: operate
  title: ''
  type: ChangeLog
  url: https://octopus.com/docs/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://octopus.com/docs/octopus-ai/claude-agent-step/getting-started
- group: agent
  href: https://artifacts.apis.io/octopus-deploy/agentic-access/octopus-deploy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/octopus-deploy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/octopus-deploy/security/octopus-deploy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/octopus-deploy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/octopus-deploy/security/octopus-deploy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/octopus-deploy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/octopus-deploy/security/octopus-deploy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/octopus-deploy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/octopus-deploy/authentication/octopus-deploy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/octopus-deploy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/octopus-deploy/scopes/octopus-deploy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/octopus-deploy-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/octopus-deploy
- group: company
  title: ''
  type: Website
  url: https://octopus.com
- group: docs
  title: ''
  type: Documentation
  url: https://octopus.com/docs
- group: docs
  title: ''
  type: API Documentation
  url: https://octopus.com/docs/octopus-rest-api
- group: commercial
  title: ''
  type: Pricing
  url: https://octopus.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://octopus.com/start
- group: operate
  title: ''
  type: Support
  url: https://octopus.com/support
- group: company
  title: ''
  type: Blog
  url: https://octopus.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OctopusDeploy
- group: build
  title: ''
  type: CLI
  url: https://github.com/OctopusDeploy/cli
- group: build
  title: ''
  type: SDKs
  url: https://github.com/OctopusDeploy/OctopusClients
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/OctopusDeploy/mcp-server
- group: agent
  title: ''
  type: LlmsText
  url: https://octopus.com/llms.txt
- group: other
  href: https://artifacts.apis.io/octopus-deploy/capabilities/octopus-deploy-capability-edges.yml
  title: Octopus Deploy Business Capability Map
  type: CapabilityMap
  url: capabilities/octopus-deploy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/octopus-deploy/privacy/octopus-deploy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/octopus-deploy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/octopus-deploy/compliance/octopus-deploy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/octopus-deploy-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/octopusdeploy/OctopusTentacle
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/octopusdeploy/github-agent-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/octopusdeploy/octopus-claude-plugins
coverage:
  checked: '2026-10-04'
  detail: Documentation pages exist but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://octopus.com/docs/octopus-rest-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-11'
description: Octopus Deploy is a continuous delivery and release orchestration platform for managing deployments across development, test, and production environments to virtual machines, containers, Kubernetes, and cloud services. The platform handles environments, tenants, runbooks, release promotion, and approvals for both regulated and high-velocity teams. The Octopus REST API provides programmatic access to projects, environments, releases, deployments, runbooks, variables, accounts, and tasks via API-key authentication.
finops:
- has_sources: true
  method: derived
  name: Octopus Deploy Finops
  primary_unit: subscription
  service_category: ''
  slug: octopus-deploy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/octopus-deploy.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Octopus Deploy
nav: Providers
network: true
overview: 'Octopus Deploy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Accounts API, Environments API, Feeds API, and 4 more. Tagged areas include DevOps, Continuous Delivery, Deployment Automation, Release Management, and Runbooks.


  The Octopus Deploy catalog on APIs.io includes 1 Spectral governance ruleset.


  Octopus Deploy''s developer surface includes CLI, changelog, getting-started guide, authentication, documentation, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Octopus Deploy Plans Pricing
  plan_count: 3
  slug: octopus-deploy-plans-pricing
- name: Octopus Deploy Price Estimates
  plan_count: 0
  slug: octopus-deploy-price-estimates
random_paper: 39
rate_limits:
- limit_count: 2
  name: Octopus Deploy Rate Limits
  slug: octopus-deploy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Octopus Deploy API Rules
  rule_count: 11
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 1
  slug: octopus-deploy-rules
scopes:
- name: Octopus Deploy Scopes
  scope_count: 1
  slug: octopus-deploy-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: exemplar
  composite: 67.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 63.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.73
  coverage:
    artifact_dirs: 34
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 46.0
    developer_ergonomics: 65.6
    discoverability: 87.5
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 67.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/octopus-deploy/octopus-deploy-2026-06-20T190613.png
security:
- kind: authentication
  name: Octopus Deploy Authentication
  slug: octopus-deploy-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Octopus Deploy Domain Security
  slug: octopus-deploy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Octopus Deploy Vulnerability Disclosure
  slug: octopus-deploy-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Octopus Deploy Trust Center
  slug: octopus-deploy-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: octopus-deploy
tags:
- DevOps
- Continuous Delivery
- Deployment Automation
- Release Management
- Runbooks
- CI/CD
- Developer Tools
- Australia
website: https://octopus.com
---

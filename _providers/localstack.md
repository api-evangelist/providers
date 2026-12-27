---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: LocalStack Agentic Access
  operation_count: 27
  slug: localstack-agentic-access
  summary_line: 27 operations · 8 acting
api_count: 1
apis:
- baseURL: http://localhost.localstack.cloud:4566
  baseurl_source: declared
  description: The Aws API from LocalStack — 11 operation(s) for aws.
  name: LocalStack Aws API
  phrasing_intents:
  - id: receive_message
    intent: Receive messages from an SQS queue
    question: How do I pull messages from an SQS queue?
  - id: list_all_sqs_messages
    intent: List all messages in an SQS queue
    question: How do I see every message in an SQS queue without touching them?
  - id: get_cloudwatch_metrics
    intent: Get raw CloudWatch metrics
    question: How do I fetch raw CloudWatch metrics for my resources?
  - id: delete_ddb_expired_items
    intent: Delete expired items from DynamoDB TTL tables
    question: How do I clean up expired items from a DynamoDB table with TTL?
  - id: trigger_event_bridge_rule
    intent: Trigger a scheduled EventBridge rule
    question: How do I fire a scheduled EventBridge rule on demand?
  - id: get_lambda_init
    intent: Get the Lambda runtime init binary
    question: Where do I download the Lambda runtime init binary?
  - id: get_lambda_runtimes
    intent: List available Lambda runtimes
    question: Which Lambda runtimes are available?
  - id: discard_ses_messages
    intent: Discard sent SES messages
    question: How do I clear out sent SES messages?
  phrasing_ops: 15
  slug: localstack-aws-api
- baseURL: http://localhost.localstack.cloud:4566
  baseurl_source: declared
  description: The localstack API from LocalStack — 8 operation(s) for localstack.
  name: LocalStack API
  phrasing_intents:
  - id: get_config
    intent: Get the LocalStack configuration
    question: What LocalStack configuration options are available?
  - id: update_config_option
    intent: Update a LocalStack configuration option
    question: How do I change a LocalStack configuration setting?
  - id: get_diagnostics
    intent: Get a LocalStack diagnostics report
    question: What diagnostics does LocalStack report?
  - id: get_features_and_services
    intent: List LocalStack features and AWS services
    question: Which AWS services does LocalStack support?
  - id: health
    intent: Check the LocalStack session health
    question: Is the LocalStack session up?
  - id: manage_session
    intent: Restart or terminate the LocalStack session
    question: How do I restart the LocalStack session?
  - id: store_data
    intent: Store data in LocalStack's in-memory state
    question: Can I store arbitrary data in LocalStack's in-memory state?
  - id: get_session_info
    intent: Get information about the current LocalStack session
    question: What session info does LocalStack report?
  phrasing_ops: 12
  slug: localstack-localstack-api
artifact_total: 18
collections:
- collection_type: open
  name: LocalStack REST API for Community Aws API
  slug: open-localstack-aws-api
- collection_type: open
  name: REST API for Community Aws localstack API
  slug: open-localstack-localstack-api
common:
- group: commercial
  href: https://artifacts.apis.io/localstack/plans/localstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/localstack-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.localstack.cloud/rss.xml
- group: other
  href: https://artifacts.apis.io/localstack/capabilities/localstack-capability-edges.yml
  title: LocalStack Business Capability Map
  type: CapabilityMap
  url: capabilities/localstack-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/localstack/overlays/localstack-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/localstack-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.localstack.cloud/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.localstack.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.localstack.cloud/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.localstack.cloud/references/internal-endpoints/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.localstack.cloud/aws/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://blog.localstack.cloud/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/localstack
- group: operate
  title: ''
  type: Support
  url: https://www.localstack.cloud/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.localstack.cloud/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.localstack.cloud/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.localstack.cloud/legal/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.localstack.cloud/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.localstack.cloud
- group: operate
  href: https://artifacts.apis.io/localstack/changelog/localstack-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/localstack-changelog.yml
- group: build
  href: https://artifacts.apis.io/localstack/packages/localstack-packages.yml
  title: ''
  type: Packages
  url: packages/localstack-packages.yml
- group: build
  href: https://artifacts.apis.io/localstack/packages/localstack-packages.yml
  title: ''
  type: SDKs
  url: packages/localstack-packages.yml
- group: build
  href: https://artifacts.apis.io/localstack/cli/localstack-cli.yml
  title: ''
  type: CLI
  url: cli/localstack-cli.yml
- group: agent
  href: https://artifacts.apis.io/localstack/mcp/localstack-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/localstack-mcp.yml
- group: agent
  href: https://artifacts.apis.io/localstack/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/localstack/well-known/localstack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/localstack-well-known.yml
- group: other
  href: https://artifacts.apis.io/localstack/well-known/localstack-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/localstack-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/localstack/llms/localstack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/localstack-llms.txt
- group: auth
  href: https://artifacts.apis.io/localstack/authentication/localstack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/localstack-authentication.yml
- group: design
  href: https://artifacts.apis.io/localstack/conventions/localstack-conventions.yml
  title: ''
  type: Conventions
  url: conventions/localstack-conventions.yml
- group: design
  href: https://artifacts.apis.io/localstack/errors/localstack-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/localstack-problem-types.yml
- group: design
  href: https://artifacts.apis.io/localstack/conformance/localstack-conformance.yml
  title: ''
  type: Conformance
  url: conformance/localstack-conformance.yml
- group: design
  href: https://artifacts.apis.io/localstack/lifecycle/localstack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/localstack-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/localstack/data-model/localstack-data-model.yml
  title: ''
  type: DataModel
  url: data-model/localstack-data-model.yml
- group: agent
  href: https://artifacts.apis.io/localstack/agentic-access/localstack-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/localstack-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/localstack/security/localstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localstack-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/localstack/terms/localstack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/localstack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/localstack/privacy/localstack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/localstack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/localstack/eligibility/localstack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/localstack-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/localstack/ai-preferences/localstack-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/localstack-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/localstack/data-license/localstack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/localstack-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/localstack/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/localstack/localstack-cursor-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.localstack.cloud/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://localstack.cloud/.well-known/agent-skills/index.json
created: '2026-07-17'
description: LocalStack is a cloud service emulator that runs in a single container on your laptop or in your CI environment, providing a local test and mocking framework for developing cloud applications against AWS, Snowflake, and Azure without provisioning real infrastructure. It ships a CLI, a Docker image, IaC integrations (Terraform, CDK, SAM, CloudFormation, Pulumi), an official MCP server and Agent Skills, and a local REST API for diagnostics, health checks, service introspection, and retrospective access to emulated AWS resources (SES, SNS, SQS, Lambda, DynamoDB, EventBridge, CloudWatch). Backed by GGV Capital.
finops:
- has_sources: true
  method: derived
  name: LocalStack Finops
  primary_unit: license
  service_category: ''
  slug: localstack-finops
  template: false
image: https://github.com/localstack.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 11 tools listed.
  name: LocalStack MCP Server
  slug: io-github-localstack-localstack-mcp-server
modified: '2026-10-06'
name: LocalStack
nav: Providers
network: true
overview: 'LocalStack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Aws API, and 1 more. Tagged areas include Company, Developer Tools, Cloud, Amazon Web Services, and Emulator.


  The LocalStack catalog on APIs.io includes 1 Spectral governance ruleset.


  LocalStack''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 36 more developer resources.'
plans:
- name: LocalStack Plans Pricing
  plan_count: 8
  slug: localstack-plans-pricing
- name: LocalStack Price Estimates
  plan_count: 0
  slug: localstack-price-estimates
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: LocalStack API Rules
  rule_count: 45
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 3
  slug: localstack-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.05
  coverage:
    artifact_dirs: 39
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 43.7
    developer_ergonomics: 79.1
    discoverability: 63.3
    operational_transparency: 33.3
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/localstack/localstack-2026-07-25T225424.png
security:
- kind: authentication
  name: LocalStack Authentication
  slug: localstack-authentication
  summary_line: none/auth-token · 2 schemes
- kind: domain-security
  name: LocalStack Domain Security
  slug: localstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: localstack-extensions
  slug: localstack-extensions
  url: https://artifacts.apis.io/localstack/skills/localstack-extensions.md
- name: localstack-deploy
  slug: localstack-iac-deployment
  url: https://artifacts.apis.io/localstack/skills/localstack-iac-deployment.md
- name: localstack-iam
  slug: localstack-iam-policy-analyzer
  url: https://artifacts.apis.io/localstack/skills/localstack-iam-policy-analyzer.md
- name: localstack
  slug: localstack-lifecycle
  url: https://artifacts.apis.io/localstack/skills/localstack-lifecycle.md
- name: localstack-logs
  slug: localstack-logs-analysis
  url: https://artifacts.apis.io/localstack/skills/localstack-logs-analysis.md
- name: localstack-state
  slug: localstack-state-management
  url: https://artifacts.apis.io/localstack/skills/localstack-state-management.md
slug: localstack
tags:
- Company
- Developer Tools
- Cloud
- Amazon Web Services
- Emulator
- Testing
- DevOps
- Serverless
- Infrastructure
website: https://www.localstack.cloud/
---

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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.tryterracotta.com
  baseurl_source: declared
  description: Standalone REST access to Terracotta's analysis commands (summary, code review, plan, cost, guardrails, drift, conflict, blast radius, dependencies, architecture, IAM and the Kubernetes equivalents) w
  name: Terracotta Public API
  slug: terracotta-ai-api
artifact_total: 16
common:
- group: operate
  href: https://artifacts.apis.io/terracotta-ai/rate-limits/terracotta-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/terracotta-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/terracotta-ai/plans/terracotta-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/terracotta-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/terracotta-ai/rules/terracotta-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/terracotta-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/terracotta-ai/json-ld/terracotta-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/terracotta-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/terracotta-ai/vocabulary/terracotta-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/terracotta-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/terracotta-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/terracotta-ai/data-model/terracotta-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/terracotta-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/terracotta-ai/cli/terracotta-ai-cli.yml
  title: ''
  type: CLI
  url: cli/terracotta-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/terracotta-ai/changelog/terracotta-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/terracotta-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/terracotta-ai/conventions/terracotta-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/terracotta-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://tryterracotta.com/trust/
- group: auth
  href: https://artifacts.apis.io/terracotta-ai/security/terracotta-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/terracotta-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/terracotta-ai/authentication/terracotta-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terracotta-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/terracotta-ai/lifecycle/terracotta-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/terracotta-ai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tryterracotta.com/
- group: design
  href: https://artifacts.apis.io/terracotta-ai/lifecycle/terracotta-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/terracotta-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/terracotta-ai/errors/terracotta-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/terracotta-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/terracotta-ai/conformance/terracotta-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/terracotta-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/terracotta-ai/overlays/terracotta-ai-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/terracotta-ai-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/terracotta-ai/llms/terracotta-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terracotta-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/terracotta-ai/hosts/terracotta-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/terracotta-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/terracotta-ai/integrations/terracotta-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/terracotta-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/terracotta-ai/vendors/terracotta-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/terracotta-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/terracotta-ai/security/terracotta-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terracotta-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryterracotta.com
- group: docs
  title: ''
  type: Documentation
  url: https://tryterracotta.com/docs/overview/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://tryterracotta.com/docs/api/endpoints/
- group: start
  title: ''
  type: GettingStarted
  url: https://tryterracotta.com/docs/overview/getting-started/
- group: operate
  title: ''
  type: ChangeLog
  url: https://tryterracotta.com/docs/changelog/changelog/
- group: company
  title: ''
  type: Blog
  url: https://tryterracotta.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/enfraxyz
- group: commercial
  title: ''
  type: Pricing
  url: https://tryterracotta.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryterracotta.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryterracotta.com/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tryterracotta.com/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://tryterracotta.com/privacy/
created: '2026-12-21'
description: Terracotta AI, built by Enfra, Inc., is an AI-powered infrastructure review platform for platform teams that analyzes every Terraform, Terragrunt, OpenTofu and Kubernetes pull request on GitHub and GitLab, running checks for cost estimation, drift detection, security and IAM analysis, plain-English guardrail enforcement, blast radius and AI code review before code is merged. It publishes a documented public REST API under api.tryterracotta.com/v1/tc/ and a tc CLI built on it. It is backed by Y Combinator.
image: https://tryterracotta.com/meta.png
json_schemas:
- name: PostTcConversationsIdMessagesResponse
  property_count: 4
  slug: terracotta-ai-post-tc-conversations-id-messages-response
- name: PostV1TcArchitectureRequest
  property_count: 2
  slug: terracotta-ai-post-v1-tc-architecture-request
- name: PostV1TcBlastRadiusRequest
  property_count: 3
  slug: terracotta-ai-post-v1-tc-blast-radius-request
- name: PostV1TcCostRequest
  property_count: 4
  slug: terracotta-ai-post-v1-tc-cost-request
- name: PostV1TcDriftRequest
  property_count: 2
  slug: terracotta-ai-post-v1-tc-drift-request
- name: PostV1TcK8SGuardRequest
  property_count: 2
  slug: terracotta-ai-post-v1-tc-k8-sguard-request
jsonld:
- class_count: 82
  name: Terracotta Ai Context
  property_count: 25
  slug: terracotta-ai-context
layout: provider
modified: '2026-12-24'
name: Terracotta AI
nav: Providers
network: true
overview: 'Terracotta AI is listed with 1 API on the [APIs.io](https://apis.io/) network: Terracotta Public API. Tagged areas include Company, Infrastructure as Code, Terraform, Kubernetes, and DevOps.


  The Terracotta AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Terracotta AI''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, engineering blog, and 29 more developer resources.'
plans:
- name: Terracotta AI Plans Pricing
  plan_count: 2
  slug: terracotta-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Terracotta AI Rate Limits
  slug: terracotta-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Terracotta AI API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 3
  slug: terracotta-ai-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    base: 48.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.29
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 69.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Terracotta AI Authentication
  slug: terracotta-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Terracotta AI Domain Security
  slug: terracotta-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Terracotta AI Trust Center
  slug: terracotta-ai-trust-center
  summary_line: SOC 2 Type I, SOC 2 Type II, HIPAA
skill_count: 2
skills:
- name: terracotta-ai-manage-api-keys
  slug: terracotta-ai-manage-api-keys
  url: https://artifacts.apis.io/terracotta-ai/skills/terracotta-ai-manage-api-keys.md
- name: terracotta-ai-review-terraform-change
  slug: terracotta-ai-review-terraform-change
  url: https://artifacts.apis.io/terracotta-ai/skills/terracotta-ai-review-terraform-change.md
slug: terracotta-ai
tags:
- Company
- Infrastructure as Code
- Terraform
- Kubernetes
- DevOps
- Cloud Cost Management
- Security
- Artificial Intelligence
- Code Review
website: https://tryterracotta.com
---

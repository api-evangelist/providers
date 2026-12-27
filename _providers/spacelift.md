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
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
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
  score: 27.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Spacelift Agentic Access
  operation_count: 1
  slug: spacelift-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Spacelift exposes a GraphQL API for programmatic control of all platform resources including stacks, runs, policies, contexts, worker pools, modules, and blueprints. Authentication uses JWT tokens obt
  name: Spacelift GraphQL API
  slug: spacelift-graphql
- baseURL: https://{account}.app.spacelift.io/graphql
  baseurl_source: declared
  description: Spacelift GraphQL endpoint
  name: Spacelift Graph QL API
  phrasing_intents:
  - id: executeGraphQL
    intent: Run a GraphQL query or mutation
    question: How do I read a stack's status with a GraphQL query?
  phrasing_ops: 1
  slug: spacelift-graph-ql-api
artifact_total: 19
collections:
- collection_type: postman
  name: Spacelift GraphQL API
  slug: postman-spacelift-graphql-api
- collection_type: open
  name: Spacelift GraphQL API
  slug: open-spacelift-graphql-api
- collection_type: open
  name: Spacelift GraphQL API
  slug: open-spacelift
common:
- group: commercial
  href: https://artifacts.apis.io/spacelift/plans/spacelift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spacelift-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spacelift/rate-limits/spacelift-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spacelift-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spacelift/finops/spacelift-finops.yml
  title: ''
  type: FinOps
  url: finops/spacelift-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/spacelift-io/spacectl/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/spacelift-io/spacectl/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/spacelift-io/spacectl/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/spacelift-io/spacectl/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/spacelift/overview
- group: agent
  href: https://artifacts.apis.io/spacelift/agentic-access/spacelift-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spacelift-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spacelift/security/spacelift-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/spacelift-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/spacelift/security/spacelift-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spacelift-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spacelift/security/spacelift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spacelift-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spacelift/authentication/spacelift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spacelift-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spacelift-io
- group: company
  title: ''
  type: Website
  url: https://spacelift.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spacelift.io/
- group: docs
  title: ''
  type: GraphQL
  url: https://docs.spacelift.io/integrations/api
- group: build
  title: ''
  type: GitHub
  url: https://github.com/spacelift-io
- group: commercial
  title: ''
  type: Pricing
  url: https://spacelift.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://spacelift.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://spacelift.io/changelog
- group: build
  title: ''
  type: Integrations
  url: https://spacelift.io/platform/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.spacelift.io/llms.txt
- group: other
  href: https://artifacts.apis.io/spacelift/compliance/spacelift-compliance.yml
  title: ''
  type: Attestations
  url: compliance/spacelift-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/spacelift-io/claude-plugins
created: '2026-03-27'
description: Spacelift is an infrastructure-as-code (IaC) orchestration platform that combines AI-assisted deployments, GitOps pipelines, and policy-as-code governance. It supports Terraform, OpenTofu, Pulumi, CloudFormation, Kubernetes, and Ansible. Key features include drift detection, OPA-based policies, self-service blueprints, dynamic credentials, and multi-tenancy. Available as fully managed SaaS and FedRAMP-authorized self-hosted.
examples:
- key_count: 4
  name: Spacelift Stack Example
  slug: spacelift-stack-example
finops:
- has_sources: true
  method: derived
  name: Spacelift Finops
  primary_unit: ''
  service_category: ''
  slug: spacelift-finops
  template: true
graphqls:
- description: Spacelift exposes a GraphQL API for programmatic control of all platform resources including stacks, runs, policies, contexts, worker pools, modules, and blueprints. Authentication uses JWT tokens obt
  name: Spacelift GraphQL API
  slug: spacelift-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spacelift.png
json_schemas:
- name: Spacelift Stack
  property_count: 18
  slug: spacelift-stack
json_structures:
- name: Spacelift Stack Structure
  property_count: 0
  slug: spacelift-stack-structure
jsonld:
- class_count: 10
  name: Spacelift Context
  property_count: 15
  slug: spacelift-context
layout: provider
modified: '2026-05-02'
name: Spacelift
nav: Providers
network: true
overview: 'Spacelift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Graph QL API, and 1 more. Tagged areas include Infrastructure as Code, FinOps, DevOps, Platform Engineering, and Terraform.


  The Spacelift catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spacelift''s developer surface includes authentication, documentation, GitHub presence, pricing, engineering blog, changelog, and 19 more developer resources.'
plans:
- name: Spacelift Plans Pricing
  plan_count: 5
  slug: spacelift-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 5
  name: Spacelift Rate Limits
  slug: spacelift-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Spacelift — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: spacelift-jsonschema-spectral-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    - against: base
      contribution: 1.55
      facet: open_source
      score: 64.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.82
  coverage:
    artifact_dirs: 30
    catalog_earned: 76.2
    catalog_earned_first_party: 12.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 44.7
    contract_governance: 23.5
    contract_quality: 72.8
    developer_ergonomics: 42.3
    discoverability: 73.2
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 64.0
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spacelift/spacelift-2026-06-20T194237.png
security:
- kind: authentication
  name: Spacelift Authentication
  slug: spacelift-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Spacelift Domain Security
  slug: spacelift-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Spacelift Vulnerability Disclosure
  slug: spacelift-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Spacelift Trust Center
  slug: spacelift-trust-center
  summary_line: SOC 2, FedRAMP
slug: spacelift
tags:
- Infrastructure as Code
- FinOps
- DevOps
- Platform Engineering
- Terraform
- GitOps
website: https://spacelift.io/
---

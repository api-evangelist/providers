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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Amazon Launch Wizard Agentic Access
  operation_count: 15
  slug: amazon-launch-wizard-agentic-access
  summary_line: 15 operations · 5 acting
api_count: 3
apis:
- baseURL: https://launchwizard.amazonaws.com
  baseurl_source: declared
  description: Launch Wizard deployment management
  name: Amazon Launch Wizard Deployments API
  phrasing_intents:
  - id: postCreateDeployment
    intent: Create a Launch Wizard deployment
    question: How do I deploy a workload with Launch Wizard?
  - id: postGetDeployment
    intent: Get a deployment
    question: What status is a Launch Wizard deployment in?
  - id: postDeleteDeployment
    intent: Delete a deployment
    question: How do I remove a Launch Wizard deployment?
  - id: postListDeployments
    intent: List Launch Wizard deployments
    question: Which Launch Wizard deployments have I created?
  - id: postListWorkloads
    intent: List Launch Wizard workloads
    question: What workload names can I deploy with Launch Wizard?
  phrasing_ops: 5
  slug: amazon-launch-wizard-deployments-api
- baseURL: https://launchwizard.amazonaws.com
  baseurl_source: declared
  description: The Launch Wizard Operations API from Amazon Launch Wizard — 7 operation(s) for launch wizard operations.
  name: Amazon Launch Wizard Launch Wizard Operations API
  phrasing_intents:
  - id: UpdateDeployment
    intent: Update a deployment's specifications
    question: How do I change the settings of a deployment I already created?
  - id: ListDeploymentEvents
    intent: List events of a deployment
    question: What happened during a deployment's execution?
  - id: GetWorkload
    intent: Get a workload's details
    question: What is the current state of a workload?
  - id: GetWorkloadDeploymentPattern
    intent: Get a workload's deployment pattern
    question: What specifications does a workload deployment pattern support?
  - id: ListWorkloadDeploymentPatterns
    intent: List deployment patterns for a workload
    question: Which deployment patterns can I use for a workload?
  - id: GetDeploymentPatternVersion
    intent: Get a deployment pattern version
    question: What does a specific version of a deployment pattern contain?
  - id: ListDeploymentPatternVersions
    intent: List versions of a deployment pattern
    question: Which versions of a deployment pattern exist?
  phrasing_ops: 7
  slug: amazon-launch-wizard-operations-api
- baseURL: https://launchwizard.amazonaws.com
  baseurl_source: declared
  description: The Launch Wizard Tags API from Amazon Launch Wizard — 1 operation(s) for launch wizard tags.
  name: Amazon Launch Wizard Launch Wizard Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a Launch Wizard resource
    question: Which tags are attached to a Launch Wizard resource?
  - id: TagResource
    intent: Tag a Launch Wizard resource
    question: How do I tag a Launch Wizard resource with a key and value?
  - id: UntagResource
    intent: Remove tags from a Launch Wizard resource
    question: How do I remove tags from a Launch Wizard resource?
  phrasing_ops: 3
  slug: amazon-launch-wizard-tags-api
artifact_total: 47
collections:
- collection_type: postman
  name: Amazon Launch Wizard Deployments API
  slug: postman-amazon-launch-wizard-deployments-api
- collection_type: open
  name: Amazon Launch Wizard Deployments API
  slug: open-amazon-launch-wizard-deployments-api
- collection_type: open
  name: Amazon Launch Wizard API
  slug: open-amazon-launch-wizard
common:
- group: agent
  href: https://artifacts.apis.io/amazon-launch-wizard/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/amazon-launch-wizard/overlays/amazon-launch-wizard-deployments-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-launch-wizard-deployments-api-phrasing-overlay.yaml
- group: design
  href: https://artifacts.apis.io/amazon-launch-wizard/rules/amazon-launch-wizard-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-launch-wizard-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-launch-wizard/rules/amazon-launch-wizard-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-launch-wizard-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-launch-wizard/rules/amazon-launch-wizard-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-launch-wizard-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-launch-wizard/vocabulary/amazon-launch-wizard-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-launch-wizard-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-launch-wizard/data-model/amazon-launch-wizard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-launch-wizard-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-launch-wizard/cli/amazon-launch-wizard-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-launch-wizard-cli.yml
- group: operate
  href: https://artifacts.apis.io/amazon-launch-wizard/changelog/amazon-launch-wizard-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-launch-wizard-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-launch-wizard/errors/amazon-launch-wizard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-launch-wizard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-launch-wizard/conformance/amazon-launch-wizard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-launch-wizard-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-launch-wizard/llms/amazon-launch-wizard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-launch-wizard-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-launch-wizard/well-known/amazon-launch-wizard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-launch-wizard-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-launch-wizard/well-known/amazon-launch-wizard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-launch-wizard-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-launch-wizard/hosts/amazon-launch-wizard-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/amazon-launch-wizard-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-launch-wizard/vendors/amazon-launch-wizard-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/amazon-launch-wizard-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-launch-wizard/packages/amazon-launch-wizard-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-launch-wizard-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-launch-wizard/packages/amazon-launch-wizard-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-launch-wizard-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-launch-wizard/plans/amazon-launch-wizard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-launch-wizard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-launch-wizard/rate-limits/amazon-launch-wizard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-launch-wizard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-launch-wizard/finops/amazon-launch-wizard-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-launch-wizard-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/launchwizard/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-launch-wizard/overview
- group: agent
  href: https://artifacts.apis.io/amazon-launch-wizard/agentic-access/amazon-launch-wizard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-launch-wizard-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-launch-wizard/security/amazon-launch-wizard-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-launch-wizard-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-launch-wizard/security/amazon-launch-wizard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-launch-wizard-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-launch-wizard/security/amazon-launch-wizard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-launch-wizard-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-launch-wizard/authentication/amazon-launch-wizard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-launch-wizard-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/launchwizard/
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/launchwizard/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/launchwizard/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/apn/tag/aws-launch-wizard/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/launchwizard/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-launch-wizard/rules/amazon-launch-wizard-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-launch-wizard-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-launch-wizard/vocabulary/amazon-launch-wizard-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-launch-wizard-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/amazon-launch-wizard/terms/amazon-launch-wizard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-launch-wizard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-launch-wizard/privacy/amazon-launch-wizard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-launch-wizard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-launch-wizard/compliance/amazon-launch-wizard-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-launch-wizard-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-launch-wizard/eligibility/amazon-launch-wizard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-launch-wizard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-launch-wizard/ai-preferences/amazon-launch-wizard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-launch-wizard-ai-preferences.yml
created: '2026-03-16'
description: AWS Launch Wizard is a service that guides you through the sizing, configuration, and deployment of enterprise applications on AWS, such as Microsoft SQL Server Always On and HANA-based SAP systems, without the need to manually identify and provision individual AWS resources.
examples:
- key_count: 6
  name: Amazon Launch Wizard Deployment Example
  slug: amazon-launch-wizard-deployment-example
features:
- description: Step-by-step guidance to size, configure, and deploy enterprise applications on AWS.
  name: Guided Deployment
- description: Deploy SAP HANA and SAP NetWeaver on AWS with automated infrastructure sizing and setup.
  name: SAP Support
- description: Deploy Microsoft SQL Server on AWS with Always On availability groups and best practices.
  name: SQL Server Support
- description: Deploy Microsoft Active Directory on AWS with recommended configurations.
  name: Active Directory Support
- description: Estimate the cost of your deployment before provisioning resources.
  name: Cost Estimation
finops:
- has_sources: false
  method: generated
  name: Amazon Launch Wizard Finops
  primary_unit: request
  service_category: API
  slug: amazon-launch-wizard-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-launch-wizard.png
integrations:
- description: Launch Wizard generates CloudFormation templates for repeatable infrastructure deployments.
  name: AWS CloudFormation
- description: Provisions and configures EC2 instances with recommended sizes for enterprise workloads.
  name: Amazon EC2
- description: Attaches appropriately sized EBS volumes optimized for enterprise application performance.
  name: Amazon EBS
- description: Uses Systems Manager for configuration management and post-deployment tasks.
  name: AWS Systems Manager
json_schemas:
- name: Deployment
  property_count: 6
  slug: amazon-launch-wizard-deployment
- name: GetDeploymentPatternVersionInput
  property_count: 3
  slug: amazon-launch-wizard-get-deployment-pattern-version-input
- name: ListDeploymentEventsInput
  property_count: 3
  slug: amazon-launch-wizard-list-deployment-events-input
- name: ListDeploymentPatternVersionsInput
  property_count: 5
  slug: amazon-launch-wizard-list-deployment-pattern-versions-input
- name: ListTagsForResourceInput
  property_count: 1
  slug: amazon-launch-wizard-list-tags-for-resource-input
- name: ListTagsForResourceOutput
  property_count: 1
  slug: amazon-launch-wizard-list-tags-for-resource-output
- name: ListWorkloadDeploymentPatternsInput
  property_count: 3
  slug: amazon-launch-wizard-list-workload-deployment-patterns-input
- name: ListWorkloadDeploymentPatternsOutput
  property_count: 2
  slug: amazon-launch-wizard-list-workload-deployment-patterns-output
- name: TagResourceInput
  property_count: 2
  slug: amazon-launch-wizard-tag-resource-input
- name: TagResourceOutput
  property_count: 0
  slug: amazon-launch-wizard-tag-resource-output
- name: UntagResourceInput
  property_count: 2
  slug: amazon-launch-wizard-untag-resource-input
- name: UntagResourceOutput
  property_count: 0
  slug: amazon-launch-wizard-untag-resource-output
- name: UpdateDeploymentInput
  property_count: 6
  slug: amazon-launch-wizard-update-deployment-input
json_structures:
- name: Amazon Launch Wizard Deployment Structure
  property_count: 6
  slug: amazon-launch-wizard-deployment-structure
jsonld:
- class_count: 1
  name: Amazon Launch Wizard Context
  property_count: 7
  slug: amazon-launch-wizard-context
layout: provider
modified: '2026-09-16'
name: Amazon Launch Wizard
nav: Providers
network: true
overview: 'Amazon Launch Wizard is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Deployments API, Launch Wizard Operations API, and Launch Wizard Tags API. Tagged areas include Amazon Web Services, Deployment, Enterprise Applications, SAP, and SQL Server.


  The Amazon Launch Wizard catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Launch Wizard''s developer surface includes CLI, changelog, getting-started guide, authentication, developer portal, documentation, support, and 45 more developer resources.'
plans:
- name: Amazon Launch Wizard Plans Pricing
  plan_count: 3
  slug: amazon-launch-wizard-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 5
  name: Amazon Launch Wizard Rate Limits
  slug: amazon-launch-wizard-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Amazon Launch Wizard — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: amazon-launch-wizard-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Amazon Launch Wizard API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: amazon-launch-wizard-rules
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Amazon Launch Wizard API Rules
  rule_count: 22
  severity_counts:
    error: 9
    hint: 0
    info: 0
    warn: 13
  slug: amazon-launch-wizard-spectral-rules
score:
  band: exemplar
  composite: 69.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.65
  coverage:
    artifact_dirs: 46
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 79.7
    developer_ergonomics: 75.0
    discoverability: 91.1
    operational_transparency: 50.0
  previous_composite: 69.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-launch-wizard/amazon-launch-wizard-2026-06-20T171723.png
security:
- kind: authentication
  name: Amazon Launch Wizard Authentication
  slug: amazon-launch-wizard-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Launch Wizard Domain Security
  slug: amazon-launch-wizard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Launch Wizard Vulnerability Disclosure
  slug: amazon-launch-wizard-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Launch Wizard Trust Center
  slug: amazon-launch-wizard-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: amazon-launch-wizard-deploy-deployment
  slug: amazon-launch-wizard-deploy-deployment
  url: https://artifacts.apis.io/amazon-launch-wizard/skills/amazon-launch-wizard-deploy-deployment.md
- name: amazon-launch-wizard-update-deployment
  slug: amazon-launch-wizard-update-deployment
  url: https://artifacts.apis.io/amazon-launch-wizard/skills/amazon-launch-wizard-update-deployment.md
slug: amazon-launch-wizard
tags:
- Amazon Web Services
- Deployment
- Enterprise Applications
- SAP
- SQL Server
use_cases:
- description: Migrate SAP workloads to AWS with guided deployment and AWS best practices.
  name: SAP Migration
- description: Deploy highly available SQL Server with Always On availability groups.
  name: SQL Server HA
- description: Deploy and configure Active Directory on AWS for enterprise identity management.
  name: Active Directory Setup
website: https://aws.amazon.com/launchwizard/
---

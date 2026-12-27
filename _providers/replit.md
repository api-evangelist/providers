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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Replit Agentic Access
  operation_count: 12
  slug: replit-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 2
apis:
- baseURL: https://replit.com/api/v1
  baseurl_source: spec
  description: The Deployments API from Replit — 2 operation(s) for deployments.
  name: Replit Deployments API
  phrasing_intents:
  - id: repls.deployments.list
    intent: List a Repl's deployments
    question: What deployments exist for my Repl?
  - id: repls.deployments.create
    intent: Deploy a Repl to production
    question: How do I push my Repl live?
  - id: deployments.get
    intent: Get a deployment
    question: What are the details of a specific deployment?
  - id: deployments.delete
    intent: Remove a production deployment
    question: How do I take a Repl deployment offline?
  phrasing_ops: 4
  slug: replit-deployments-api
- baseURL: https://replit.com/api/v1
  baseurl_source: spec
  description: The Repls API from Replit — 4 operation(s) for repls.
  name: Replit Repls API
  phrasing_intents:
  - id: repls.list
    intent: List my Repls
    question: Which Repls do I have access to?
  - id: repls.create
    intent: Create a Repl
    question: How do I create a new Repl from the API?
  - id: repls.get
    intent: Get a Repl
    question: What are the details of one Repl?
  - id: repls.update
    intent: Update a Repl
    question: Can I rename a Repl or change its privacy?
  - id: repls.delete
    intent: Delete a Repl
    question: How do I permanently delete a Repl?
  - id: repls.deployments.list
    intent: List a Repl's deployments
    question: Which deployments exist for my Repl?
  - id: repls.deployments.create
    intent: Deploy a Repl to production
    question: How do I deploy a Repl to production hosting?
  - id: users.repls.list
    intent: List a user's public Repls
    question: What public Repls has a user created?
  phrasing_ops: 8
  slug: replit-repls-api
- baseURL: https://replit.com/api/v1
  baseurl_source: spec
  description: The Users API from Replit — 3 operation(s) for users.
  name: Replit Users API
  phrasing_intents:
  - id: user.get
    intent: Get my own profile
    question: What profile information is available for the user I'm authenticated as?
  - id: users.get
    intent: Get another user's profile
    question: How do I look up the public profile of another Replit user?
  - id: users.repls.list
    intent: List a user's public Repls
    question: Which public Repls does a given user have?
  phrasing_ops: 3
  slug: replit-users-api
- baseURL: https://api.replit.com/v1
  baseurl_source: declared
  description: Review requests for Budget limit increases, member seats, public Project publishing, and individual Project publishes.
  name: Replit Approval requests API
  slug: replit-approval-requests-api
- baseURL: https://api.replit.com/v1
  baseurl_source: declared
  description: Account and workspace usage budgets and limits.
  name: Replit Budgets API
  slug: replit-budgets-api
- baseURL: https://api.replit.com/v1
  baseurl_source: declared
  description: Account compliance data.
  name: Replit Compliance API
  slug: replit-compliance-api
- baseURL: https://api.replit.com/v1
  baseurl_source: declared
  description: Workspace groups and group membership data.
  name: Replit Groups API
  slug: replit-groups-api
- baseURL: https://api.replit.com/v1
  baseurl_source: declared
  description: Account and workspace membership data.
  name: Replit Members API
  slug: replit-members-api
- baseURL: https://api.replit.com/v1
  baseurl_source: declared
  description: Projects owned by workspaces in the authenticated Account.
  name: Replit Projects API
  slug: replit-projects-api
- baseURL: https://api.replit.com/v1
  baseurl_source: declared
  description: Account usage and spend reporting.
  name: Replit Usage API
  slug: replit-usage-api
- baseURL: https://api.replit.com/v1
  baseurl_source: declared
  description: Workspaces owned by the authenticated Account.
  name: Replit Workspaces API
  slug: replit-workspaces-api
artifact_total: 53
collections:
- collection_type: postman
  name: Replit Deployments API
  slug: postman-replit-deployments-api
- collection_type: postman
  name: Replit Deployments Repls API
  slug: postman-replit-repls-api
- collection_type: postman
  name: Replit Deployments Users API
  slug: postman-replit-users-api
- collection_type: open
  name: Replit Deployments API
  slug: open-replit-deployments-api
- collection_type: open
  name: Replit Deployments Repls API
  slug: open-replit-repls-api
- collection_type: open
  name: Replit Deployments Users API
  slug: open-replit-users-api
- collection_type: open
  name: Replit
  slug: open-replit
common:
- group: design
  href: https://artifacts.apis.io/replit/rules/replit-rules.yml
  title: ''
  type: Spectral
  url: rules/replit-rules.yml
- group: design
  href: https://artifacts.apis.io/replit/rules/replit-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/replit-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/replit/json-ld/replit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/replit-context.jsonld
- group: agent
  href: https://artifacts.apis.io/replit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/replit/data-model/replit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/replit-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.replit.com/
- group: design
  href: https://artifacts.apis.io/replit/errors/replit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/replit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/replit/conformance/replit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/replit-conformance.yml
- group: other
  href: https://artifacts.apis.io/replit/overlays/replit-deployments-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/replit-deployments-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/replit/hosts/replit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/replit-hosts.yml
- group: build
  href: https://artifacts.apis.io/replit/integrations/replit-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/replit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/replit/vendors/replit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/replit-vendors.yml
- group: build
  href: https://artifacts.apis.io/replit/packages/replit-packages.yml
  title: ''
  type: SDKs
  url: packages/replit-packages.yml
- group: build
  href: https://artifacts.apis.io/replit/packages/replit-packages.yml
  title: ''
  type: Packages
  url: packages/replit-packages.yml
- group: commercial
  href: https://artifacts.apis.io/replit/plans/replit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/replit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/replit/rate-limits/replit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/replit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/replit/finops/replit-finops.yml
  title: ''
  type: FinOps
  url: finops/replit-finops.yml
- group: other
  href: https://artifacts.apis.io/replit/capabilities/replit-capability-edges.yml
  title: Replit Business Capability Map
  type: CapabilityMap
  url: capabilities/replit-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/replit/overview
- group: agent
  href: https://artifacts.apis.io/replit/agentic-access/replit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/replit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/replit/security/replit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/replit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/replit/security/replit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/replit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/replit/authentication/replit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/replit-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/repl-it
- group: company
  title: ''
  type: Website
  url: https://replit.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.replit.com
- group: commercial
  title: ''
  type: Pricing
  url: https://replit.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.replit.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://replit.com/site/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://replit.com/site/privacy
- group: start
  title: ''
  type: Signup
  url: https://replit.com/signup
- group: start
  title: ''
  type: Login
  url: https://replit.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/replit
- group: build
  title: ''
  type: Python SDK
  url: https://github.com/replit/replit-py
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/replit
- group: operate
  title: ''
  type: StatusPage
  url: https://status.replit.com
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.replit.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/replit/terms/replit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/replit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/replit/privacy/replit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/replit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/replit/compliance/replit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/replit-compliance.yml
- group: other
  href: https://artifacts.apis.io/replit/eligibility/replit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/replit-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/replit/ai-preferences/replit-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/replit-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/replit/data-license/replit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/replit-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Docs site returns HTML and no OpenAPI spec is available on the provider's own domain.
  evidence:
  - status: 404
    url: https://docs.replit.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-01-02'
description: Replit is a cloud-based development platform that lets you create, run, and deploy software directly from your browser. It provides instant, containerized environments for many programming languages, real-time multiplayer collaboration, an integrated editor and terminal, built-in package management, version control, and AI coding assistance. Use the Replit API to manage Repls, deployments, and users programmatically.
examples:
- key_count: 4
  name: Replit Create Repl Example
  slug: replit-create-repl-example
finops:
- has_sources: true
  method: derived
  name: Replit Finops
  primary_unit: subscription
  service_category: ''
  slug: replit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/replit.png
json_schemas:
- name: audit-log-list-response
  property_count: 2
  slug: replit-audit-log-list-response
- name: budget-limit-increase-request-response
  property_count: 1
  slug: replit-budget-limit-increase-request-response
- name: budget-limit-increase-request-review
  property_count: 0
  slug: replit-budget-limit-increase-request-review
- name: budget-list-response
  property_count: 2
  slug: replit-budget-list-response
- name: budget-update-response
  property_count: 1
  slug: replit-budget-update-response
- name: budget-update
  property_count: 0
  slug: replit-budget-update
- name: Deployment
  property_count: 5
  slug: replit-deployment
- name: group-list-response
  property_count: 2
  slug: replit-group-list-response
- name: group-user-list-response
  property_count: 2
  slug: replit-group-user-list-response
- name: member-access-request-review
  property_count: 0
  slug: replit-member-access-request-review
- name: member-list-response
  property_count: 2
  slug: replit-member-list-response
- name: project-list-response
  property_count: 2
  slug: replit-project-list-response
- name: PublicPublishEnablementRequestReview
  property_count: 0
  slug: replit-public-publish-enablement-request-review
- name: PublishingRequestReview
  property_count: 0
  slug: replit-publishing-request-review
- name: Replit Repl
  property_count: 10
  slug: replit-repl
- name: usage-response
  property_count: 1
  slug: replit-usage-response
- name: User
  property_count: 6
  slug: replit-user
- name: workspace-list-response
  property_count: 2
  slug: replit-workspace-list-response
- name: workspace-response
  property_count: 1
  slug: replit-workspace-response
json_structures:
- name: Replit Repl Structure
  property_count: 0
  slug: replit-repl-structure
jsonld:
- class_count: 1
  name: Replit Context
  property_count: 19
  slug: replit-context
layout: provider
modified: '2026-05-19'
name: Replit
nav: Providers
network: true
overview: 'Replit publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Deployments API, Repls API, Users API, and 8 more. Tagged areas include Code, Compiling, Developer Tools, Development Environment, and Programming Language.


  The Replit catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Replit''s developer surface includes authentication, documentation, pricing, engineering blog, signup flow, and 38 more developer resources.'
plans:
- name: Replit Plans Pricing
  plan_count: 9
  slug: replit-plans-pricing
- name: Replit Price Estimates
  plan_count: 0
  slug: replit-price-estimates
random_paper: 16
rate_limits:
- limit_count: 5
  name: Replit Rate Limits
  slug: replit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Replit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: replit-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Replit API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 1
    info: 0
    warn: 5
  slug: replit-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.61
  coverage:
    artifact_dirs: 45
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 75.6
    developer_ergonomics: 37.8
    discoverability: 64.3
    operational_transparency: 31.0
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/replit/replit-2026-06-20T192905.png
security:
- kind: authentication
  name: Replit Authentication
  slug: replit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Replit Domain Security
  slug: replit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Replit Trust Center
  slug: replit-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: replit-approve-member-access
  slug: replit-approve-member-access
  url: https://artifacts.apis.io/replit/skills/replit-approve-member-access.md
- name: replit-create-and-get-repl
  slug: replit-create-and-get-repl
  url: https://artifacts.apis.io/replit/skills/replit-create-and-get-repl.md
- name: replit-deploy-repl
  slug: replit-deploy-repl
  url: https://artifacts.apis.io/replit/skills/replit-deploy-repl.md
slug: replit
tags:
- Code
- Compiling
- Developer Tools
- Development Environment
- Programming Language
- Version Control
website: https://replit.com
---

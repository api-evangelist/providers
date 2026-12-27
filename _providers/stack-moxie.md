---
access_model:
  confidence: high
  label: Public
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - https://www.stackmoxie.com/pricing/
  - https://api.stackmoxie.com/
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 27.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Stack Moxie Agentic Access
  operation_count: 43
  slug: stack-moxie-agentic-access
  summary_line: 43 operations · 23 acting
api_count: 1
apis:
- baseURL: https://app.stackmoxie.com/api/
  baseurl_source: declared
  description: Use these calls to provision Organizations (e.g. for your own clients/customers), and automatically grant them (or your own team members) access.
  name: 'Stack Moxie How To: Administer API'
  phrasing_intents:
  - id: postV1Organizations
    intent: Create an organization
    question: How do I create a new organization to hold my credentials and scenarios?
  - id: patchV1OrganizationsByOrg
    intent: Update an organization
    question: How do I change the notification email address for an organization?
  - id: getV1OrganizationsByOrgMembers
    intent: List team members in an organization
    question: Who are the members of my organization?
  - id: postV1OrganizationsByOrgMembers
    intent: Invite a team member to an organization
    question: How do I invite a colleague to join my organization?
  - id: getV1OrganizationsByOrgMembersById
    intent: Get one team member's membership
    question: What role does a specific team member hold in my organization?
  - id: patchV1OrganizationsByOrgMembersById
    intent: Change a team member's role
    question: How do I change a team member's role in my organization?
  - id: deleteV1OrganizationsByOrgMembersById
    intent: Remove a team member from an organization
    question: How do I remove someone from my organization?
  - id: postV1OrganizationsByOrgMembersByIdReinvite
    intent: Re-send an invitation to a team member
    question: How do I resend an invitation to someone who hasn't joined yet?
  phrasing_ops: 10
  slug: stack-moxie-how-to-administer-api
- baseURL: https://app.stackmoxie.com/api/
  baseurl_source: declared
  description: Use these calls to Schedule Scenario runs.
  name: 'Stack Moxie How To: Automate API'
  phrasing_intents:
  - id: getV1OrganizationsByOrgSchedules
    intent: List an organization's schedules
    question: Which scenarios does my organization run on a schedule?
  - id: postV1OrganizationsByOrgSchedules
    intent: Schedule a scenario to run
    question: How do I run a scenario automatically on a recurring interval?
  - id: getV1OrganizationsByOrgSchedulesById
    intent: Get a schedule
    question: When does a particular schedule last run?
  - id: patchV1OrganizationsByOrgSchedulesById
    intent: Change how a schedule runs on an organization
    question: How do I make a schedule run every 30 minutes instead of once a day?
  - id: deleteV1OrganizationsByOrgSchedulesById
    intent: Delete a schedule
    question: How do I stop a scheduled scenario from running?
  phrasing_ops: 5
  slug: stack-moxie-how-to-automate-api
- baseURL: https://app.stackmoxie.com/api/
  baseurl_source: declared
  description: Use these calls to connect an Organization with Marketing/Sales technologies supported by Stack Moxie.
  name: 'Stack Moxie How To: Integrate API'
  phrasing_intents:
  - id: getV1OrganizationsByOrgNotificationGroups
    intent: List an organization's notification groups
    question: Which notification groups has my organization set up?
  - id: deleteV1OrganizationsByOrgNotificationGroupsById
    intent: Delete a notification group
    question: How do I remove a notification group from my organization?
  - id: getV1OrganizationsByOrgConnections
    intent: List an organization's connections
    question: Which integrations has my organization configured with other platforms?
  - id: postV1OrganizationsByOrgConnections
    intent: Connect to another platform
    question: How do I integrate Stack Moxie with another platform?
  - id: getV1OrganizationsByOrgConnectionsById
    intent: Get one connection
    question: What are the details of a single connection in my organization?
  - id: patchV1OrganizationsByOrgConnectionsById
    intent: Update a connection's credentials
    question: How do I rotate the authentication details on an existing connection?
  - id: deleteV1OrganizationsByOrgConnectionsById
    intent: Delete a connection
    question: How do I disconnect from a platform by removing its connection?
  - id: getV1OrganizationsByOrgRegistry
    intent: List the Cog registry for an organization
    question: Which Crank Cogs can my organization use?
  phrasing_ops: 8
  slug: stack-moxie-how-to-integrate-api
- baseURL: https://app.stackmoxie.com/api/
  baseurl_source: declared
  description: Use these calls to organize your test Scenarios into Folders.
  name: 'Stack Moxie How To: Organize API'
  phrasing_intents:
  - id: getV1OrganizationsByOrgFolders
    intent: List an organization's folders
    question: What folders exist in my organization?
  - id: postV1OrganizationsByOrgFolders
    intent: Create a folder
    question: How do I create a new folder to organize my content?
  - id: getV1OrganizationsByOrgFoldersById
    intent: Get an organization folder
    question: What are the details of one folder in my organization?
  - id: patchV1OrganizationsByOrgFoldersById
    intent: Rename or update a folder
    question: Can I rename a folder after creating it?
  - id: deleteV1OrganizationsByOrgFoldersById
    intent: Delete an organization folder
    question: How do I delete a folder I no longer need?
  phrasing_ops: 5
  slug: stack-moxie-how-to-organize-api
- baseURL: https://app.stackmoxie.com/api/
  baseurl_source: declared
  description: Use these calls to define test Scenarios, Run them, and retrieve their results.
  name: 'Stack Moxie How To: Test API'
  phrasing_intents:
  - id: getV1OrganizationsByOrgScenarios
    intent: List test scenarios
    question: What test scenarios are defined in my organization?
  - id: postV1OrganizationsByOrgScenarios
    intent: Create a test scenario
    question: How do I define a new test scenario for my organization?
  - id: getV1OrganizationsByOrgScenariosById
    intent: Get a test scenario
    question: What is the definition of one specific scenario?
  - id: patchV1OrganizationsByOrgScenariosById
    intent: Update a test scenario
    question: How do I change the severity or schedule of an existing scenario?
  - id: deleteV1OrganizationsByOrgScenariosById
    intent: Delete a test scenario
    question: How do I delete a test scenario I no longer need?
  - id: postV1OrganizationsByOrgAsyncScenario
    intent: Create a scenario asynchronously
    question: Can I create a scenario in the background without waiting for it to finish?
  - id: getV1OrganizationsByOrgJobByJobId
    intent: Check an async scenario creation job
    question: Did my async scenario creation job finish?
  - id: getV1OrganizationsByOrgScenariosAllTemplates
    intent: List all test templates
    question: Which scenarios are saved as templates across my organization?
  phrasing_ops: 15
  slug: stack-moxie-how-to-test-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/stack-moxie/capabilities/stack-moxie-capability-edges.yml
  title: Stack Moxie Business Capability Map
  type: CapabilityMap
  url: capabilities/stack-moxie-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stack-moxie/agentic-access/stack-moxie-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stack-moxie-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stack-moxie/authentication/stack-moxie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stack-moxie-authentication.yml
- group: docs
  title: ''
  type: APIReference
  url: https://api.stackmoxie.com/
- group: docs
  href: https://artifacts.apis.io/stack-moxie/openapi/_original/stack-moxie-rest-api-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/stack-moxie-rest-api-openapi.yml
- group: other
  href: https://artifacts.apis.io/stack-moxie/overlays/stack-moxie-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stack-moxie-rest-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/stack-moxie/errors/stack-moxie-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stack-moxie-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stack-moxie/errors/stack-moxie-outcome-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/stack-moxie-outcome-codes.yml
- group: design
  href: https://artifacts.apis.io/stack-moxie/conventions/stack-moxie-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stack-moxie-conventions.yml
- group: design
  href: https://artifacts.apis.io/stack-moxie/data-model/stack-moxie-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stack-moxie-data-model.yml
- group: design
  href: https://artifacts.apis.io/stack-moxie/conformance/stack-moxie-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stack-moxie-conformance.yml
- group: operate
  href: https://artifacts.apis.io/stack-moxie/rate-limits/stack-moxie-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stack-moxie-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stack-moxie/plans/stack-moxie-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stack-moxie-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/stack-moxie/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/stack-moxie/packages/stack-moxie-packages.yml
  title: ''
  type: SDKs
  url: packages/stack-moxie-packages.yml
- group: company
  title: ''
  type: Website
  url: https://stackmoxie.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://crank.run
- group: docs
  title: ''
  type: Documentation
  url: https://app.stackmoxie.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://crank.run
- group: operate
  title: ''
  type: Support
  url: https://www.stackmoxie.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.stackmoxie.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.stackmoxie.com/blog/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stackmoxie.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.stackmoxie.com
- group: start
  title: ''
  type: Login
  url: https://app.stackmoxie.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.stackmoxie.com/docs/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stackmoxie.com/privacypolicy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/run-crank
- group: operate
  title: ''
  type: StatusPage
  url: https://www.stackmoxie.com/app-status/
- group: build
  href: https://artifacts.apis.io/stack-moxie/cli/stack-moxie-cli.yml
  title: ''
  type: CLI
  url: cli/stack-moxie-cli.yml
- group: other
  href: https://artifacts.apis.io/stack-moxie/grpc/stack-moxie-cog.proto
  title: ''
  type: Protobuf
  url: grpc/stack-moxie-cog.proto
- group: build
  href: https://artifacts.apis.io/stack-moxie/packages/stack-moxie-packages.yml
  title: ''
  type: Packages
  url: packages/stack-moxie-packages.yml
- group: operate
  href: https://artifacts.apis.io/stack-moxie/changelog/stack-moxie-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/stack-moxie-changelog.yml
- group: design
  href: https://artifacts.apis.io/stack-moxie/lifecycle/stack-moxie-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stack-moxie-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/stack-moxie/llms/stack-moxie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stack-moxie-llms.txt
- group: auth
  title: ''
  type: Compliance
  url: https://www.stackmoxie.com/security/
- group: auth
  title: ''
  type: Security
  url: https://www.stackmoxie.com/security/
- group: auth
  href: https://artifacts.apis.io/stack-moxie/security/stack-moxie-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stack-moxie-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stack-moxie/security/stack-moxie-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stack-moxie-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stack-moxie/security/stack-moxie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stack-moxie-domain-security.yml
- group: other
  href: https://artifacts.apis.io/stack-moxie/privacy/stack-moxie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stack-moxie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stack-moxie/compliance/stack-moxie-compliance.yml
  title: ''
  type: Attestations
  url: compliance/stack-moxie-compliance.yml
created: '2026-07-17'
description: 'Stack Moxie is a revenue-observability platform that provides continuous testing and monitoring for AI, marketing, and RevOps technology stacks. It watches integrated SaaS platforms end-to-end, catches outages, broken automations, and email-deliverability issues before they become revenue incidents, and QAs campaign launches so teams ship error-free. It ships two developer surfaces: a hosted REST API (OpenAPI 3.0.1, 43 operations, JWT bearer auth, base https://app.stackmoxie.com/api/) for creating, running, scheduling and monitoring test Scenarios programmatically; and the open-source Crank CLI - a no-code BDD test runner - with its ecosystem of gRPC "Cog" plugins for Salesforce, Marketo, Pardot, Eloqua, HubSpot, Dynamics, OpenAI, web, inbox, DNS and more.'
finops:
- has_sources: true
  method: derived
  name: Stack Moxie Finops
  primary_unit: subscription
  service_category: ''
  slug: stack-moxie-finops
  template: false
image: https://stackmoxie.com/favicon.ico
layout: provider
modified: '2026-09-16'
name: Stack Moxie
nav: Providers
network: true
overview: 'Stack Moxie publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including How To: Administer API, How To: Automate API, How To: Integrate API, and 2 more. Tagged areas include Company, Revenue Operations, Marketing Operations, Observability, and Monitoring.


  The Stack Moxie catalog on APIs.io includes 1 Spectral governance ruleset.


  Stack Moxie''s developer surface includes authentication, API reference, documentation, getting-started guide, support, engineering blog, pricing, and 35 more developer resources.'
plans:
- name: Stack Moxie Plans Pricing
  plan_count: 4
  slug: stack-moxie-plans-pricing
- name: Stack Moxie Price Estimates
  plan_count: 0
  slug: stack-moxie-price-estimates
random_paper: 5
rate_limits:
- limit_count: 0
  name: Stack Moxie Rate Limits
  slug: stack-moxie-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Stack Moxie API Rules
  rule_count: 57
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 11
  slug: stack-moxie-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 60.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.49
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 53.6
    developer_ergonomics: 73.8
    discoverability: 66.1
    operational_transparency: 42.9
  previous_composite: 66.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/stack-moxie/stack-moxie-2026-08-17T082056.png
security:
- kind: authentication
  name: Stack Moxie Authentication
  slug: stack-moxie-authentication
  summary_line: http/grpc-metadata/saml · 3 schemes
- kind: domain-security
  name: Stack Moxie Domain Security
  slug: stack-moxie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Stack Moxie Vulnerability Disclosure
  slug: stack-moxie-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Stack Moxie Trust Center
  slug: stack-moxie-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Build a Crank Cog for a new platform
  slug: stack-moxie-build-a-cog
  url: https://artifacts.apis.io/stack-moxie/skills/stack-moxie-build-a-cog.md
- name: Run a Crank scenario against a SaaS stack
  slug: stack-moxie-run-a-crank-scenario
  url: https://artifacts.apis.io/stack-moxie/skills/stack-moxie-run-a-crank-scenario.md
- name: Run and monitor a Stack Moxie test scenario over the REST API
  slug: stack-moxie-run-a-scenario-via-rest-api
  url: https://artifacts.apis.io/stack-moxie/skills/stack-moxie-run-a-scenario-via-rest-api.md
slug: stack-moxie
tags:
- Company
- Revenue Operations
- Marketing Operations
- Observability
- Monitoring
- Testing
- Test Automation
- QA Automation
- Marketing Automation
- Email Deliverability
- Salesforce
- Marketo
- gRPC
- Software-as-a-Service
website: https://stackmoxie.com/
---

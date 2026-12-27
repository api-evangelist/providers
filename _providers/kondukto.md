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
  - '{''url'': ''https://kondukto.io'', ''status'': 301, ''note'': ''declared website redirects to https://www.invicti.com/ — a different registrable domain (kondukto.io -> invicti.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Kondukto Agentic Access
  operation_count: 58
  slug: kondukto-agentic-access
  summary_line: 58 operations · 28 acting
api_count: 2
apis:
- baseURL: https://api.kondukto.io/api/v2
  baseurl_source: declared
  description: The Authorization Managers API from Kondukto — 1 operation(s) for authorization managers.
  name: Kondukto Authorization Managers API
  phrasing_intents:
  - id: get-active-auth-managers
    intent: List active authorization managers
    question: Which authorization managers are currently active?
  phrasing_ops: 1
  slug: kondukto-authorization-managers-api
- baseURL: https://api.kondukto.io/api/v2
  baseurl_source: declared
  description: The Events API from Kondukto — 1 operation(s) for events.
  name: Kondukto Events API
  phrasing_intents:
  - id: get-event-status
    intent: Check the status of an event
    question: Has my event finished processing?
  phrasing_ops: 1
  slug: kondukto-events-api
- baseURL: https://api.kondukto.io/api/v2
  baseurl_source: declared
  description: The Health API from Kondukto — 1 operation(s) for health.
  name: Kondukto Health API
  phrasing_intents:
  - id: health-check
    intent: Check the API health
    question: Is the Kondukto API up and responding?
  phrasing_ops: 1
  slug: kondukto-health-api
- baseURL: https://api.kondukto.io/api/v2
  baseurl_source: declared
  description: The Labels API from Kondukto — 3 operation(s) for labels.
  name: Kondukto Labels API
  phrasing_intents:
  - id: get-business-unit-tags
    intent: List business unit tags
    question: Which business unit tags are defined in Invicti?
  - id: get-labels
    intent: List labels
    question: What labels are available for tagging findings?
  - id: create-label
    intent: Create a label
    question: How do I create a new label for findings?
  - id: delete-label
    intent: Delete a label
    question: How do I remove a label I no longer use?
  phrasing_ops: 4
  slug: kondukto-labels-api
- baseURL: https://api.kondukto.io/api/v2
  baseurl_source: declared
  description: The Products API from Kondukto — 2 operation(s) for products.
  name: Kondukto Products API
  phrasing_intents:
  - id: create-a-product
    intent: Create a product
    question: How do I add a new product to a business unit?
  - id: get-products
    intent: List products
    question: Which products exist in my Kondukto account?
  - id: update-a-product
    intent: Update a product's projects
    question: How do I change which projects a product covers?
  - id: get-a-product-details
    intent: Get a product's details
    question: What projects and teams belong to a product?
  phrasing_ops: 4
  slug: kondukto-products-api
- baseURL: https://api.kondukto.io/api/v2
  baseurl_source: declared
  description: The Projects API from Kondukto — 7 operation(s) for projects.
  name: Kondukto Projects API
  phrasing_intents:
  - id: create-a-project
    intent: Create a project
    question: How do I create a new project from my CI/CD pipeline?
  - id: get-project-list
    intent: List projects
    question: Which projects exist in my Kondukto account?
  - id: check-alm-if-it-exists
    intent: Check if an ALM project exists
    question: Has the project from my GitHub or GitLab repository already been created in Kondukto?
  - id: update-a-project
    intent: Update a project
    question: How do I rename an existing project?
  - id: get-project-detail
    intent: Get a project's details
    question: What are the details of a specific project?
  - id: project-security-criteria-status
    intent: Check a project's security criteria
    question: Has my project passed its security criteria?
  - id: create-project-scan-configuration
    intent: Add a scan configuration to a project
    question: How do I add a new scan configuration to a project?
  - id: get-project-scan-configuration
    intent: Get a project's scan configuration
    question: What scans are configured for a project?
  phrasing_ops: 10
  slug: kondukto-projects-api
- baseURL: https://api.kondukto.io/api/v2
  baseurl_source: declared
  description: The Scanners API from Kondukto — 1 operation(s) for scanners.
  name: Kondukto Scanners API
  phrasing_intents:
  - id: get-active-scanners
    intent: List active scanners
    question: Which scanners are currently active in my Kondukto account?
  phrasing_ops: 1
  slug: kondukto-scanners-api
- baseURL: https://api.kondukto.io/api/v2
  baseurl_source: declared
  description: The Scans API from Kondukto — 10 operation(s) for scans.
  name: Kondukto Scans API
  phrasing_intents:
  - id: get-scans-that-completed
    intent: List scans that finished
    question: Which scans finished in my Kondukto project?
  - id: create-new-scan
    intent: Start a new scan on a branch
    question: How do I start a new scan on a Git branch?
  - id: get-scans-that-failed
    intent: List scans that failed
    question: Which scans failed in my Kondukto project?
  - id: image-scan
    intent: Scan a container image
    question: How do I scan a container image for vulnerabilities?
  - id: import-scan-result
    intent: Import scan results
    question: How do I import results from a scanner into Kondukto?
  - id: get-scans-that-imported
    intent: List imported scans
    question: Which scan results have been imported into Kondukto?
  - id: get-scans-in-the-queue
    intent: List scans waiting in the queue
    question: Which scans are waiting in the Kondukto queue?
  - id: get-scan-detail
    intent: Get a scan's details
    question: What are the details of a specific scan?
  phrasing_ops: 10
  slug: kondukto-scans-api
- baseURL: https://api.kondukto.io/api/v2
  baseurl_source: declared
  description: The Teams API from Kondukto — 5 operation(s) for teams.
  name: Kondukto Teams API
  phrasing_intents:
  - id: get-teams
    intent: List teams
    question: Which teams exist in my Kondukto account?
  - id: create-a-team
    intent: Create a team
    question: How do I create a new team for a product?
  - id: get-teams-with-members
    intent: List teams with their members
    question: Which teams have members assigned, and who are they?
  - id: get-team-details
    intent: Get a team's details
    question: Who is the issue owner of a particular team?
  - id: update-a-team
    intent: Update a team's details
    question: Can I rename an existing team?
  - id: delete-a-team
    intent: Delete a team
    question: How do I delete a team I no longer use?
  - id: update-team-members
    intent: Add or remove members from a team
    question: How do I add a developer to a team?
  - id: get-team-members
    intent: List a team's members
    question: Who belongs to a particular team?
  phrasing_ops: 8
  slug: kondukto-teams-api
- baseURL: https://api.kondukto.io/api/v2
  baseurl_source: declared
  description: The Users API from Kondukto — 2 operation(s) for users.
  name: Kondukto Users API
  phrasing_intents:
  - id: get-users
    intent: List users
    question: How do I find the users in my Kondukto account?
  - id: get-user-details
    intent: Get a user's details
    question: What details are stored for a Kondukto user?
  phrasing_ops: 2
  slug: kondukto-users-api
- baseURL: https://api.kondukto.io/api/v2
  baseurl_source: declared
  description: The Vulnerabilities API from Kondukto — 9 operation(s) for vulnerabilities.
  name: Kondukto Vulnerabilities API
  phrasing_intents:
  - id: get-vulnerabilities
    intent: List vulnerabilities (legacy v1)
    question: How do I list vulnerabilities with the older v1 API?
  - id: get-vulnerability-details
    intent: Get a vulnerability (legacy v1)
    question: How do I read one vulnerability with the older v1 API?
  - id: get-vulnerabilities
    intent: List vulnerabilities (v2)
    question: How do I list vulnerabilities with the v2 API?
  - id: create-a-dast-vulnerability
    intent: Import DAST vulnerabilities
    question: How do I import DAST scan results into Kondukto?
  - id: create-an-infra-vulnerability
    intent: Import INFRA vulnerabilities
    question: How do I import infrastructure vulnerabilities?
  - id: create-a-pentest-vulnerability
    intent: Import pentest vulnerabilities
    question: How do I import pentest findings into Kondukto?
  - id: create-a-sast-vulnerability
    intent: Import SAST vulnerabilities
    question: How do I import SAST scan results into Kondukto?
  - id: create-a-sca-vulnerability
    intent: Import SCA vulnerabilities
    question: How do I import SCA vulnerabilities into Kondukto?
  phrasing_ops: 11
  slug: kondukto-vulnerabilities-api
- baseURL: https://api.kondukto.io/api/v2
  baseurl_source: declared
  description: The Import API from Kondukto — 5 operation(s) for import.
  name: Kondukto Import API
  phrasing_intents:
  - id: create-a-sast-vulnerability
    intent: Import SAST scan results
    question: How do I import the results of a static code analysis scan?
  - id: create-a-dast-vulnerability
    intent: Import DAST scan results
    question: How do I import the results of a dynamic application security test?
  - id: create-a-sca-vulnerability
    intent: Import SCA scan results
    question: How do I import the results of a software composition analysis scan?
  - id: create-a-pentest-vulnerability
    intent: Import pentest results
    question: How do I import the results of a penetration test?
  - id: create-an-infra-vulnerability
    intent: Import infrastructure scan results
    question: How do I import the results of an infrastructure security scan?
  phrasing_ops: 5
  slug: kondukto-import-api
- baseURL: https://api.kondukto.io/api/v2
  baseurl_source: declared
  description: The Screenshots API from Kondukto — 2 operation(s) for screenshots.
  name: Kondukto Screenshots API
  phrasing_intents:
  - id: upload-screenshots
    intent: Upload screenshots to a vulnerability
    question: How do I attach a screenshot to a vulnerability?
  - id: delete-a-screenshot
    intent: Delete a screenshot from a vulnerability
    question: How do I remove a screenshot from a vulnerability?
  phrasing_ops: 2
  slug: kondukto-screenshots-api
artifact_total: 49
asyncapis:
- description: ''
  name: Kondukto Webhooks
  slug: kondukto-webhooks
collections:
- collection_type: postman
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers API
  slug: postman-kondukto-authorization-managers-api
- collection_type: postman
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Events API
  slug: postman-kondukto-events-api
- collection_type: postman
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Health API
  slug: postman-kondukto-health-api
- collection_type: postman
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Labels API
  slug: postman-kondukto-labels-api
- collection_type: postman
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Products API
  slug: postman-kondukto-products-api
- collection_type: postman
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Projects API
  slug: postman-kondukto-projects-api
- collection_type: postman
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Scanners API
  slug: postman-kondukto-scanners-api
- collection_type: postman
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Scans API
  slug: postman-kondukto-scans-api
- collection_type: postman
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Teams API
  slug: postman-kondukto-teams-api
- collection_type: postman
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Users API
  slug: postman-kondukto-users-api
- collection_type: postman
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Vulnerabilities API
  slug: postman-kondukto-vulnerabilities-api
- collection_type: open
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers API
  slug: open-kondukto-authorization-managers-api
- collection_type: open
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Events API
  slug: open-kondukto-events-api
- collection_type: open
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Health API
  slug: open-kondukto-health-api
- collection_type: open
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Labels API
  slug: open-kondukto-labels-api
- collection_type: open
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Products API
  slug: open-kondukto-products-api
- collection_type: open
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Projects API
  slug: open-kondukto-projects-api
- collection_type: open
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Scanners API
  slug: open-kondukto-scanners-api
- collection_type: open
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Scans API
  slug: open-kondukto-scans-api
- collection_type: open
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Teams API
  slug: open-kondukto-teams-api
- collection_type: open
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Users API
  slug: open-kondukto-users-api
- collection_type: open
  name: Invicti ASPM (Kondukto) REST API v2 Authorization Managers Vulnerabilities API
  slug: open-kondukto-vulnerabilities-api
common:
- group: commercial
  href: https://artifacts.apis.io/kondukto/finops/kondukto-finops.yml
  title: ''
  type: FinOps
  url: finops/kondukto-finops.yml
- group: commercial
  href: https://artifacts.apis.io/kondukto/plans/kondukto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kondukto-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kondukto/rules/kondukto-rules.yml
  title: ''
  type: Spectral
  url: rules/kondukto-rules.yml
- group: design
  href: https://artifacts.apis.io/kondukto/vocabulary/kondukto-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kondukto-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/kondukto/lifecycle/kondukto-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kondukto-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/kondukto/hosts/kondukto-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kondukto-hosts.yml
- group: build
  href: https://artifacts.apis.io/kondukto/integrations/kondukto-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kondukto-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kondukto/vendors/kondukto-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kondukto-vendors.yml
- group: other
  href: https://artifacts.apis.io/kondukto/capabilities/kondukto-capability-edges.yml
  title: Kondukto Business Capability Map
  type: CapabilityMap
  url: capabilities/kondukto-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/kondukto/overlays/kondukto-aspm-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/kondukto-aspm-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/kondukto/overview
- group: company
  title: ''
  type: Website
  url: https://www.invicti.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kondukto.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kondukto.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kondukto.io/reference/starting-with-kondukto-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kondukto.io/reference/starting-with-kondukto-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kondukto-io
- group: company
  title: ''
  type: Blog
  url: https://www.invicti.com/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.invicti.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.invicti.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.invicti.com/get-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.invicti.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.invicti.com/compliance/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.invicti.com
- group: auth
  title: ''
  type: Security
  url: https://www.invicti.com/.well-known/security.txt
- group: auth
  title: ''
  type: Compliance
  url: https://www.invicti.com/compliance
- group: auth
  href: https://artifacts.apis.io/kondukto/security/kondukto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kondukto-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kondukto/security/kondukto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kondukto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kondukto/well-known/kondukto-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kondukto-security.txt
- group: agent
  href: https://artifacts.apis.io/kondukto/well-known/kondukto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kondukto-well-known.yml
- group: auth
  href: https://artifacts.apis.io/kondukto/security/kondukto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kondukto-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kondukto/authentication/kondukto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kondukto-authentication.yml
- group: design
  href: https://artifacts.apis.io/kondukto/conventions/kondukto-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kondukto-conventions.yml
- group: design
  href: https://artifacts.apis.io/kondukto/errors/kondukto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kondukto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kondukto/data-model/kondukto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kondukto-data-model.yml
- group: design
  href: https://artifacts.apis.io/kondukto/lifecycle/kondukto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kondukto-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/kondukto/changelog/kondukto-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kondukto-changelog.yml
- group: design
  href: https://artifacts.apis.io/kondukto/conformance/kondukto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kondukto-conformance.yml
- group: build
  href: https://artifacts.apis.io/kondukto/packages/kondukto-packages.yml
  title: ''
  type: Packages
  url: packages/kondukto-packages.yml
- group: build
  href: https://artifacts.apis.io/kondukto/packages/kondukto-packages.yml
  title: ''
  type: SDKs
  url: packages/kondukto-packages.yml
- group: build
  href: https://artifacts.apis.io/kondukto/cli/kondukto-cli.yml
  title: ''
  type: CLI
  url: cli/kondukto-cli.yml
- group: commercial
  href: https://artifacts.apis.io/kondukto/plans/kondukto-plans.yml
  title: ''
  type: Plans
  url: plans/kondukto-plans.yml
- group: design
  href: https://artifacts.apis.io/kondukto/asyncapi/kondukto-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kondukto-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/kondukto/mcp/kondukto-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/kondukto-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kondukto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kondukto/llms/kondukto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kondukto-llms.txt
- group: agent
  href: https://artifacts.apis.io/kondukto/agentic-access/kondukto-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kondukto-agentic-access.yml
created: '2026-07-17'
description: Kondukto — now shipped as Invicti ASPM following Invicti Security's acquisition of the company — is an Application Security Posture Management platform that centralizes and automates the AppSec vulnerability management lifecycle. It ingests, deduplicates and correlates findings from more than eighty security scanners across SAST, DAST, SCA, container, infrastructure and pentest testing, enriches them with CWE, CVSS, EPSS, CISA KEV, EUVD threat intelligence and VEX exploitability data, and routes them to owning teams through Jira, GitLab, ServiceNow and webhook issue managers. Kondukto publishes a documented REST API v2 covering projects, products, teams, labels, scans and vulnerabilities, an open-source Go command-line client (KDT) that drives the same API from CI/CD pipelines, and a webhook surface for both outbound platform events and customer-hosted issue managers. The platform is deployed per customer, so the API host is deployment-specific.
finops:
- has_sources: true
  method: derived
  name: Kondukto Finops
  primary_unit: pentest
  service_category: ''
  slug: kondukto-finops
  template: false
image: https://cdn.kondukto.io/img/logo/a990cbe5-f31f-49a0-a135-2ea0b7abb0ec.png
layout: provider
modified: '2026-07-19'
name: Kondukto
nav: Providers
network: true
overview: 'Kondukto publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Authorization Managers API, Events API, Health API, and 10 more. Tagged areas include Company, Application Security, ASPM, Vulnerability Management, and DevSecOps.


  The Kondukto catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kondukto''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 40 more developer resources.'
plans:
- name: Kondukto Plans Pricing
  plan_count: 1
  slug: kondukto-plans-pricing
- name: Kondukto Plans
  plan_count: 4
  slug: kondukto-plans
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Kondukto API Rules
  rule_count: 56
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 9
  slug: kondukto-rules
score:
  band: strong
  composite: 64.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.94
      facet: regulatory
      mean: 15.1
      score: 34.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.77
  coverage:
    artifact_dirs: 39
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 59.6
    developer_ergonomics: 75.0
    discoverability: 73.2
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 15.4
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kondukto/kondukto-2026-07-25T224148.png
security:
- kind: authentication
  name: Kondukto Authentication
  slug: kondukto-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Kondukto Domain Security
  slug: kondukto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kondukto Vulnerability Disclosure
  slug: kondukto-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Kondukto Trust Center
  slug: kondukto-trust-center
  summary_line: SOC 2 Type 2 – Our SOC 2 Type 2 report validates internal controls and systems related to security availability, processing integrity, confidentiality, and data privacy. (invicti.com/compliance), ISO 27001:2025 – Our Information Security Management Systems meet international security standards in data protection. (invicti.com/compliance)
skill_count: 4
skills:
- name: gate-a-release-on-security-criteria
  slug: kondukto-gate-release-on-security-criteria
  url: https://artifacts.apis.io/kondukto/skills/kondukto-gate-release-on-security-criteria.md
- name: manage-teams-products-and-finding-ownership
  slug: kondukto-manage-teams-and-ownership
  url: https://artifacts.apis.io/kondukto/skills/kondukto-manage-teams-and-ownership.md
- name: onboard-a-project-and-run-its-first-scan
  slug: kondukto-onboard-project-and-scan
  url: https://artifacts.apis.io/kondukto/skills/kondukto-onboard-project-and-scan.md
- name: search-and-triage-vulnerabilities
  slug: kondukto-triage-vulnerabilities
  url: https://artifacts.apis.io/kondukto/skills/kondukto-triage-vulnerabilities.md
slug: kondukto
tags:
- Company
- Application Security
- ASPM
- Vulnerability Management
- DevSecOps
- Security Orchestration
- SAST
- DAST
- Software Composition Analysis
- Container Security
- SBOM
- Security Testing
- CI/CD
- Security
- Developer Tools
website: https://www.invicti.com
---

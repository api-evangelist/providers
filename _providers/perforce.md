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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Perforce Agentic Access
  operation_count: 27
  slug: perforce-agentic-access
  summary_line: 27 operations · 15 acting
api_count: 1
apis:
- description: Technology Preview REST API introduced with P4 Server 2025.2, providing a new way to automate workflows and integrate P4 with other tools via standard HTTP endpoints for server info, depots, files, an
  name: Perforce P4 REST API
  slug: perforce-p4-rest-api
- description: API for Hansoft agile project management, providing access to project planning, tracking, and reporting capabilities.
  name: Perforce Hansoft API
  slug: perforce-hansoft-api
- description: GraphQL and REST API for P4 Plan (formerly Hansoft) agile project management, supporting queries, mutations, and real-time subscriptions for planning views, sprints, tasks, and user management.
  name: Perforce P4 Plan API
  slug: perforce-p4-plan-api
- description: REST API for Helix ALM application lifecycle management platform, enabling automation of tasks and development of integrations for requirements management, issue tracking, and test case management.
  name: Perforce Helix ALM REST API
  slug: perforce-helix-alm-rest-api
- description: 'REST API for Helix TeamHub source code repository management platform, providing access to repositories, projects, users, and company resources across Git, Mercurial, Subversion, and other repository '
  name: Perforce Helix TeamHub API
  slug: perforce-helix-teamhub-api
- description: REST API for P4 DAM (Digital Asset Management), enabling integration with digital asset workflows for finding, reviewing, sharing, and managing versioned assets stored in Helix Core.
  name: Perforce P4 DAM REST API
  slug: perforce-p4-dam-rest-api
- description: REST API for P4 Search, providing indexing and search capabilities across Helix Core servers to support code review, file content search, and changelist description search.
  name: Perforce P4 Search API
  slug: perforce-p4-search-api
- description: REST API for the Helix Authentication Service, a Node.js based authentication protocol integration service supporting OpenID Connect and SAML 2.0 for authenticating users across Perforce products.
  name: Perforce Helix Authentication Service API
  slug: perforce-helix-authentication-service-api
- baseURL: https://api.perforce.com/helix-core/v1
  baseurl_source: declared
  description: Endpoints for viewing and creating activity stream entries.
  name: Perforce Activity API
  phrasing_intents:
  - id: listActivity
    intent: List activity stream entries
    question: What has happened in the activity stream recently?
  - id: createActivity
    intent: Post an entry to the activity stream
    question: How do I post a custom message to the activity stream?
  phrasing_ops: 2
  slug: perforce-activity-api
- baseURL: https://api.perforce.com/helix-core/v1
  baseurl_source: declared
  description: Endpoints for inspecting changelists and their relationships.
  name: Perforce Changes API
  phrasing_intents:
  - id: getChangeAffectsProjects
    intent: List projects and branches a change touches
    question: Which projects and branches does a given changelist affect?
  - id: getChangeDefaultReviewers
    intent: List default reviewers for a change
    question: Who are the default reviewers for a change's branches?
  - id: checkChange
    intent: Check a change against workflow rules
    question: Can I run the strict or shelve workflow checks on a change before submitting it?
  phrasing_ops: 3
  slug: perforce-changes-api
- baseURL: https://api.perforce.com/helix-core/v1
  baseurl_source: declared
  description: Endpoints for managing review and changelist comments.
  name: Perforce Comments API
  phrasing_intents:
  - id: listComments
    intent: List comments on reviews or changelists
    question: What comments have been left on a review?
  - id: createComment
    intent: Comment on a review or changelist
    question: How do I leave a comment on a review?
  - id: editComment
    intent: Edit an existing comment
    question: Can I change the text of a comment I already posted?
  - id: sendCommentNotification
    intent: Send or preview a comment notification
    question: How do I send a notification for pending comments on a review?
  phrasing_ops: 4
  slug: perforce-comments-api
- baseURL: https://api.perforce.com/helix-core/v1
  baseurl_source: declared
  description: Endpoints for managing Swarm projects.
  name: Perforce Projects API
  phrasing_intents:
  - id: listProjects
    intent: List Swarm projects
    question: Which code review projects exist in my Swarm instance?
  - id: createProject
    intent: Create a Swarm project
    question: How do I create a new code review project with members and a workflow?
  - id: getProject
    intent: Get a Swarm project's details
    question: What branches, members and settings does a particular project have?
  - id: updateProject
    intent: Update a Swarm project
    question: Can I rename a project or change its members?
  - id: deleteProject
    intent: Delete a Swarm project
    question: How do I delete a code review project I no longer need?
  phrasing_ops: 5
  slug: perforce-projects-api
- baseURL: https://api.perforce.com/helix-core/v1
  baseurl_source: declared
  description: Endpoints for managing code reviews.
  name: Perforce Reviews API
  phrasing_intents:
  - id: listReviews
    intent: List code reviews
    question: Which code reviews have I been assigned?
  - id: createReview
    intent: Create a review from a changelist
    question: How do I start a code review of a submitted changelist?
  - id: getReview
    intent: Get a code review's details
    question: What reviewers and versions are on a review?
  - id: updateReview
    intent: Change a review's description or author
    question: Can I change the author of a review?
  - id: getReviewTransitions
    intent: See a review's state transitions
    question: Which states can a review move to next?
  - id: transitionReviewState
    intent: Move a review to a new state
    question: How do I approve a review and commit it?
  - id: addChangeToReview
    intent: Add a changelist to a review
    question: How do I add another changelist to an existing review?
  - id: setReviewVote
    intent: Vote on a review
    question: How do I up-vote or down-vote a review?
  phrasing_ops: 12
  slug: perforce-reviews-api
- baseURL: https://api.perforce.com/helix-core/v1
  baseurl_source: declared
  description: Endpoints for retrieving Swarm server version information.
  name: Perforce Version API
  phrasing_intents:
  - id: getVersion
    intent: Get the Helix Swarm server version
    question: Which version of Helix Swarm is my server running?
  phrasing_ops: 1
  slug: perforce-version-api
artifact_total: 98
collections:
- collection_type: postman
  name: Perforce Helix Swarm Activity API
  slug: postman-perforce-activity-api
- collection_type: postman
  name: Perforce Helix Swarm Activity Changes API
  slug: postman-perforce-changes-api
- collection_type: postman
  name: Perforce Helix Swarm Activity Comments API
  slug: postman-perforce-comments-api
- collection_type: postman
  name: Perforce Helix Swarm Activity Projects API
  slug: postman-perforce-projects-api
- collection_type: postman
  name: Perforce Helix Swarm Activity Reviews API
  slug: postman-perforce-reviews-api
- collection_type: postman
  name: Perforce Helix Swarm Activity Version API
  slug: postman-perforce-version-api
- collection_type: open
  name: Perforce Helix Swarm Activity API
  slug: open-perforce-activity-api
- collection_type: open
  name: Perforce Helix Swarm Activity Changes API
  slug: open-perforce-changes-api
- collection_type: open
  name: Perforce Helix Swarm Activity Comments API
  slug: open-perforce-comments-api
- collection_type: open
  name: Perforce Helix Swarm API
  slug: open-perforce-helix-swarm
- collection_type: open
  name: Perforce Helix Swarm Activity Projects API
  slug: open-perforce-projects-api
- collection_type: open
  name: Perforce Helix Swarm Activity Version API
  slug: open-perforce-version-api
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.perforce.com/
- group: design
  href: https://artifacts.apis.io/perforce/rules/perforce-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/perforce-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/perforce/rules/perforce-rules.yml
  title: ''
  type: Spectral
  url: rules/perforce-rules.yml
- group: design
  href: https://artifacts.apis.io/perforce/rules/perforce-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/perforce-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/perforce/json-ld/perforce-helix-swarm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/perforce-helix-swarm-context.jsonld
- group: design
  href: https://artifacts.apis.io/perforce/vocabulary/perforce-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/perforce-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/perforce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/perforce/data-model/perforce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/perforce-data-model.yml
- group: design
  href: https://artifacts.apis.io/perforce/errors/perforce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/perforce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/perforce/conformance/perforce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perforce-conformance.yml
- group: other
  href: https://artifacts.apis.io/perforce/overlays/perforce-activity-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/perforce-activity-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/perforce/llms/perforce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perforce-llms.txt
- group: agent
  href: https://artifacts.apis.io/perforce/well-known/perforce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perforce-well-known.yml
- group: other
  href: https://artifacts.apis.io/perforce/hosts/perforce-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/perforce-hosts.yml
- group: build
  href: https://artifacts.apis.io/perforce/integrations/perforce-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/perforce-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/perforce/vendors/perforce-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/perforce-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.perforce.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.perforce.com/press
- group: commercial
  href: https://artifacts.apis.io/perforce/plans/perforce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perforce-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/perforce/rate-limits/perforce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/perforce-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/perforce/finops/perforce-finops.yml
  title: ''
  type: FinOps
  url: finops/perforce-finops.yml
- group: other
  href: https://artifacts.apis.io/perforce/capabilities/perforce-capability-edges.yml
  title: Perforce Business Capability Map
  type: X-CapabilityMap
  url: capabilities/perforce-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.perforce.com/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/perforce/helix-authentication-service/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/perforce/helix-authentication-service/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/perforce/helix-authentication-service/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/perforce/helix-authentication-service/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/perforce/overview
- group: agent
  href: https://artifacts.apis.io/perforce/agentic-access/perforce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/perforce-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/perforce/security/perforce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perforce-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/perforce/authentication/perforce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/perforce-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/perforce
- group: start
  title: ''
  type: GettingStarted
  url: https://www.perforce.com/support/self-service-resources
- group: docs
  title: ''
  type: Documentation
  url: https://www.perforce.com/support/self-service-resources/documentation
- group: company
  title: ''
  type: Blog
  url: https://www.perforce.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.perforce.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.perforce.com
- group: build
  title: ''
  type: Integrations
  url: https://www.perforce.com/plugins-integrations
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/perforce
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.perforce.com/terms-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.perforce.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.perforce.com/contact-us
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/perforce/p4mcp-server
- group: other
  href: https://artifacts.apis.io/perforce/privacy/perforce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/perforce-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/perforce/p4plan-mcp
created: '2024-01-01'
description: Perforce Software provides enterprise DevOps tools that enable organizations to manage code, digital assets, testing, data, and infrastructure at scale. Its product portfolio includes the P4 version control platform, IP lifecycle management, autonomous testing, data automation, and infrastructure automation solutions for global development and design teams.
examples:
- key_count: 6
  name: Perforce Addchangetoreview Example
  slug: perforce-addchangetoreview-example
- key_count: 6
  name: Perforce Archiveinactivereviews Example
  slug: perforce-archiveinactivereviews-example
- key_count: 6
  name: Perforce Checkchange Example
  slug: perforce-checkchange-example
- key_count: 6
  name: Perforce Cleanupreview Example
  slug: perforce-cleanupreview-example
- key_count: 6
  name: Perforce Createactivity Example
  slug: perforce-createactivity-example
- key_count: 6
  name: Perforce Createcomment Example
  slug: perforce-createcomment-example
- key_count: 6
  name: Perforce Createproject Example
  slug: perforce-createproject-example
- key_count: 6
  name: Perforce Createreview Example
  slug: perforce-createreview-example
- key_count: 6
  name: Perforce Deleteproject Example
  slug: perforce-deleteproject-example
- key_count: 6
  name: Perforce Editcomment Example
  slug: perforce-editcomment-example
- key_count: 6
  name: Perforce Getactiondashboard Example
  slug: perforce-getactiondashboard-example
- key_count: 6
  name: Perforce Getchangeaffectsprojects Example
  slug: perforce-getchangeaffectsprojects-example
- key_count: 6
  name: Perforce Getchangedefaultreviewers Example
  slug: perforce-getchangedefaultreviewers-example
- key_count: 6
  name: Perforce Getproject Example
  slug: perforce-getproject-example
- key_count: 6
  name: Perforce Getreview Example
  slug: perforce-getreview-example
- key_count: 6
  name: Perforce Getreviewtransitions Example
  slug: perforce-getreviewtransitions-example
- key_count: 6
  name: Perforce Getversion Example
  slug: perforce-getversion-example
- key_count: 11
  name: Perforce Helix Swarm Activity Example
  slug: perforce-helix-swarm-activity-example
- key_count: 12
  name: Perforce Helix Swarm Comment Example
  slug: perforce-helix-swarm-comment-example
- key_count: 18
  name: Perforce Helix Swarm Project Example
  slug: perforce-helix-swarm-project-example
- key_count: 22
  name: Perforce Helix Swarm Review Example
  slug: perforce-helix-swarm-review-example
- key_count: 6
  name: Perforce Listactivity Example
  slug: perforce-listactivity-example
- key_count: 6
  name: Perforce Listcomments Example
  slug: perforce-listcomments-example
- key_count: 6
  name: Perforce Listprojects Example
  slug: perforce-listprojects-example
- key_count: 6
  name: Perforce Listreviews Example
  slug: perforce-listreviews-example
- key_count: 6
  name: Perforce Obliteratereview Example
  slug: perforce-obliteratereview-example
- key_count: 6
  name: Perforce Sendcommentnotification Example
  slug: perforce-sendcommentnotification-example
- key_count: 6
  name: Perforce Setreviewvote Example
  slug: perforce-setreviewvote-example
- key_count: 6
  name: Perforce Transitionreviewstate Example
  slug: perforce-transitionreviewstate-example
- key_count: 6
  name: Perforce Updateproject Example
  slug: perforce-updateproject-example
- key_count: 6
  name: Perforce Updatereview Example
  slug: perforce-updatereview-example
features:
- description: Collaborative code review workflows with Helix Swarm supporting inline comments, voting, tasks, and approval gates.
  name: Code Review
- description: Enterprise-scale version control with Helix Core supporting large binary files, distributed development, and atomic changelists.
  name: Version Control
- description: Versioned digital asset workflows with P4 DAM for reviewing, sharing, and managing creative assets stored in Helix Core.
  name: Digital Asset Management
- description: End-to-end ALM with Helix ALM for requirements traceability, issue tracking, and test case management.
  name: Application Lifecycle Management
- description: Agile project management with P4 Plan supporting sprints, backlogs, Gantt charts, and resource planning.
  name: Agile Planning
- description: Single sign-on across Perforce products with Helix Authentication Service supporting OpenID Connect and SAML 2.0.
  name: Authentication Services
finops:
- has_sources: true
  method: generated
  name: Perforce Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: perforce-finops
  template: false
graphqls:
- description: GraphQL and REST API for P4 Plan (formerly Hansoft) agile project management, supporting queries, mutations, and real-time subscriptions for planning views, sprints, tasks, and user management.
  name: Perforce GraphQL API
  slug: perforce-graphql
image: https://www.perforce.com/sites/default/files/perforce-logo.png
integrations:
- description: Trigger builds and report results through Helix Core and Swarm integration plugins for Jenkins CI/CD.
  name: Jenkins
- description: Native Visual Studio integration with P4VS plugin for source control operations from within the IDE.
  name: Visual Studio
- description: Helix Core plugin for Unity game engine enabling version control of game projects directly within the editor.
  name: Unity
- description: Native Helix Core integration with Unreal Engine for versioning game assets and source code.
  name: Unreal Engine
json_schemas:
- name: Activity
  property_count: 11
  slug: perforce-activity
- name: Comment
  property_count: 12
  slug: perforce-comment
- name: Activity
  property_count: 11
  slug: perforce-helix-swarm-activity
- name: Comment
  property_count: 12
  slug: perforce-helix-swarm-comment
- name: Project
  property_count: 18
  slug: perforce-helix-swarm-project
- name: Review
  property_count: 22
  slug: perforce-helix-swarm-review
- name: Project
  property_count: 18
  slug: perforce-project
- name: Perforce Helix Swarm Review
  property_count: 22
  slug: perforce-review
json_structures:
- name: Perforce Helix Swarm Activity Structure
  property_count: 11
  slug: perforce-helix-swarm-activity-structure
- name: Perforce Helix Swarm Comment Structure
  property_count: 12
  slug: perforce-helix-swarm-comment-structure
- name: Perforce Helix Swarm Project Structure
  property_count: 18
  slug: perforce-helix-swarm-project-structure
- name: Perforce Helix Swarm Review Structure
  property_count: 22
  slug: perforce-helix-swarm-review-structure
- name: Perforce Structure
  property_count: 0
  slug: perforce-structure
jsonld:
- class_count: 0
  name: Perforce Context
  property_count: 9
  slug: perforce-context
- class_count: 0
  name: Perforce Helix Swarm Context
  property_count: 0
  slug: perforce-helix-swarm-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: Perforce
nav: Providers
network: true
overview: 'Perforce publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Activity API, Changes API, Comments API, and 11 more. Tagged areas include Version Control, Project Management, Automation, DevOps, and REST API.


  The Perforce catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Perforce''s developer surface includes authentication, getting-started guide, documentation, engineering blog, support, and 40 more developer resources.'
plans:
- name: Perforce Plans Pricing
  plan_count: 5
  slug: perforce-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Perforce Rate Limits
  slug: perforce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Perforce — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: perforce-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Perforce API Rules
  rule_count: 73
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 7
  slug: perforce-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Perforce API Rules
  rule_count: 14
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 5
  slug: perforce-spectral-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: base
      contribution: -0.3
      facet: open_source
      score: 49.8
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.56
  coverage:
    artifact_dirs: 40
    catalog_earned: 61.4
    catalog_earned_first_party: 0.0
    catalog_gap: 53.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.8
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 66.5
    developer_ergonomics: 65.7
    discoverability: 75.0
    operational_transparency: 38.1
  open_source:
    applies: true
    score: 49.8
  previous_composite: 48.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/perforce/perforce-2026-06-20T191608.png
security:
- kind: authentication
  name: Perforce Authentication
  slug: perforce-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Perforce Domain Security
  slug: perforce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: perforce-activity-management
  slug: perforce-activity-management
  url: https://artifacts.apis.io/perforce/skills/perforce-activity-management.md
slug: perforce
tags:
- Version Control
- Project Management
- Automation
- DevOps
- REST API
use_cases:
- description: Manage large game assets and source code with Helix Core providing fast file transfers and atomic changelists for game studios.
  name: Game Development
- description: Version control for chip design files with support for large binary IP blocks and strict access controls.
  name: Semiconductor Design
- description: Manage safety-critical automotive software with full traceability from requirements through testing using Helix ALM.
  name: Automotive Software
- description: Automate CI/CD pipelines with Helix Core triggers, Swarm review gates, and REST API integrations.
  name: DevOps Automation
website: https://www.perforce.com/
---

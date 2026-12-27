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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 0
  name: Filestage Agentic Access
  operation_count: 86
  slug: filestage-io-agentic-access
  summary_line: 86 operations · 57 acting
api_count: 1
apis:
- description: 'Hosted remote MCP server (streamable HTTP) that lets Claude, ChatGPT and other MCP clients read and act on Filestage projects, files, reviews and comments with the signed-in user''s permissions. OAuth '
  name: Filestage MCP Connector
  slug: filestage-mcp
- baseURL: https://api.filestage.io/ext/v2
  baseurl_source: declared
  description: Reviewers and collaborators can leave feedback on file versions as comments
  name: Filestage Comments API
  slug: filestage-io-comments-api
- baseURL: https://api.filestage.io/ext/v2
  baseurl_source: declared
  description: A File is the atomic unit of Filestage in which many operations are centered.
  name: Filestage Files API
  slug: filestage-io-files-api
- baseURL: https://api.filestage.io/ext/v2
  baseurl_source: declared
  description: Folder is an organizational unit that helps users to manage and organize their projects.
  name: Filestage Folders API
  slug: filestage-io-folders-api
- baseURL: https://api.filestage.io/ext/v2
  baseurl_source: declared
  description: The Project templates API from Filestage, for project templates.
  name: Filestage Project templates API
  slug: filestage-io-project-templates-api
- baseURL: https://api.filestage.io/ext/v2
  baseurl_source: declared
  description: Project is the core unit of Filestage. It represents a list of files in Filestage as cards separated by columns called reviewer groups.
  name: Filestage Projects API
  slug: filestage-io-projects-api
- baseURL: https://api.filestage.io/ext/v2
  baseurl_source: declared
  description: Step is a subdivision and logical unit of a project that groups files together and helps users to manage the review process with certain rules.
  name: Filestage Reviewer groups API
  slug: filestage-io-reviewer-groups-api
- baseURL: https://api.filestage.io/ext/v2
  baseurl_source: declared
  description: A reviewer's verdict for a review on a file version.
  name: Filestage Reviews API
  slug: filestage-io-reviews-api
- baseURL: https://api.filestage.io/ext/v2
  baseurl_source: declared
  description: Section is a subdivision unit to keep your files organized and make projects even easier to navigate.
  name: Filestage Sections API
  slug: filestage-io-sections-api
- baseURL: https://api.filestage.io/ext/v2
  baseurl_source: declared
  description: Team Members are the users that have certain permission to activities in your team projects.
  name: Filestage Team members API
  slug: filestage-io-team-members-api
- baseURL: https://api.filestage.io/ext/v2
  baseurl_source: declared
  description: Listen for events on your Filestage account so your integration can automatically trigger reactions.
  name: Filestage Webhooks API
  slug: filestage-io-webhooks-api
artifact_total: 32
asyncapis:
- description: ''
  name: Filestage Io Webhooks
  slug: filestage-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/filestage-io/mcp/filestage-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/filestage-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/filestage-io/agentic-access/filestage-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/filestage-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/filestage-io/rate-limits/filestage-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/filestage-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/filestage-io/plans/filestage-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filestage-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filestage-io/rules/filestage-io-rules.yml
  title: ''
  type: Spectral
  url: rules/filestage-io-rules.yml
- group: design
  href: https://artifacts.apis.io/filestage-io/json-ld/filestage-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/filestage-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/filestage-io/vocabulary/filestage-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/filestage-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/filestage-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/filestage-io/asyncapi/filestage-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/filestage-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/filestage-io/data-model/filestage-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filestage-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/filestage-io/changelog/filestage-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/filestage-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/filestage-io/conventions/filestage-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filestage-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/filestage-io/sandbox/filestage-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/filestage-io-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.filestage.io/
- group: auth
  href: https://artifacts.apis.io/filestage-io/security/filestage-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/filestage-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/filestage-io/scopes/filestage-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/filestage-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/filestage-io/lifecycle/filestage-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/filestage-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/filestage-io/errors/filestage-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/filestage-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/filestage-io/conformance/filestage-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filestage-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/filestage-io/llms/filestage-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filestage-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/filestage-io/well-known/filestage-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/filestage-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/filestage-io/hosts/filestage-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/filestage-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/filestage-io/integrations/filestage-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/filestage-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/filestage-io/vendors/filestage-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/filestage-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/filestage-io/packages/filestage-io-packages.yml
  title: ''
  type: SDKs
  url: packages/filestage-io-packages.yml
- group: build
  href: https://artifacts.apis.io/filestage-io/packages/filestage-io-packages.yml
  title: ''
  type: Packages
  url: packages/filestage-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/filestage-io/authentication/filestage-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filestage-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/filestage-io/security/filestage-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filestage-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filestage.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.filestage.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.filestage.io/docs/api/a3dwkuuqd37h7-welcome-to-our-api-reference
- group: docs
  title: ''
  type: APIReference
  url: https://developers.filestage.io/docs/api/enm7ajg5xthov-filestage-api
- group: start
  title: ''
  type: GettingStarted
  url: https://help.filestage.io/en/articles/6619493-self-serve-api-key-access
- group: operate
  title: ''
  type: Support
  url: https://help.filestage.io/en
- group: company
  title: ''
  type: Blog
  url: https://filestage.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://filestage.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.filestage.io/signup?reason=start-trial
- group: start
  title: ''
  type: Login
  url: https://app.filestage.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.filestage.io/en/articles/8446640-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.filestage.io/en/articles/9268312-privacy-notice
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/filestage
- group: build
  title: ''
  type: Integrations
  url: https://filestage.io/integrations/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/filestage-gmbh/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@FilestageIO
- group: start
  title: ''
  type: X-MCPRegistry
  url: https://registry.modelcontextprotocol.io/v0/servers?search=io.filestage/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.filestage.io/
- group: other
  title: ''
  type: DataResidency
  url: https://filestage.io/pricing/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://help.filestage.io/en/articles/9268312-privacy-notice
created: '2026-12-25'
description: Filestage (Filestage GmbH) is an online proofing and review-approval platform used by brands, agencies and regulated industries to centralize feedback on videos, PDFs, artwork, packaging, websites and audio, run multi-stage reviewer-group workflows and keep an auditable record of approvals. Its developer program publishes a REST API (v2, bearer API keys, available on Business and Enterprise plans) for projects, files, reviewer groups, reviews, comments, folders, team members, project templates and webhooks, plus a hosted remote MCP connector (OAuth) for Claude, ChatGPT and other MCP clients.
json_schemas:
- name: Comment
  property_count: 18
  slug: filestage-io-comment
- name: File
  property_count: 8
  slug: filestage-io-file
- name: Project
  property_count: 8
  slug: filestage-io-project
- name: Review
  property_count: 8
  slug: filestage-io-review
- name: Reviewer Group
  property_count: 6
  slug: filestage-io-step
- name: Reviewer groups settings
  property_count: 13
  slug: filestage-io-step-settings
jsonld:
- class_count: 49
  name: Filestage Io Context
  property_count: 83
  slug: filestage-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.filestage.io requiring OAuth.
  name: Filestage MCP Connector
  slug: filestage-mcp-connector
modified: '2026-12-25'
name: Filestage
nav: Providers
network: true
overview: 'Filestage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Comments API, Files API, Folders API, and 8 more. Tagged areas include Company, Online Proofing, Review And Approval, Creative Collaboration, and Content Governance.


  The Filestage catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Filestage''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, support, and 41 more developer resources.'
plans:
- name: Filestage Plans Pricing
  plan_count: 4
  slug: filestage-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 7
  name: Filestage Rate Limits
  slug: filestage-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Filestage API Rules
  rule_count: 68
  severity_counts:
    error: 46
    hint: 0
    info: 6
    warn: 16
  slug: filestage-io-rules
scopes:
- name: Filestage Scopes
  scope_count: 1
  slug: filestage-io-scopes
  summary_line: 1 scope
score:
  band: exemplar
  composite: 69.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.18
  coverage:
    artifact_dirs: 29
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 77.2
    developer_ergonomics: 71.5
    discoverability: 71.7
    operational_transparency: 54.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Filestage Authentication
  slug: filestage-io-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Filestage Domain Security
  slug: filestage-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Filestage Trust Center
  slug: filestage-io-trust-center
  summary_line: ISO 27001:2022, SOC 2
skill_count: 4
skills:
- name: filestage-io-collect-feedback
  slug: filestage-io-collect-feedback
  url: https://artifacts.apis.io/filestage-io/skills/filestage-io-collect-feedback.md
- name: filestage-io-run-review-decision
  slug: filestage-io-run-review-decision
  url: https://artifacts.apis.io/filestage-io/skills/filestage-io-run-review-decision.md
- name: filestage-io-set-up-review-project
  slug: filestage-io-set-up-review-project
  url: https://artifacts.apis.io/filestage-io/skills/filestage-io-set-up-review-project.md
- name: filestage-io-subscribe-webhooks
  slug: filestage-io-subscribe-webhooks
  url: https://artifacts.apis.io/filestage-io/skills/filestage-io-subscribe-webhooks.md
slug: filestage-io
tags:
- Company
- Online Proofing
- Review And Approval
- Creative Collaboration
- Content Governance
- Marketing Compliance
- Workflow Automation
- MCP
- Webhook
website: https://filestage.io/
---

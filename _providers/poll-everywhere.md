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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Poll Everywhere Agentic Access
  operation_count: 26
  slug: poll-everywhere-agentic-access
  summary_line: 26 operations · 9 acting
api_count: 1
apis:
- description: A hosted Model Context Protocol server over Streamable HTTP that offers the Poll Everywhere API's eligible endpoints to AI assistants as tools (polls_list, polls_create, folders_create and so on), aut
  name: Poll Everywhere MCP Server
  slug: poll-everywhere-mcp-server
- baseURL: https://pe.app/api
  baseurl_source: declared
  description: The Folders API from Poll Everywhere, for folders.
  name: Poll Everywhere Folders API
  slug: poll-everywhere-folders-api
- baseURL: https://pe.app/api
  baseurl_source: declared
  description: The Key API from Poll Everywhere, for key.
  name: Poll Everywhere Key API
  slug: poll-everywhere-key-api
- baseURL: https://pe.app/api
  baseurl_source: declared
  description: The Participants API from Poll Everywhere, for participants.
  name: Poll Everywhere Participants API
  slug: poll-everywhere-participants-api
- baseURL: https://pe.app/api
  baseurl_source: declared
  description: The Poll responses API from Poll Everywhere, for poll responses.
  name: Poll Everywhere Poll responses API
  slug: poll-everywhere-poll-responses-api
- baseURL: https://pe.app/api
  baseurl_source: declared
  description: The Polls API from Poll Everywhere, for polls.
  name: Poll Everywhere Polls API
  slug: poll-everywhere-polls-api
- baseURL: https://pe.app/api
  baseurl_source: declared
  description: The Presenters API from Poll Everywhere, for presenters.
  name: Poll Everywhere Presenters API
  slug: poll-everywhere-presenters-api
- baseURL: https://pe.app/api
  baseurl_source: declared
  description: The Slides API from Poll Everywhere, for slides.
  name: Poll Everywhere Slides API
  slug: poll-everywhere-slides-api
- baseURL: https://pe.app/api
  baseurl_source: declared
  description: The Survey responses API from Poll Everywhere, for survey responses.
  name: Poll Everywhere Survey responses API
  slug: poll-everywhere-survey-responses-api
- baseURL: https://pe.app/api
  baseurl_source: declared
  description: The Surveys API from Poll Everywhere, for surveys.
  name: Poll Everywhere Surveys API
  slug: poll-everywhere-surveys-api
- baseURL: https://pe.app/api
  baseurl_source: declared
  description: The Themes API from Poll Everywhere, for themes.
  name: Poll Everywhere Themes API
  slug: poll-everywhere-themes-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/poll-everywhere/agentic-access/poll-everywhere-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/poll-everywhere-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/poll-everywhere/rate-limits/poll-everywhere-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/poll-everywhere-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/poll-everywhere/plans/poll-everywhere-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/poll-everywhere-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/poll-everywhere/rules/poll-everywhere-rules.yml
  title: ''
  type: Spectral
  url: rules/poll-everywhere-rules.yml
- group: design
  href: https://artifacts.apis.io/poll-everywhere/json-ld/poll-everywhere-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/poll-everywhere-context.jsonld
- group: design
  href: https://artifacts.apis.io/poll-everywhere/vocabulary/poll-everywhere-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/poll-everywhere-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/poll-everywhere/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/poll-everywhere/data-model/poll-everywhere-data-model.yml
  title: ''
  type: DataModel
  url: data-model/poll-everywhere-data-model.yml
- group: operate
  href: https://artifacts.apis.io/poll-everywhere/changelog/poll-everywhere-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/poll-everywhere-changelog.yml
- group: design
  href: https://artifacts.apis.io/poll-everywhere/conventions/poll-everywhere-conventions.yml
  title: ''
  type: Conventions
  url: conventions/poll-everywhere-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.polleverywhere.com/security
- group: operate
  href: https://artifacts.apis.io/poll-everywhere/lifecycle/poll-everywhere-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/poll-everywhere-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://pollev-status.com/
- group: design
  href: https://artifacts.apis.io/poll-everywhere/lifecycle/poll-everywhere-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/poll-everywhere-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/poll-everywhere/errors/poll-everywhere-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/poll-everywhere-error-codes.yml
- group: design
  href: https://artifacts.apis.io/poll-everywhere/errors/poll-everywhere-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/poll-everywhere-problem-types.yml
- group: design
  href: https://artifacts.apis.io/poll-everywhere/conformance/poll-everywhere-conformance.yml
  title: ''
  type: Conformance
  url: conformance/poll-everywhere-conformance.yml
- group: agent
  href: https://artifacts.apis.io/poll-everywhere/llms/poll-everywhere-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poll-everywhere-llms.txt
- group: build
  href: https://artifacts.apis.io/poll-everywhere/mcp/poll-everywhere-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/poll-everywhere-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/poll-everywhere/mcp/poll-everywhere-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/poll-everywhere-mcp.yml
- group: auth
  href: https://artifacts.apis.io/poll-everywhere/well-known/poll-everywhere-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/poll-everywhere-security.txt
- group: agent
  href: https://artifacts.apis.io/poll-everywhere/well-known/poll-everywhere-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poll-everywhere-well-known.yml
- group: other
  href: https://artifacts.apis.io/poll-everywhere/hosts/poll-everywhere-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/poll-everywhere-hosts.yml
- group: build
  href: https://artifacts.apis.io/poll-everywhere/integrations/poll-everywhere-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/poll-everywhere-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/poll-everywhere/vendors/poll-everywhere-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/poll-everywhere-vendors.yml
- group: build
  href: https://artifacts.apis.io/poll-everywhere/packages/poll-everywhere-packages.yml
  title: ''
  type: SDKs
  url: packages/poll-everywhere-packages.yml
- group: build
  href: https://artifacts.apis.io/poll-everywhere/packages/poll-everywhere-packages.yml
  title: ''
  type: Packages
  url: packages/poll-everywhere-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.polleverywhere.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.polleverywhere.com/app/releases/google-slides
- group: auth
  href: https://artifacts.apis.io/poll-everywhere/authentication/poll-everywhere-authentication.yml
  title: ''
  type: Authentication
  url: authentication/poll-everywhere-authentication.yml
- group: auth
  href: https://artifacts.apis.io/poll-everywhere/security/poll-everywhere-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/poll-everywhere-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/poll-everywhere/security/poll-everywhere-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/poll-everywhere-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/poll-everywhere/security/poll-everywhere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poll-everywhere-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.polleverywhere.com
- group: company
  title: ''
  type: Blog
  url: https://blog.polleverywhere.com/
- group: start
  title: ''
  type: Login
  url: https://www.polleverywhere.com/start
- group: start
  title: ''
  type: SignUp
  url: https://www.polleverywhere.com/start?signup=true
- group: commercial
  title: ''
  type: Pricing
  url: https://www.polleverywhere.com/plans
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.polleverywhere.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.polleverywhere.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.polleverywhere.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pe.app/api/guide.md
- group: docs
  title: ''
  type: APIReference
  url: https://pe.app/api/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://support.polleverywhere.com/pe2/poll-everywhere-2.0-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/polleverywhere
- group: operate
  title: ''
  type: Roadmap
  url: https://pe.app/a/roadmap
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/poll-everywhere-inc./
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://www.polleverywhere.com/accessibility
- group: other
  title: ''
  type: Subprocessors
  url: https://www.polleverywhere.com/third-party-service-providers
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.polleverywhere.com/data-privacy-framework
created: '2026-12-23'
description: Poll Everywhere runs live polls, quizzes, word clouds, competitions, surveys and Q&A for audiences of any size, presented from PowerPoint, Google Slides, Keynote or a browser, with participants joining from any browser and no app. Poll Everywhere 2.0 ships a public JSON REST API at pe.app/api (Bearer API keys, dated API versions) to create, change, delete and organize polls, slides and folders and read surveys and themes, with Enterprise plans adding poll and survey response exports and organization reports, plus a hosted Model Context Protocol server at pe.app/api/mcp that exposes the authoring endpoints to AI agents. San Francisco-based and Y Combinator-backed.
image: https://www.polleverywhere.com/favicon.ico
json_schemas:
- name: Key
  property_count: 11
  slug: poll-everywhere-key
- name: PollDetail
  property_count: 12
  slug: poll-everywhere-poll-detail
- name: PollResponse
  property_count: 21
  slug: poll-everywhere-poll-response
- name: Presenter
  property_count: 15
  slug: poll-everywhere-presenter
- name: Slide
  property_count: 27
  slug: poll-everywhere-slide
- name: SurveyResponse
  property_count: 16
  slug: poll-everywhere-survey-response
jsonld:
- class_count: 22
  name: Poll Everywhere Context
  property_count: 103
  slug: poll-everywhere-context
layout: provider
mcp_servers:
- description: Remote MCP server at pe.app requiring an API key; 21 tools listed.
  name: Poll Everywhere MCP Server
  slug: poll-everywhere-mcp-server
modified: '2026-12-23'
name: Poll Everywhere
nav: Providers
network: true
overview: 'Poll Everywhere publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Folders API, Key API, Participants API, and 8 more. Tagged areas include Company, Audience Response, Live Polling, Surveys, and Education Technology.


  The Poll Everywhere catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Poll Everywhere''s developer surface includes changelog, authentication, engineering blog, signup flow, pricing, support, documentation, and 43 more developer resources.'
plans:
- name: Poll Everywhere Plans Pricing
  plan_count: 5
  slug: poll-everywhere-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Poll Everywhere Rate Limits
  slug: poll-everywhere-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Poll Everywhere API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 6
  slug: poll-everywhere-rules
score:
  band: exemplar
  composite: 69.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.25
      facet: regulatory
      mean: 18.4
      score: 46.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.4
  coverage:
    artifact_dirs: 26
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 71.8
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 83.3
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 46.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Poll Everywhere Authentication
  slug: poll-everywhere-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Poll Everywhere Domain Security
  slug: poll-everywhere-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Poll Everywhere Vulnerability Disclosure
  slug: poll-everywhere-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Poll Everywhere Trust Center
  slug: poll-everywhere-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, ISO/IEC 27701:2019, ISO/IEC 42001:2023, PCI DSS, HIPAA, GDPR
skill_count: 4
skills:
- name: poll-everywhere-build-a-poll
  slug: poll-everywhere-build-a-poll
  url: https://artifacts.apis.io/poll-everywhere/skills/poll-everywhere-build-a-poll.md
- name: poll-everywhere-export-responses
  slug: poll-everywhere-export-responses
  url: https://artifacts.apis.io/poll-everywhere/skills/poll-everywhere-export-responses.md
- name: poll-everywhere-organize-polls-in-folders
  slug: poll-everywhere-organize-polls-in-folders
  url: https://artifacts.apis.io/poll-everywhere/skills/poll-everywhere-organize-polls-in-folders.md
- name: using-poll-everywhere
  slug: poll-everywhere-using-poll-everywhere
  url: https://artifacts.apis.io/poll-everywhere/skills/poll-everywhere-using-poll-everywhere.md
slug: poll-everywhere
tags:
- Company
- Audience Response
- Live Polling
- Surveys
- Education Technology
- Presentations
- Event
- MCP
website: https://www.polleverywhere.com
---

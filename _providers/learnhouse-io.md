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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 661
  human_in_the_loop: 29
  name: LearnHouse Agentic Access
  operation_count: 1096
  slug: learnhouse-io-agentic-access
  summary_line: 1096 operations · 661 acting · 29 human-in-the-loop
api_count: 2
apis:
- description: Remote Model Context Protocol server that lets AI apps such as Claude, ChatGPT, Cursor and VS Code list and build courses, edit pages, grade assignments and report on learners in LearnHouse. Users sig
  name: LearnHouse MCP Server
  slug: learnhouse-mcp-server
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The activities API from LearnHouse, for activities.
  name: LearnHouse Activities API
  slug: learnhouse-io-activities-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The activities-internal API from LearnHouse, for activities-internal.
  name: LearnHouse Activities Internal API
  slug: learnhouse-io-activities-internal-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The activity-comments API from LearnHouse, for activity-comments.
  name: LearnHouse Activity Comments API
  slug: learnhouse-io-activity-comments-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The admin API from LearnHouse, for admin.
  name: LearnHouse Admin API
  slug: learnhouse-io-admin-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The affiliates API from LearnHouse, for affiliates.
  name: LearnHouse Affiliates API
  slug: learnhouse-io-affiliates-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The ai API from LearnHouse, for ai.
  name: LearnHouse AI API
  slug: learnhouse-io-ai-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The ai-credits API from LearnHouse, for ai-credits.
  name: LearnHouse AI Credits API
  slug: learnhouse-io-ai-credits-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The analytics API from LearnHouse, for analytics.
  name: LearnHouse Analytics API
  slug: learnhouse-io-analytics-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The api-tokens API from LearnHouse, for api-tokens.
  name: LearnHouse API Tokens API
  slug: learnhouse-io-api-tokens-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The assignment-gen API from LearnHouse, for assignment-gen.
  name: LearnHouse Assignment Gen API
  slug: learnhouse-io-assignment-gen-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The assignments API from LearnHouse, for assignments.
  name: LearnHouse Assignments API
  slug: learnhouse-io-assignments-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The audio API from LearnHouse, for audio.
  name: LearnHouse Audio API
  slug: learnhouse-io-audio-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The auth API from LearnHouse, for auth.
  name: LearnHouse Auth API
  slug: learnhouse-io-auth-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The blocks API from LearnHouse, for blocks.
  name: LearnHouse Blocks API
  slug: learnhouse-io-blocks-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The calendar API from LearnHouse, for calendar.
  name: LearnHouse Calendar API
  slug: learnhouse-io-calendar-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The certifications API from LearnHouse, for certifications.
  name: LearnHouse Certifications API
  slug: learnhouse-io-certifications-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The chapters API from LearnHouse, for chapters.
  name: LearnHouse Chapters API
  slug: learnhouse-io-chapters-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The code-execution API from LearnHouse, for code-execution.
  name: LearnHouse Code Execution API
  slug: learnhouse-io-code-execution-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The code_submissions API from LearnHouse, for code_submissions.
  name: LearnHouse Code Submissions API
  slug: learnhouse-io-code-submissions-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The communities API from LearnHouse, for communities.
  name: LearnHouse Communities API
  slug: learnhouse-io-communities-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The company_seats API from LearnHouse, for company_seats.
  name: LearnHouse Company Seats API
  slug: learnhouse-io-company-seats-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The Content API from LearnHouse, for content.
  name: LearnHouse Content API
  slug: learnhouse-io-content-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The contributions API from LearnHouse, for contributions.
  name: LearnHouse Contributions API
  slug: learnhouse-io-contributions-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The course-translations API from LearnHouse, for course-translations.
  name: LearnHouse Course Translations API
  slug: learnhouse-io-course-translations-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The courseplanning API from LearnHouse, for courseplanning.
  name: LearnHouse Courseplanning API
  slug: learnhouse-io-courseplanning-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The courses API from LearnHouse, for courses.
  name: LearnHouse Courses API
  slug: learnhouse-io-courses-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The custom-domains API from LearnHouse, for custom-domains.
  name: LearnHouse Custom Domains API
  slug: learnhouse-io-custom-domains-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The discussions API from LearnHouse, for discussions.
  name: LearnHouse Discussions API
  slug: learnhouse-io-discussions-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The editor-templates API from LearnHouse, for editor-templates.
  name: LearnHouse Editor Templates API
  slug: learnhouse-io-editor-templates-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The editor-variables API from LearnHouse, for editor-variables.
  name: LearnHouse Editor Variables API
  slug: learnhouse-io-editor-variables-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The emails API from LearnHouse, for emails.
  name: LearnHouse Emails API
  slug: learnhouse-io-emails-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The episodes API from LearnHouse, for episodes.
  name: LearnHouse Episodes API
  slug: learnhouse-io-episodes-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The Feature Configuration API from LearnHouse, for feature configuration.
  name: LearnHouse Feature Configuration API
  slug: learnhouse-io-feature-configuration-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The folders API from LearnHouse, for folders.
  name: LearnHouse Folders API
  slug: learnhouse-io-folders-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The health API from LearnHouse, for health.
  name: LearnHouse Health API
  slug: learnhouse-io-health-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The images API from LearnHouse, for images.
  name: LearnHouse Images API
  slug: learnhouse-io-images-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The instance API from LearnHouse, for instance.
  name: LearnHouse Instance API
  slug: learnhouse-io-instance-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The integrations API from LearnHouse, for integrations.
  name: LearnHouse Integrations API
  slug: learnhouse-io-integrations-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The landing API from LearnHouse, for landing.
  name: LearnHouse Landing API
  slug: learnhouse-io-landing-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The learner-notes API from LearnHouse, for learner-notes.
  name: LearnHouse Learner Notes API
  slug: learnhouse-io-learner-notes-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The LearnHouse API from LearnHouse, for learnhouse.
  name: LearnHouse Learn House API
  slug: learnhouse-io-learnhouse-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The magicblocks API from LearnHouse, for magicblocks.
  name: LearnHouse Magicblocks API
  slug: learnhouse-io-magicblocks-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The mcp API from LearnHouse, for mcp.
  name: LearnHouse MCP API
  slug: learnhouse-io-mcp-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The media API from LearnHouse, for media.
  name: LearnHouse Media API
  slug: learnhouse-io-media-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The messaging API from LearnHouse, for messaging.
  name: LearnHouse Messaging API
  slug: learnhouse-io-messaging-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The migration API from LearnHouse, for migration.
  name: LearnHouse Migration API
  slug: learnhouse-io-migration-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The moderation API from LearnHouse, for moderation.
  name: LearnHouse Moderation API
  slug: learnhouse-io-moderation-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The monitoring API from LearnHouse, for monitoring.
  name: LearnHouse Monitoring API
  slug: learnhouse-io-monitoring-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The notifications API from LearnHouse, for notifications.
  name: LearnHouse Notifications API
  slug: learnhouse-io-notifications-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The onboarding API from LearnHouse, for onboarding.
  name: LearnHouse Onboarding API
  slug: learnhouse-io-onboarding-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The orgs API from LearnHouse, for orgs.
  name: LearnHouse Orgs API
  slug: learnhouse-io-orgs-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The packs API from LearnHouse, for packs.
  name: LearnHouse Packs API
  slug: learnhouse-io-packs-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The paths API from LearnHouse, for paths.
  name: LearnHouse Paths API
  slug: learnhouse-io-paths-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The payments API from LearnHouse, for payments.
  name: LearnHouse Payments API
  slug: learnhouse-io-payments-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The people API from LearnHouse, for people.
  name: LearnHouse People API
  slug: learnhouse-io-people-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The plans API from LearnHouse, for plans.
  name: LearnHouse Plans API
  slug: learnhouse-io-plans-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The podcasts API from LearnHouse, for podcasts.
  name: LearnHouse Podcasts API
  slug: learnhouse-io-podcasts-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The quiz API from LearnHouse, for quiz.
  name: LearnHouse Quiz API
  slug: learnhouse-io-quiz-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The rag API from LearnHouse, for rag.
  name: LearnHouse Rag API
  slug: learnhouse-io-rag-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The roles API from LearnHouse, for roles.
  name: LearnHouse Roles API
  slug: learnhouse-io-roles-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The scenario API from LearnHouse, for scenario.
  name: LearnHouse Scenario API
  slug: learnhouse-io-scenario-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The search API from LearnHouse, for search.
  name: LearnHouse Search API
  slug: learnhouse-io-search-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The seo API from LearnHouse, for seo.
  name: LearnHouse Seo API
  slug: learnhouse-io-seo-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The stream API from LearnHouse, for stream.
  name: LearnHouse Stream API
  slug: learnhouse-io-stream-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The tools/advanced API from LearnHouse, for tools/advanced.
  name: LearnHouse Tools/advanced API
  slug: learnhouse-io-tools-advanced-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The tools API from LearnHouse, for tools.
  name: LearnHouse Tools API
  slug: learnhouse-io-tools-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The tools/communities API from LearnHouse, for tools/communities.
  name: LearnHouse Tools/communities API
  slug: learnhouse-io-tools-communities-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The tools/content API from LearnHouse, for tools/content.
  name: LearnHouse Tools/content API
  slug: learnhouse-io-tools-content-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The tools/core API from LearnHouse, for tools/core.
  name: LearnHouse Tools/core API
  slug: learnhouse-io-tools-core-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The tools/courses API from LearnHouse, for tools/courses.
  name: LearnHouse Tools/courses API
  slug: learnhouse-io-tools-courses-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The tools/integrations API from LearnHouse, for tools/integrations.
  name: LearnHouse Tools/integrations API
  slug: learnhouse-io-tools-integrations-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The tools/landing API from LearnHouse, for tools/landing.
  name: LearnHouse Tools/landing API
  slug: learnhouse-io-tools-landing-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The tools/library API from LearnHouse, for tools/library.
  name: LearnHouse Tools/library API
  slug: learnhouse-io-tools-library-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The tools/org API from LearnHouse, for tools/org.
  name: LearnHouse Tools/org API
  slug: learnhouse-io-tools-org-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The tools/paths API from LearnHouse, for tools/paths.
  name: LearnHouse Tools/paths API
  slug: learnhouse-io-tools-paths-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The tools/people API from LearnHouse, for tools/people.
  name: LearnHouse Tools/people API
  slug: learnhouse-io-tools-people-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The tools/teaching API from LearnHouse, for tools/teaching.
  name: LearnHouse Tools/teaching API
  slug: learnhouse-io-tools-teaching-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The trail API from LearnHouse, for trail.
  name: LearnHouse Trail API
  slug: learnhouse-io-trail-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The training API from LearnHouse, for training.
  name: LearnHouse Training API
  slug: learnhouse-io-training-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The users API from LearnHouse, for users.
  name: LearnHouse Users API
  slug: learnhouse-io-users-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The utils API from LearnHouse, for utils.
  name: LearnHouse Utils API
  slug: learnhouse-io-utils-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The view_as API from LearnHouse, for view_as.
  name: LearnHouse View As API
  slug: learnhouse-io-view-as-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The webhooks API from LearnHouse, for webhooks.
  name: LearnHouse Webhooks API
  slug: learnhouse-io-webhooks-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The zapier API from LearnHouse, for zapier.
  name: LearnHouse Zapier API
  slug: learnhouse-io-zapier-api
- baseURL: https://api.learnhouse.io
  baseurl_source: declared
  description: The User Groups API from LearnHouse, for user groups.
  name: LearnHouse User Groups API
  slug: learnhouse-io-user-groups-api
artifact_total: 106
asyncapis:
- description: ''
  name: Learnhouse Io Webhooks
  slug: learnhouse-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/learnhouse-io/capabilities/learnhouse-io-capability-edges.yml
  title: LearnHouse Business Capability Map
  type: CapabilityMap
  url: capabilities/learnhouse-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/learnhouse-io/agentic-access/learnhouse-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/learnhouse-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/learnhouse-io/rate-limits/learnhouse-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/learnhouse-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/learnhouse-io/plans/learnhouse-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/learnhouse-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/learnhouse-io/rules/learnhouse-io-rules.yml
  title: ''
  type: Spectral
  url: rules/learnhouse-io-rules.yml
- group: design
  href: https://artifacts.apis.io/learnhouse-io/json-ld/learnhouse-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/learnhouse-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/learnhouse-io/vocabulary/learnhouse-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/learnhouse-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/learnhouse-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/learnhouse-io/asyncapi/learnhouse-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/learnhouse-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/learnhouse-io/data-model/learnhouse-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/learnhouse-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/learnhouse-io/components/learnhouse-io-components.yml
  title: ''
  type: Components
  url: components/learnhouse-io-components.yml
- group: build
  href: https://artifacts.apis.io/learnhouse-io/cli/learnhouse-io-cli.yml
  title: ''
  type: CLI
  url: cli/learnhouse-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/learnhouse-io/changelog/learnhouse-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/learnhouse-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/learnhouse-io/conventions/learnhouse-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/learnhouse-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/learnhouse-io/security/learnhouse-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/learnhouse-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/learnhouse-io/authentication/learnhouse-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/learnhouse-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/learnhouse-io/scopes/learnhouse-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/learnhouse-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/learnhouse-io/lifecycle/learnhouse-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/learnhouse-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/learnhouse-io/errors/learnhouse-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/learnhouse-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/learnhouse-io/conformance/learnhouse-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/learnhouse-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/learnhouse-io/llms/learnhouse-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/learnhouse-io-llms.txt
- group: build
  href: https://artifacts.apis.io/learnhouse-io/mcp/learnhouse-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/learnhouse-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/learnhouse-io/mcp/learnhouse-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/learnhouse-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/learnhouse-io/well-known/learnhouse-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/learnhouse-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/learnhouse-io/hosts/learnhouse-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/learnhouse-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/learnhouse-io/integrations/learnhouse-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/learnhouse-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/learnhouse-io/vendors/learnhouse-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/learnhouse-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/learnhouse-io/packages/learnhouse-io-packages.yml
  title: ''
  type: SDKs
  url: packages/learnhouse-io-packages.yml
- group: build
  href: https://artifacts.apis.io/learnhouse-io/packages/learnhouse-io-packages.yml
  title: ''
  type: Packages
  url: packages/learnhouse-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/learnhouse-io/security/learnhouse-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/learnhouse-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://learnhouse.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.learnhouse.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.learnhouse.app/developers
- group: docs
  title: ''
  type: APIReference
  url: https://docs.learnhouse.app/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.learnhouse.app/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.learnhouse.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://learnhouse.io/signup
- group: start
  title: ''
  type: Login
  url: https://learnhouse.io/login
- group: company
  title: ''
  type: Blog
  url: https://www.learnhouse.app/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.learnhouse.app/releases
- group: operate
  title: ''
  type: Roadmap
  url: https://www.learnhouse.app/roadmap
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/learnhouse
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/learnhouse/learnhouse
- group: operate
  title: ''
  type: Support
  url: https://www.learnhouse.app/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.learnhouse.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.learnhouse.app/privacy
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.learnhouse.app/security
- group: operate
  title: ''
  type: Discord
  url: http://learnhouse.to/discord
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/learnhouseapp
- group: other
  title: ''
  type: X
  url: https://twitter.com/learnhouseapp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.learnhouse.app/data-deletion
- group: other
  title: ''
  type: DataResidency
  url: https://www.learnhouse.app/privacy
created: '2026-12-25'
description: 'LearnHouse (LearnHouse, Inc.) is an open-source learning platform (AGPL-3.0) for selling courses and training teams: a block editor for courses, AI tutoring and course building (Atlas AI), assignments and grading, learning paths, certificates, payments, communities and live sessions, offered as LearnHouse Cloud or self-hosted with Docker. It is API-first: a JSON REST API under /api/v1/ with a published OpenAPI document, API tokens prefixed lh_, signed webhooks, a remote MCP server for AI apps at api.learnhouse.io/mcp, a TypeScript SDK, React and Vue lesson-rendering components, and a CLI for self-hosted deployments.'
image: https://www.learnhouse.app/new/learnhouse-white.svg
json_schemas:
- name: AssignmentRead
  property_count: 31
  slug: learnhouse-io-assignment-read
- name: AssignmentUpdate
  property_count: 18
  slug: learnhouse-io-assignment-update
- name: CourseRead
  property_count: 26
  slug: learnhouse-io-course-read
- name: CreateAssignmentParams
  property_count: 12
  slug: learnhouse-io-create-assignment-params
- name: FullCourseRead
  property_count: 28
  slug: learnhouse-io-full-course-read
- name: UpdateAssignmentParams
  property_count: 12
  slug: learnhouse-io-update-assignment-params
jsonld:
- class_count: 120
  name: Learnhouse Io Context
  property_count: 274
  slug: learnhouse-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.learnhouse.io over streamable HTTP requiring OAuth; 159 tools listed.
  name: LearnHouse MCP Server
  slug: learnhouse-mcp-server
modified: '2026-12-25'
name: LearnHouse
nav: Providers
network: true
overview: 'LearnHouse publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 86 APIs, including Activities API, Activities Internal API, Activity Comments API, and 83 more. Tagged areas include Company, LMS, Education, E-Learning, and Open Source.


  The LearnHouse catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LearnHouse''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 45 more developer resources.'
plans:
- name: LearnHouse Plans Pricing
  plan_count: 6
  slug: learnhouse-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 14
  name: LearnHouse Rate Limits
  slug: learnhouse-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: LearnHouse API Rules
  rule_count: 44
  severity_counts:
    error: 27
    hint: 0
    info: 3
    warn: 14
  slug: learnhouse-io-rules
scopes:
- name: LearnHouse Scopes
  scope_count: 52
  slug: learnhouse-io-scopes
  summary_line: 52 scopes
score:
  band: exemplar
  composite: 73.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.49
      facet: regulatory
      mean: 18.4
      score: 55.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 64.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.03
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 68.3
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 69.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 85
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 55.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: LearnHouse Authentication
  slug: learnhouse-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: LearnHouse Domain Security
  slug: learnhouse-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: LearnHouse Vulnerability Disclosure
  slug: learnhouse-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: learnhouse-io-build-a-course
  slug: learnhouse-io-build-a-course
  url: https://artifacts.apis.io/learnhouse-io/skills/learnhouse-io-build-a-course.md
- name: learnhouse-io-provision-learner
  slug: learnhouse-io-provision-learner
  url: https://artifacts.apis.io/learnhouse-io/skills/learnhouse-io-provision-learner.md
- name: learnhouse-io-subscribe-webhooks
  slug: learnhouse-io-subscribe-webhooks
  url: https://artifacts.apis.io/learnhouse-io/skills/learnhouse-io-subscribe-webhooks.md
slug: learnhouse-io
tags:
- Company
- LMS
- Education
- E-Learning
- Open Source
- Courses
- MCP
- Webhook
- Headless LMS
website: https://learnhouse.io/
---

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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 334
  human_in_the_loop: 7
  name: ClusterHack Agentic Access
  operation_count: 530
  slug: clusterhack-dev-agentic-access
  summary_line: 530 operations · 334 acting · 7 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP server (Streamable HTTP, OAuth 2.1 + PKCE) documented as exposing tools for creating events, forming teams, submitting projects, scoring and publishing winners under the user's own permissi
  name: ClusterHack MCP Server
  slug: clusterhack-mcp-server
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The ai API from ClusterHack — 21 operation(s) for ai.
  name: ClusterHack AI API
  slug: clusterhack-dev-ai-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The article-languages API from ClusterHack — 2 operation(s) for article-languages.
  name: ClusterHack Article Languages API
  slug: clusterhack-dev-article-languages-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The article-titles API from ClusterHack — 2 operation(s) for article-titles.
  name: ClusterHack Article Titles API
  slug: clusterhack-dev-article-titles-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The articles API from ClusterHack — 2 operation(s) for articles.
  name: ClusterHack Articles API
  slug: clusterhack-dev-articles-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The auth API from ClusterHack — 15 operation(s) for auth.
  name: ClusterHack Auth API
  slug: clusterhack-dev-auth-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The billing API from ClusterHack — 15 operation(s) for billing.
  name: ClusterHack Billing API
  slug: clusterhack-dev-billing-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The builders API from ClusterHack — 2 operation(s) for builders.
  name: ClusterHack Builders API
  slug: clusterhack-dev-builders-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The cities API from ClusterHack — 2 operation(s) for cities.
  name: ClusterHack Cities API
  slug: clusterhack-dev-cities-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The companies API from ClusterHack — 6 operation(s) for companies.
  name: ClusterHack Companies API
  slug: clusterhack-dev-companies-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The company-about-us API from ClusterHack — 2 operation(s) for company-about-us.
  name: ClusterHack Company About Us API
  slug: clusterhack-dev-company-about-us-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The company-admins API from ClusterHack — 2 operation(s) for company-admins.
  name: ClusterHack Company Admins API
  slug: clusterhack-dev-company-admins-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The company-employees API from ClusterHack — 2 operation(s) for company-employees.
  name: ClusterHack Company Employees API
  slug: clusterhack-dev-company-employees-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The company-ex-employees API from ClusterHack — 2 operation(s) for company-ex-employees.
  name: ClusterHack Company Ex Employees API
  slug: clusterhack-dev-company-ex-employees-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The company-requests API from ClusterHack — 2 operation(s) for company-requests.
  name: ClusterHack Company Requests API
  slug: clusterhack-dev-company-requests-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The company-vacants API from ClusterHack — 2 operation(s) for company-vacants.
  name: ClusterHack Company Vacants API
  slug: clusterhack-dev-company-vacants-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The email-jobs API from ClusterHack — 2 operation(s) for email-jobs.
  name: ClusterHack Email Jobs API
  slug: clusterhack-dev-email-jobs-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The event-admin-users API from ClusterHack — 2 operation(s) for event-admin-users.
  name: ClusterHack Event Admin Users API
  slug: clusterhack-dev-event-admin-users-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The event-background-images API from ClusterHack — 2 operation(s) for event-background-images.
  name: ClusterHack Event Background Images API
  slug: clusterhack-dev-event-background-images-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The event-certificates API from ClusterHack — 2 operation(s) for event-certificates.
  name: ClusterHack Event Certificates API
  slug: clusterhack-dev-event-certificates-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The event-companies API from ClusterHack — 2 operation(s) for event-companies.
  name: ClusterHack Event Companies API
  slug: clusterhack-dev-event-companies-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The event-company-texts API from ClusterHack — 2 operation(s) for event-company-texts.
  name: ClusterHack Event Company Texts API
  slug: clusterhack-dev-event-company-texts-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The event-company-types API from ClusterHack — 2 operation(s) for event-company-types.
  name: ClusterHack Event Company Types API
  slug: clusterhack-dev-event-company-types-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The event-ethics-approvals API from ClusterHack — 2 operation(s) for event-ethics-approvals.
  name: ClusterHack Event Ethics Approvals API
  slug: clusterhack-dev-event-ethics-approvals-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The event-faq API from ClusterHack — 2 operation(s) for event-faq.
  name: ClusterHack Event Faq API
  slug: clusterhack-dev-event-faq-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The event-guide-steps API from ClusterHack — 2 operation(s) for event-guide-steps.
  name: ClusterHack Event Guide Steps API
  slug: clusterhack-dev-event-guide-steps-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The event-guides API from ClusterHack — 2 operation(s) for event-guides.
  name: ClusterHack Event Guides API
  slug: clusterhack-dev-event-guides-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The event-info-blocks API from ClusterHack — 2 operation(s) for event-info-blocks.
  name: ClusterHack Event Info Blocks API
  slug: clusterhack-dev-event-info-blocks-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The event-nominations API from ClusterHack — 2 operation(s) for event-nominations.
  name: ClusterHack Event Nominations API
  slug: clusterhack-dev-event-nominations-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  conformant_ops: 1
  description: The event-registration-forms API from ClusterHack — 2 operation(s) for event-registration-forms.
  name: ClusterHack Event Registration Forms API
  slug: clusterhack-dev-event-registration-forms-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The event-registration-responses API from ClusterHack — 2 operation(s) for event-registration-responses.
  name: ClusterHack Event Registration Responses API
  slug: clusterhack-dev-event-registration-responses-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The event-settings API from ClusterHack — 2 operation(s) for event-settings.
  name: ClusterHack Event Settings API
  slug: clusterhack-dev-event-settings-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The event-speaker-users API from ClusterHack — 2 operation(s) for event-speaker-users.
  name: ClusterHack Event Speaker Users API
  slug: clusterhack-dev-event-speaker-users-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The event-speech-queue API from ClusterHack — 2 operation(s) for event-speech-queue.
  name: ClusterHack Event Speech Queue API
  slug: clusterhack-dev-event-speech-queue-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The event-team-stages API from ClusterHack — 2 operation(s) for event-team-stages.
  name: ClusterHack Event Team Stages API
  slug: clusterhack-dev-event-team-stages-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The event-turns API from ClusterHack — 2 operation(s) for event-turns.
  name: ClusterHack Event Turns API
  slug: clusterhack-dev-event-turns-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The event-types API from ClusterHack — 2 operation(s) for event-types.
  name: ClusterHack Event Types API
  slug: clusterhack-dev-event-types-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The event-users API from ClusterHack — 2 operation(s) for event-users.
  name: ClusterHack Event Users API
  slug: clusterhack-dev-event-users-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The event-winner-nominations API from ClusterHack — 2 operation(s) for event-winner-nominations.
  name: ClusterHack Event Winner Nominations API
  slug: clusterhack-dev-event-winner-nominations-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The event-winner-without-nominations API from ClusterHack — 2 operation(s) for event-winner-without-nominations.
  name: ClusterHack Event Winner Without Nominations API
  slug: clusterhack-dev-event-winner-without-nominations-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The events API from ClusterHack — 33 operation(s) for events.
  name: ClusterHack Events API
  slug: clusterhack-dev-events-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The favorites API from ClusterHack — 2 operation(s) for favorites.
  name: ClusterHack Favorites API
  slug: clusterhack-dev-favorites-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The free-members API from ClusterHack — 2 operation(s) for free-members.
  name: ClusterHack Free Members API
  slug: clusterhack-dev-free-members-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The geo-api API from ClusterHack — 8 operation(s) for geo-api.
  name: ClusterHack Geo API
  slug: clusterhack-dev-geo-api-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The images API from ClusterHack — 1 operation(s) for images.
  name: ClusterHack Images API
  slug: clusterhack-dev-images-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The judges API from ClusterHack — 3 operation(s) for judges.
  name: ClusterHack Judges API
  slug: clusterhack-dev-judges-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The judging API from ClusterHack — 7 operation(s) for judging.
  name: ClusterHack Judging API
  slug: clusterhack-dev-judging-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The judging-criteria API from ClusterHack — 2 operation(s) for judging-criteria.
  name: ClusterHack Judging Criteria API
  slug: clusterhack-dev-judging-criteria-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The kanban API from ClusterHack — 1 operation(s) for kanban.
  name: ClusterHack Kanban API
  slug: clusterhack-dev-kanban-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The kanban-boards API from ClusterHack — 4 operation(s) for kanban-boards.
  name: ClusterHack Kanban Boards API
  slug: clusterhack-dev-kanban-boards-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The kanban-card-attachments API from ClusterHack — 2 operation(s) for kanban-card-attachments.
  name: ClusterHack Kanban Card Attachments API
  slug: clusterhack-dev-kanban-card-attachments-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The kanban-cards API from ClusterHack — 2 operation(s) for kanban-cards.
  name: ClusterHack Kanban Cards API
  slug: clusterhack-dev-kanban-cards-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The kanban-columns API from ClusterHack — 2 operation(s) for kanban-columns.
  name: ClusterHack Kanban Columns API
  slug: clusterhack-dev-kanban-columns-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The mcp API from ClusterHack — 5 operation(s) for mcp.
  name: ClusterHack MCP API
  slug: clusterhack-dev-mcp-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The notifications API from ClusterHack — 7 operation(s) for notifications.
  name: ClusterHack Notifications API
  slug: clusterhack-dev-notifications-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The print API from ClusterHack — 1 operation(s) for print.
  name: ClusterHack Print API
  slug: clusterhack-dev-print-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The profiles API from ClusterHack — 2 operation(s) for profiles.
  name: ClusterHack Profiles API
  slug: clusterhack-dev-profiles-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The scores API from ClusterHack — 2 operation(s) for scores.
  name: ClusterHack Scores API
  slug: clusterhack-dev-scores-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The showcase API from ClusterHack — 1 operation(s) for showcase.
  name: ClusterHack Showcase API
  slug: clusterhack-dev-showcase-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The site API from ClusterHack — 1 operation(s) for site.
  name: ClusterHack Site API
  slug: clusterhack-dev-site-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The submission-media API from ClusterHack — 2 operation(s) for submission-media.
  name: ClusterHack Submission Media API
  slug: clusterhack-dev-submission-media-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The submissions API from ClusterHack — 9 operation(s) for submissions.
  name: ClusterHack Submissions API
  slug: clusterhack-dev-submissions-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The tags API from ClusterHack — 2 operation(s) for tags.
  name: ClusterHack Tags API
  slug: clusterhack-dev-tags-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The team-additional-info API from ClusterHack — 2 operation(s) for team-additional-info.
  name: ClusterHack Team Additional Info API
  slug: clusterhack-dev-team-additional-info-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The team-comments API from ClusterHack — 2 operation(s) for team-comments.
  name: ClusterHack Team Comments API
  slug: clusterhack-dev-team-comments-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The team-feedbacks API from ClusterHack — 2 operation(s) for team-feedbacks.
  name: ClusterHack Team Feedbacks API
  slug: clusterhack-dev-team-feedbacks-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The team-likes API from ClusterHack — 2 operation(s) for team-likes.
  name: ClusterHack Team Likes API
  slug: clusterhack-dev-team-likes-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The team-locations API from ClusterHack — 2 operation(s) for team-locations.
  name: ClusterHack Team Locations API
  slug: clusterhack-dev-team-locations-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The team-need-roles API from ClusterHack — 2 operation(s) for team-need-roles.
  name: ClusterHack Team Need Roles API
  slug: clusterhack-dev-team-need-roles-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The team-requests API from ClusterHack — 2 operation(s) for team-requests.
  name: ClusterHack Team Requests API
  slug: clusterhack-dev-team-requests-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The team-roles API from ClusterHack — 2 operation(s) for team-roles.
  name: ClusterHack Team Roles API
  slug: clusterhack-dev-team-roles-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The team-settings API from ClusterHack — 2 operation(s) for team-settings.
  name: ClusterHack Team Settings API
  slug: clusterhack-dev-team-settings-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The team-twits API from ClusterHack — 2 operation(s) for team-twits.
  name: ClusterHack Team Twits API
  slug: clusterhack-dev-team-twits-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The team-user-roles API from ClusterHack — 2 operation(s) for team-user-roles.
  name: ClusterHack Team User Roles API
  slug: clusterhack-dev-team-user-roles-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The teams API from ClusterHack — 10 operation(s) for teams.
  name: ClusterHack Teams API
  slug: clusterhack-dev-teams-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The technologies API from ClusterHack — 2 operation(s) for technologies.
  name: ClusterHack Technologies API
  slug: clusterhack-dev-technologies-api
- baseURL: https://clusterhack.dev
  baseurl_source: declared
  description: The users API from ClusterHack — 3 operation(s) for users.
  name: ClusterHack Users API
  slug: clusterhack-dev-users-api
artifact_total: 156
common:
- group: other
  href: https://artifacts.apis.io/clusterhack-dev/capabilities/clusterhack-dev-capability-edges.yml
  title: ClusterHack Business Capability Map
  type: CapabilityMap
  url: capabilities/clusterhack-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clusterhack-dev/agentic-access/clusterhack-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clusterhack-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/clusterhack-dev/rate-limits/clusterhack-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clusterhack-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clusterhack-dev/plans/clusterhack-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clusterhack-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clusterhack-dev/rules/clusterhack-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/clusterhack-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/clusterhack-dev/json-ld/clusterhack-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clusterhack-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/clusterhack-dev/vocabulary/clusterhack-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clusterhack-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clusterhack-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clusterhack-dev/data-model/clusterhack-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clusterhack-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/clusterhack-dev/conventions/clusterhack-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clusterhack-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clusterhack-dev/scopes/clusterhack-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clusterhack-dev-scopes.yml
- group: operate
  href: https://artifacts.apis.io/clusterhack-dev/lifecycle/clusterhack-dev-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/clusterhack-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clusterhack-dev/lifecycle/clusterhack-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clusterhack-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clusterhack-dev/errors/clusterhack-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clusterhack-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clusterhack-dev/conformance/clusterhack-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clusterhack-dev-conformance.yml
- group: other
  href: https://artifacts.apis.io/clusterhack-dev/overlays/clusterhack-dev-mcp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clusterhack-dev-mcp-overlay.yaml
- group: build
  href: https://artifacts.apis.io/clusterhack-dev/mcp/clusterhack-dev-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clusterhack-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clusterhack-dev/mcp/clusterhack-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clusterhack-dev-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clusterhack-dev/well-known/clusterhack-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clusterhack-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/clusterhack-dev/hosts/clusterhack-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clusterhack-dev-hosts.yml
- group: auth
  href: https://artifacts.apis.io/clusterhack-dev/authentication/clusterhack-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clusterhack-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clusterhack-dev/security/clusterhack-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clusterhack-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clusterhack.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://clusterhack.dev/mcp/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://clusterhack.dev/how_organize
- group: company
  title: ''
  type: About
  url: https://clusterhack.dev/about
- group: commercial
  title: ''
  type: Pricing
  url: https://clusterhack.dev/pricing/
- group: operate
  title: ''
  type: Support
  url: https://clusterhack.dev/support
- group: start
  title: ''
  type: SignUp
  url: https://clusterhack.dev/register/
- group: start
  title: ''
  type: Login
  url: https://clusterhack.dev/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clusterhack.dev/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clusterhack.dev/privacy
- group: other
  href: https://artifacts.apis.io/clusterhack-dev/privacy/clusterhack-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clusterhack-dev-privacy-policy.yml
created: '2026-11-04'
description: ClusterHack (clusterhack.dev) is a hackathon hosting platform built and run by founder-developer Talgat Vakhitov since 2019. Hosts set a date, a place and a deadline, publish an event poster, gather teams, judge against a rubric set in advance, and every submitted project keeps a permanent page; hosting, building, judging and keeping a page are free. ClusterHack also publishes a remote MCP server (https://clusterhack.dev/mcp/, Streamable HTTP, OAuth 2.1 + PKCE) documented as exposing 288 tools for creating events, forming teams, submitting projects, scoring and publishing winners under the user's own permissions.
image: https://clusterhack.dev/static/image/og/site.png
json_schemas:
- name: AIEventDraftResponse
  property_count: 13
  slug: clusterhack-dev-aievent-draft-response
- name: AIJudgeAssistResponse
  property_count: 9
  slug: clusterhack-dev-aijudge-assist-response
- name: AIOrganizerPlanRequestRequest
  property_count: 12
  slug: clusterhack-dev-aiorganizer-plan-request-request
- name: AIOrganizerPlanResponse
  property_count: 7
  slug: clusterhack-dev-aiorganizer-plan-response
- name: AIPreScreenLog
  property_count: 9
  slug: clusterhack-dev-aipre-screen-log
- name: ArticleRequest
  property_count: 4
  slug: clusterhack-dev-article-request
- name: Article
  property_count: 6
  slug: clusterhack-dev-article
- name: AuthAccount
  property_count: 3
  slug: clusterhack-dev-auth-account
- name: AuthJWTObtain
  property_count: 3
  slug: clusterhack-dev-auth-jwtobtain
- name: AuthJWTPair
  property_count: 6
  slug: clusterhack-dev-auth-jwtpair
- name: AuthMe
  property_count: 2
  slug: clusterhack-dev-auth-me
- name: AuthRegisterRequest
  property_count: 15
  slug: clusterhack-dev-auth-register-request
- name: CitysRequest
  property_count: 2
  slug: clusterhack-dev-citys-request
- name: Citys
  property_count: 3
  slug: clusterhack-dev-citys
- name: CompanyAboutUsRequest
  property_count: 2
  slug: clusterhack-dev-company-about-us-request
- name: CompanyAboutUs
  property_count: 3
  slug: clusterhack-dev-company-about-us
- name: CompanyAdminRequest
  property_count: 2
  slug: clusterhack-dev-company-admin-request
- name: CompanyAdmin
  property_count: 3
  slug: clusterhack-dev-company-admin
- name: CompanyEmployeeRequest
  property_count: 4
  slug: clusterhack-dev-company-employee-request
- name: CompanyEmployee
  property_count: 5
  slug: clusterhack-dev-company-employee
- name: CompanyExEmployeeRequest
  property_count: 5
  slug: clusterhack-dev-company-ex-employee-request
- name: CompanyExEmployee
  property_count: 6
  slug: clusterhack-dev-company-ex-employee
- name: CompanyModelRequest
  property_count: 5
  slug: clusterhack-dev-company-model-request
- name: CompanyModel
  property_count: 8
  slug: clusterhack-dev-company-model
- name: CompanyRequestPayloadRequest
  property_count: 2
  slug: clusterhack-dev-company-request-payload-request
- name: CompanyRequestUserRequest
  property_count: 4
  slug: clusterhack-dev-company-request-user-request
- name: CompanyRequestUser
  property_count: 5
  slug: clusterhack-dev-company-request-user
- name: CompanyRoster
  property_count: 3
  slug: clusterhack-dev-company-roster
- name: CostumeCheckoutRequestRequest
  property_count: 3
  slug: clusterhack-dev-costume-checkout-request-request
- name: CostumePackRequestRequest
  property_count: 4
  slug: clusterhack-dev-costume-pack-request-request
- name: EventCompleted
  property_count: 15
  slug: clusterhack-dev-event-completed
- name: EventModel
  property_count: 27
  slug: clusterhack-dev-event-model
- name: EventModelSetingsRequest
  property_count: 40
  slug: clusterhack-dev-event-model-setings-request
- name: EventModelSetings
  property_count: 41
  slug: clusterhack-dev-event-model-setings
- name: Judge
  property_count: 14
  slug: clusterhack-dev-judge
- name: LanguagesRequest
  property_count: 2
  slug: clusterhack-dev-languages-request
- name: Languages
  property_count: 3
  slug: clusterhack-dev-languages
- name: LicenceCheckoutRequestRequest
  property_count: 4
  slug: clusterhack-dev-licence-checkout-request-request
- name: PaginatedArticleList
  property_count: 4
  slug: clusterhack-dev-paginated-article-list
- name: PaginatedAuthUserDirectory
  property_count: 4
  slug: clusterhack-dev-paginated-auth-user-directory
- name: PaginatedBuilderShelf
  property_count: 4
  slug: clusterhack-dev-paginated-builder-shelf
- name: PaginatedCitysList
  property_count: 4
  slug: clusterhack-dev-paginated-citys-list
- name: PaginatedCompanyAboutUsList
  property_count: 4
  slug: clusterhack-dev-paginated-company-about-us-list
- name: PaginatedCompanyAdminList
  property_count: 4
  slug: clusterhack-dev-paginated-company-admin-list
- name: PaginatedCompanyEmployeeList
  property_count: 4
  slug: clusterhack-dev-paginated-company-employee-list
- name: PaginatedCompanyExEmployeeList
  property_count: 4
  slug: clusterhack-dev-paginated-company-ex-employee-list
- name: PaginatedCompanyModelList
  property_count: 4
  slug: clusterhack-dev-paginated-company-model-list
- name: PaginatedCompanyRequestUserList
  property_count: 4
  slug: clusterhack-dev-paginated-company-request-user-list
- name: PaginatedLanguagesList
  property_count: 4
  slug: clusterhack-dev-paginated-languages-list
- name: PaginatedPlanList
  property_count: 4
  slug: clusterhack-dev-paginated-plan-list
- name: PaginatedTitlesList
  property_count: 4
  slug: clusterhack-dev-paginated-titles-list
- name: PatchedArticleRequest
  property_count: 4
  slug: clusterhack-dev-patched-article-request
- name: PatchedCitysRequest
  property_count: 2
  slug: clusterhack-dev-patched-citys-request
- name: PatchedCompanyAboutUsRequest
  property_count: 2
  slug: clusterhack-dev-patched-company-about-us-request
- name: PatchedCompanyAdminRequest
  property_count: 2
  slug: clusterhack-dev-patched-company-admin-request
- name: PatchedCompanyEmployeeRequest
  property_count: 4
  slug: clusterhack-dev-patched-company-employee-request
- name: PatchedCompanyExEmployeeRequest
  property_count: 5
  slug: clusterhack-dev-patched-company-ex-employee-request
- name: PatchedCompanyModelRequest
  property_count: 5
  slug: clusterhack-dev-patched-company-model-request
- name: PatchedEventModelSetingsRequest
  property_count: 40
  slug: clusterhack-dev-patched-event-model-setings-request
- name: PatchedLanguagesRequest
  property_count: 2
  slug: clusterhack-dev-patched-languages-request
- name: PatchedTitlesRequest
  property_count: 2
  slug: clusterhack-dev-patched-titles-request
- name: Plan
  property_count: 12
  slug: clusterhack-dev-plan
- name: Subscription
  property_count: 7
  slug: clusterhack-dev-subscription
- name: TeamModel
  property_count: 24
  slug: clusterhack-dev-team-model
- name: TitlesRequest
  property_count: 2
  slug: clusterhack-dev-titles-request
- name: Titles
  property_count: 3
  slug: clusterhack-dev-titles
jsonld:
- class_count: 120
  name: Clusterhack Dev Context
  property_count: 238
  slug: clusterhack-dev-context
layout: provider
mcp_servers:
- description: 'Run hackathons end to end: events, teams, submissions, judging and winners.'
  name: ClusterHack MCP Server
  slug: dev-clusterhack-clusterhack
modified: '2026-11-04'
name: ClusterHack
nav: Providers
network: true
overview: 'ClusterHack publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 77 APIs, including AI API, Article Languages API, Article Titles API, and 74 more. Tagged areas include Company, Hackathons, Event, Developer Community, and Judging.


  The ClusterHack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ClusterHack''s developer surface includes authentication, documentation, getting-started guide, pricing, support, signup flow, and 27 more developer resources.'
plans:
- name: ClusterHack Plans Pricing
  plan_count: 9
  slug: clusterhack-dev-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: ClusterHack Rate Limits
  slug: clusterhack-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: ClusterHack API Rules
  rule_count: 51
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 15
  slug: clusterhack-dev-rules
scopes:
- name: ClusterHack Scopes
  scope_count: 25
  slug: clusterhack-dev-scopes
  summary_line: 25 scopes
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 51.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.98
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 39.0
    discoverability: 68.3
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 76
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
security:
- kind: authentication
  name: ClusterHack Authentication
  slug: clusterhack-dev-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: ClusterHack Domain Security
  slug: clusterhack-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 4
skills:
- name: form-a-team
  slug: clusterhack-dev-form-a-team
  url: https://artifacts.apis.io/clusterhack-dev/skills/clusterhack-dev-form-a-team.md
- name: judge-submissions
  slug: clusterhack-dev-judge-submissions
  url: https://artifacts.apis.io/clusterhack-dev/skills/clusterhack-dev-judge-submissions.md
- name: run-a-hackathon
  slug: clusterhack-dev-run-a-hackathon
  url: https://artifacts.apis.io/clusterhack-dev/skills/clusterhack-dev-run-a-hackathon.md
- name: submit-a-project
  slug: clusterhack-dev-submit-a-project
  url: https://artifacts.apis.io/clusterhack-dev/skills/clusterhack-dev-submit-a-project.md
slug: clusterhack-dev
tags:
- Company
- Hackathons
- Event
- Developer Community
- Judging
- Project Showcase
- MCP
website: https://clusterhack.dev/
---

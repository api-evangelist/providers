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
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 58.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 215
  human_in_the_loop: 5
  name: GitBook Agentic Access
  operation_count: 448
  slug: gitbook-io-agentic-access
  summary_line: 448 operations · 215 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: The agents API from GitBook, for agents.
  name: GitBook Agents API
  slug: gitbook-io-agents-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Centralize billing activities here, including updating payment methods, adjusting subscriptions, or reviewing invoices. Simplify how you track and control costs.
  name: GitBook Billing API
  slug: gitbook-io-billing-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: This API powers the inline discussion around any new or updated documentation. Participate in comment threads and resolve them after reaching consensus. {% openapi-schemas spec="gitbook" schemas="Comm
  name: GitBook Change Request Comments API
  slug: gitbook-io-change-request-comments-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Retrieve or update the pages and files tied to an open change request. This lets you preview alterations and merge them when ready.
  name: GitBook Change Request Content API
  slug: gitbook-io-change-request-content-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Quickly access the full list of collaborators and their contributions within a change request for better traceability and communication. {% openapi-schemas spec="gitbook" schemas="UserContributor" gro
  name: GitBook Change Request Contributors API
  slug: gitbook-io-change-request-contributors-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: The change-request-conversations API from GitBook, for change-request-conversations.
  name: GitBook Change Request Conversations API
  slug: gitbook-io-change-request-conversations-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Ensure quality by requesting and tracking reviewer feedback in your GitBook flow. This endpoint helps orchestrate the entire review cycle. {% openapi-schemas spec="gitbook" schemas="ChangeRequestReque
  name: GitBook Change Request Reviewers API
  slug: gitbook-io-change-request-reviewers-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: This API helps you keep your space clean by letting contributors propose changes, review them, and then merge or discard as needed. {% openapi-schemas spec="gitbook" schemas="ChangeRequest" grouped="f
  name: GitBook Change Requests API
  slug: gitbook-io-change-requests-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: The change-requests-reviews API from GitBook, for change-requests-reviews.
  name: GitBook Change Requests Reviews API
  slug: gitbook-io-change-requests-reviews-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Control which users and teams have access to a collection's spaces. This ensures only the right individuals can view or modify sensitive content.
  name: GitBook Collection Permissions API
  slug: gitbook-io-collection-permissions-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Collections let you bundle multiple spaces under a unified entity, making large-scale content easier to handle. You can sort content by subject, department, or any grouping logic. {% openapi-schemas s
  name: GitBook Collections API
  slug: gitbook-io-collections-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: The critical API from GitBook, for critical.
  name: GitBook Critical API
  slug: gitbook-io-critical-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Upload and manage custom fonts for branding or aesthetic purposes. Once added, fonts can be applied to your spaces or sites to achieve a unique look. {% openapi-schemas spec="gitbook" schemas="Customi
  name: GitBook Custom Fonts API
  slug: gitbook-io-custom-fonts-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Extend your brand identity by mapping personalized domain names to your docs. This can help unify your documentation site with your existing company properties. {% openapi-schemas spec="gitbook" schem
  name: GitBook Custom Hostnames API
  slug: gitbook-io-custom-hostnames-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: The git API from GitBook, for git.
  name: GitBook Git API
  slug: gitbook-io-git-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: 'Define terms and specify their translations for different languages to ensure consistent wording. {% openapi-schemas spec="gitbook" schemas="GlossaryEntry" grouped="false" %} The GlossaryEntry object '
  name: GitBook Glossary API
  slug: gitbook-io-glossary-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: The Imports API provides allows you to import content into GitBook.
  name: GitBook Imports API
  slug: gitbook-io-imports-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: The Integrations API from GitBook, for integrations.
  name: GitBook Integrations API
  slug: gitbook-io-integrations-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Keep a history of your OpenAPI specs, enabling you to compare different versions, revert, or maintain multiple concurrent versions for testing or documentation. {% openapi-schemas spec="gitbook" schem
  name: GitBook Openapi Versions API
  slug: gitbook-io-openapi-versions-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Enhance your team's knowledge base with the Organization AI ask endpoint, which allows you to query AI models trained on your organization's GitBook content for quick, intelligent responses.
  name: GitBook Organization Ask API
  slug: gitbook-io-organization-ask-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Use this API to create and revoke invitations for new members. By automating invite flows, you can maintain a cohesive onboarding experience for collaborators and speed up team expansion.
  name: GitBook Organization Invites API
  slug: gitbook-io-organization-invites-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Organization members can be managed through this API, which lets you invite and manage users under a particular organization. You can define roles and permissions to ensure your team has the right lev
  name: GitBook Organization Members API
  slug: gitbook-io-organization-members-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: The Organizations API provides a robust way to handle the administrative structure of your GitBook workspace. By creating and configuring organizations, you can group multiple users, spaces, and colle
  name: GitBook Organizations API
  slug: gitbook-io-organizations-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Manage the advertisement strategy within your docs. You can specify ad placements, track usage, and adjust settings to best fit your organization's needs.
  name: GitBook Site Ads API
  slug: gitbook-io-site-ads-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Collect structured feedback from AI agents about the tools, operations, commands and content they worked with, so you can see where agents struggle instead of only how often they call you. Feedback is
  name: GitBook Site Agent Feedback API
  slug: gitbook-io-site-agent-feedback-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Configure how site issue remediation should behave and provide site-specific instructions for the editing and topic analyst agents. {% openapi-schemas spec="gitbook" schemas="SiteAgentSettings" groupe
  name: GitBook Site Agent Settings API
  slug: gitbook-io-site-agent-settings-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Build advanced conversational AI experiences within your docs site that go beyond basic Q&A.
  name: GitBook Site AI API
  slug: gitbook-io-site-ai-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Give your users a way to ask content-aware AI queries that are scoped entirely to the site's published documents.
  name: GitBook Site Ask API
  slug: gitbook-io-site-ask-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: A site change request groups changes to a site's structure and to the content of any number of its spaces into one review, with a single lifecycle and a single merge decision. {% openapi-schemas spec=
  name: GitBook Site Change Requests API
  slug: gitbook-io-site-change-requests-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Manage the channels used as origins for questions and answers in your site ask data. {% openapi-schemas spec="gitbook" schemas="SiteChannel" grouped="false" %} The SiteChannel object {% endopenapi-sch
  name: GitBook Site Channels API
  slug: gitbook-io-site-channels-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Manage the contextual records and topics used by your site to power AI experiences and insights. {% openapi-schemas spec="gitbook" schemas="ContextRecord,ContextConnection,SiteTopic,SiteFinding,SiteFi
  name: GitBook Site Context API
  slug: gitbook-io-site-context-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Update your site's branding, styling, and layout to match your organization's identity. This includes theming elements like color palette, logos, and more. {% openapi-schemas spec="gitbook" schemas="S
  name: GitBook Site Customization API
  slug: gitbook-io-site-customization-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: External links add absolute HTTP or HTTPS destinations alongside sections and groups in a site's navigation. {% openapi-schemas spec="gitbook" schemas="SiteExternalLink" grouped="false" %} The SiteExt
  name: GitBook Site External Links API
  slug: gitbook-io-site-external-links-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: This API delivers insights about how visitors interact with your site, including page views and user engagement, helping you measure and optimize your content strategy.
  name: GitBook Site Insights API
  slug: gitbook-io-site-insights-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Manage Model Context Protocol (Mcp) servers used by your site. {% openapi-schemas spec="gitbook" schemas="SiteMcpServer" grouped="false" %} The SiteMcpServer object {% endopenapi-schemas %}
  name: GitBook Site MCP Servers API
  slug: gitbook-io-site-mcp-servers-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Invite, remove, or update users and teams permissions for a site. This provides a way to tightly control collaboration and visibility among your teammates.
  name: GitBook Site Permissions API
  slug: gitbook-io-site-permissions-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Quickly generate a preview of how your site's content and layout will appear once published, allowing for final checks and refinement prior to going live.
  name: GitBook Site Preview API
  slug: gitbook-io-site-preview-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Configure the credentials or tokens required to publish documentation externally. This helps ensure your site is consistently kept up to date. {% openapi-schemas spec="gitbook" schemas="SitePublishing
  name: GitBook Site Publishing Auth API
  slug: gitbook-io-site-publishing-auth-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Inspect the canonical questions asked on your site, the generated answers linked to each question, and the sources used for each answer. {% openapi-schemas spec="gitbook" schemas="SiteQuestion,SiteQue
  name: GitBook Site Questions API
  slug: gitbook-io-site-questions-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Keep your site's content fresh without breaking old links. This API allows you to create and manage redirection rules. {% openapi-schemas spec="gitbook" schemas="SiteRedirect" grouped="false" %} The S
  name: GitBook Site Redirects API
  slug: gitbook-io-site-redirects-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Section groups let you bundle multiple top-level sections together, offering additional structuring capabilities and simplifying navigation for your readers. {% openapi-schemas spec="gitbook" schemas=
  name: GitBook Site Section Groups API
  slug: gitbook-io-site-section-groups-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Sections help partition your site's content at the top level. They can be modified, deleted, or reorganized to reflect your site's changing structure. {% openapi-schemas spec="gitbook" schemas="SiteSe
  name: GitBook Site Sections API
  slug: gitbook-io-site-sections-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Manage the lifecycle of share links for your published sites. This includes generating new links for external sharing and revoking or updating existing ones. {% openapi-schemas spec="gitbook" schemas=
  name: GitBook Site Share Links API
  slug: gitbook-io-site-share-links-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Associate or dissociate your organization's spaces to keep your content organized. This is particularly useful for larger organizations with numerous spaces. {% openapi-schemas spec="gitbook" schemas=
  name: GitBook Site Spaces API
  slug: gitbook-io-site-spaces-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Provides a complete overview of how content is organized on a site. With this API, you can discover page nesting, identify sections, and reorder site elements as needed. {% openapi-schemas spec="gitbo
  name: GitBook Site Structure API
  slug: gitbook-io-site-structure-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: The site-users API from GitBook, for site-users.
  name: GitBook Site Users API
  slug: gitbook-io-site-users-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: The Docs Sites API lets you programmatically manage published documentation sites within your organization. You can list and update all sites created under a specific organization, making it easy to a
  name: GitBook Sites API
  slug: gitbook-io-sites-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: The space-comment API from GitBook, for space-comment.
  name: GitBook Space Comment API
  slug: gitbook-io-space-comment-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Comments are a powerful way to gather feedback on your documentation. Use this API to post, list, update, or delete comments and keep conversations organized. {% openapi-schemas spec="gitbook" schemas
  name: GitBook Space Comments API
  slug: gitbook-io-space-comments-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Handle your space content programmatically by creating, updating, or listing pages and files. Ideal for bulk operations or synchronizing with external systems.
  name: GitBook Space Content API
  slug: gitbook-io-space-content-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Automatically fetch metadata or previews for embedded resources such as videos, images, or external docs, enabling richer content experiences in your space.
  name: GitBook Space Embeds API
  slug: gitbook-io-space-embeds-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Manage the linkage between your GitBook space and external Git repositories, enabling commits, merges, and pull requests directly tied to your documentation.
  name: GitBook Space Git API
  slug: gitbook-io-space-git-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: This API handles the registration and removal of integrations, automating how data flows between GitBook and your chosen external services.
  name: GitBook Space Integrations API
  slug: gitbook-io-space-integrations-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Give your collaborators the right level of access for specific spaces, or assign entire teams to your spaces and streamline the process of granting or revoking access at scale, without dealing with in
  name: GitBook Space Permissions API
  slug: gitbook-io-space-permissions-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Spaces are containers for your documentation or knowledge base content. Use this API to create new spaces, manage existing ones, and delete or archive spaces you no longer need. {% openapi-schemas spe
  name: GitBook Spaces API
  slug: gitbook-io-spaces-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Tie GitBook into your corporate identity management and authentication providers (like SAML or OAuth). This centralizes user authentication and improves security. {% openapi-schemas spec="gitbook" sch
  name: GitBook SSO API
  slug: gitbook-io-sso-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Whether you're hosting images, documents, or other assets, Storage endpoints allow you to integrate those files into your documentation and spaces seamlessly.
  name: GitBook Storage API
  slug: gitbook-io-storage-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Provide a branded subdomain for each organization to create a consistent user experience. This API supports subdomain creation, DNS checks, and more. {% openapi-schemas spec="gitbook" schemas="Subdoma
  name: GitBook Subdomains API
  slug: gitbook-io-subdomains-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Use these endpoints to monitor the overall health of GitBook's infrastructure or to retrieve version information for debugging and compliance purposes.
  name: GitBook System API
  slug: gitbook-io-system-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Easily add or remove users from teams, as well as fine-tune their specific roles within a team to ensure secure, well-organized collaboration. {% openapi-schemas spec="gitbook" schemas="TeamMember" gr
  name: GitBook Team Members API
  slug: gitbook-io-team-members-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Teams offer a convenient way to assign roles and access to multiple users at once. This helps maintain large-scale projects more efficiently by reducing overhead in user-by-user management. {% openapi
  name: GitBook Teams API
  slug: gitbook-io-teams-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: The Translations API provides ways to localize your content into various languages. It supports custom strings, default language settings, and more.
  name: GitBook Translations API
  slug: gitbook-io-translations-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: Manage official endpoints, direct deep links, or short links for your content. This allows you to keep track of multiple custom URLs or vanity links under one system.
  name: GitBook URLs API
  slug: gitbook-io-urls-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: The Users API allows you to fetch data about GitBook users, including the authenticated account or other team members by ID. This is crucial for customizing permissions, personalizing content, or esta
  name: GitBook Users API
  slug: gitbook-io-users-api
- baseURL: https://api.gitbook.com/v1
  baseurl_source: declared
  description: The OpenAPI endpoints let you integrate your existing or newly generated OpenAPI definitions into GitBook. This includes uploading, updating, and retrieving specs. {% openapi-schemas spec="gitbook" sc
  name: GitBook Open API
  slug: gitbook-io-open-api-api
artifact_total: 86
common:
- group: agent
  href: https://artifacts.apis.io/gitbook-io/agentic-access/gitbook-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gitbook-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gitbook-io/rate-limits/gitbook-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gitbook-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gitbook-io/plans/gitbook-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gitbook-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gitbook-io/rules/gitbook-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gitbook-io-rules.yml
- group: design
  href: https://artifacts.apis.io/gitbook-io/json-ld/gitbook-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gitbook-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/gitbook-io/vocabulary/gitbook-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gitbook-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/gitbook-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gitbook-io/data-model/gitbook-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gitbook-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/gitbook-io/cli/gitbook-io-cli.yml
  title: ''
  type: CLI
  url: cli/gitbook-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/gitbook-io/changelog/gitbook-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gitbook-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/gitbook-io/conventions/gitbook-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gitbook-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/gitbook-io/lifecycle/gitbook-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gitbook-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gitbook-io/lifecycle/gitbook-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gitbook-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gitbook-io/errors/gitbook-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gitbook-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gitbook-io/conformance/gitbook-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gitbook-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gitbook-io/llms/gitbook-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gitbook-io-llms.txt
- group: build
  href: https://artifacts.apis.io/gitbook-io/mcp/gitbook-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/gitbook-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gitbook-io/mcp/gitbook-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gitbook-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/gitbook-io/well-known/gitbook-io-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gitbook-io-www-security.txt
- group: auth
  href: https://artifacts.apis.io/gitbook-io/well-known/gitbook-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gitbook-io-security.txt
- group: agent
  href: https://artifacts.apis.io/gitbook-io/well-known/gitbook-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gitbook-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gitbook-io/hosts/gitbook-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gitbook-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gitbook-io/integrations/gitbook-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gitbook-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gitbook-io/vendors/gitbook-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gitbook-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/gitbook-io/packages/gitbook-io-packages.yml
  title: ''
  type: SDKs
  url: packages/gitbook-io-packages.yml
- group: build
  href: https://artifacts.apis.io/gitbook-io/packages/gitbook-io-packages.yml
  title: ''
  type: Packages
  url: packages/gitbook-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.gitbook.com/industries/security
- group: auth
  href: https://artifacts.apis.io/gitbook-io/authentication/gitbook-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gitbook-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gitbook-io/scopes/gitbook-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gitbook-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/gitbook-io/security/gitbook-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gitbook-io-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Website
  url: https://www.gitbook.com/almost-right
- group: docs
  title: ''
  type: Documentation
  url: https://gitbook.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://gitbook.com/docs/developers/gitbook-api/api-reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://gitbook.com/docs/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://gitbook.com/docs/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gitbook.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.gitbook.com/join
- group: start
  title: ''
  type: Login
  url: https://app.gitbook.com/
- group: company
  title: ''
  type: Blog
  url: https://www.gitbook.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GitbookIO
- group: operate
  title: ''
  type: Support
  url: https://www.gitbook.com/solutions/help-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gitbook.com/docs/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gitbook.com/docs/policies/privacy-and-security/statement
- group: operate
  title: ''
  type: ChangeLog
  url: https://gitbook.com/docs/changelog
- group: design
  title: ''
  type: Webhooks
  url: https://www.gitbook.com/integrations/webhook
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gitbook.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://security.gitbook.com/
- group: auth
  href: https://artifacts.apis.io/gitbook-io/security/gitbook-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitbook-io-domain-security.yml
created: '2026-12-24'
description: GitBook is a documentation platform aimed at both human readers and AI agents, letting technical teams publish, version and collaborate on product documentation, API references and knowledge bases. It syncs content with Git repositories, offers an AI assistant and agent that surface answers and flag outdated content, and ships integrations, webhooks and a public REST API so teams can automate content workflows alongside the rest of their stack.
image: https://framerusercontent.com/assets/1IBeoRkP2RzVeGtGFLDk6w0lmEQ.png
json_schemas:
- name: ChangeRequest
  property_count: 28
  slug: gitbook-io-change-request
- name: Comment
  property_count: 12
  slug: gitbook-io-comment
- name: ContextConnectorSetup
  property_count: 0
  slug: gitbook-io-context-connector-setup
- name: Organization
  property_count: 33
  slug: gitbook-io-organization
- name: Site
  property_count: 24
  slug: gitbook-io-site
- name: Space
  property_count: 28
  slug: gitbook-io-space
jsonld:
- class_count: 120
  name: Gitbook Io Context
  property_count: 165
  slug: gitbook-io-context
layout: provider
mcp_servers:
- description: GitBook ships an official remote Model Context Protocol (MCP) server at https://mcp.gitbook.com/mcp that lets AI coding assistants act on an organization's GitBook content and workflows through the Gi
  name: GitBook MCP
  slug: gitbook-mcp
modified: '2026-12-24'
name: GitBook
nav: Providers
network: true
overview: 'GitBook publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Agents API, Billing API, Change Request Comments API, and 62 more. Tagged areas include Documentation, Developer Tools, Knowledge Base, Collaboration, and Content Management.


  The GitBook catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GitBook''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 41 more developer resources.'
plans:
- name: GitBook Plans Pricing
  plan_count: 6
  slug: gitbook-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: GitBook Rate Limits
  slug: gitbook-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: GitBook API Rules
  rule_count: 68
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 19
  slug: gitbook-io-rules
scopes:
- name: GitBook Scopes
  scope_count: 29
  slug: gitbook-io-scopes
  summary_line: 29 scopes · authorizationCode
score:
  band: exemplar
  composite: 76.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 69.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.46
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 73.3
    developer_ergonomics: 73.8
    discoverability: 85.0
    operational_transparency: 76.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 65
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
    score: 33.3
security:
- kind: authentication
  name: GitBook Authentication
  slug: gitbook-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: GitBook Domain Security
  slug: gitbook-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: GitBook Vulnerability Disclosure
  slug: gitbook-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: gitbook-io-fix-documentation-finding
  slug: gitbook-io-fix-documentation-finding
  url: https://artifacts.apis.io/gitbook-io/skills/gitbook-io-fix-documentation-finding.md
- name: gitbook-io-manage-change-request
  slug: gitbook-io-manage-change-request
  url: https://artifacts.apis.io/gitbook-io/skills/gitbook-io-manage-change-request.md
- name: gitbook-io-publish-docs-site
  slug: gitbook-io-publish-docs-site
  url: https://artifacts.apis.io/gitbook-io/skills/gitbook-io-publish-docs-site.md
- name: gitbook-io-search-content
  slug: gitbook-io-search-content
  url: https://artifacts.apis.io/gitbook-io/skills/gitbook-io-search-content.md
- name: gitbook-io-sync-with-git
  slug: gitbook-io-sync-with-git
  url: https://artifacts.apis.io/gitbook-io/skills/gitbook-io-sync-with-git.md
slug: gitbook-io
tags:
- Documentation
- Developer Tools
- Knowledge Base
- Collaboration
- Content Management
- Technical Writing
- Artificial Intelligence
- Webhook
website: https://www.gitbook.com/almost-right
---

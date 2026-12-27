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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 291
  human_in_the_loop: 10
  name: Sonatype Nexus Repository Agentic Access
  operation_count: 475
  slug: nexus-agentic-access
  summary_line: 475 operations · 291 acting · 10 human-in-the-loop
api_count: 2
apis:
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Assets API from Sonatype Nexus Repository — 2 operation(s) for assets.
  name: Sonatype Nexus Repository Assets API
  slug: nexus-assets-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Components API from Sonatype Nexus Repository — 2 operation(s) for components.
  name: Sonatype Nexus Repository Components API
  slug: nexus-components-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Search API from Sonatype Nexus Repository — 2 operation(s) for search.
  name: Sonatype Nexus Repository Search API
  slug: nexus-search-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Status API from Sonatype Nexus Repository — 1 operation(s) for status.
  name: Sonatype Nexus Repository Status API
  slug: nexus-status-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Tasks API from Sonatype Nexus Repository — 1 operation(s) for tasks.
  name: Sonatype Nexus Repository Tasks API
  slug: nexus-tasks-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Azure blob store API from Sonatype Nexus Repository — 1 operation(s) for azure blob store.
  name: Sonatype Nexus Repository Azure blob store API
  slug: nexus-azure-blob-store-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Blob store API from Sonatype Nexus Repository — 15 operation(s) for blob store.
  name: Sonatype Nexus Repository Blob store API
  slug: nexus-blob-store-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Capabilities API from Sonatype Nexus Repository — 3 operation(s) for capabilities.
  name: Sonatype Nexus Repository Capabilities API
  slug: nexus-capabilities-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Cleanup policies API from Sonatype Nexus Repository — 3 operation(s) for cleanup policies.
  name: Sonatype Nexus Repository Cleanup policies API
  slug: nexus-cleanup-policies-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Community Edition Eula API from Sonatype Nexus Repository — 1 operation(s) for community edition eula.
  name: Sonatype Nexus Repository Community Edition Eula API
  slug: nexus-community-edition-eula-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Content selectors API from Sonatype Nexus Repository — 2 operation(s) for content selectors.
  name: Sonatype Nexus Repository Content selectors API
  slug: nexus-content-selectors-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Email API from Sonatype Nexus Repository — 2 operation(s) for email.
  name: Sonatype Nexus Repository Email API
  slug: nexus-email-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Formats API from Sonatype Nexus Repository — 2 operation(s) for formats.
  name: Sonatype Nexus Repository Formats API
  slug: nexus-formats-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Hosted Repository Evaluation API from Sonatype Nexus Repository — 4 operation(s) for hosted repository evaluation.
  name: Sonatype Nexus Repository Hosted Repository Evaluation API
  slug: nexus-hosted-repository-evaluation-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Hosted Repository Evaluation Jobs API from Sonatype Nexus Repository — 6 operation(s) for hosted repository evaluation jobs.
  name: Sonatype Nexus Repository Hosted Repository Evaluation Jobs API
  slug: nexus-hosted-repository-evaluation-jobs-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Instance configuration API from Sonatype Nexus Repository — 5 operation(s) for instance configuration.
  name: Sonatype Nexus Repository Instance configuration API
  slug: nexus-instance-configuration-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Internal UI: API permissions API from Sonatype Nexus Repository — 1 operation(s) for internal ui: api permissions.'
  name: 'Sonatype Nexus Repository Internal UI: API permissions API'
  slug: nexus-internal-ui-api-permissions-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Lifecycle API from Sonatype Nexus Repository — 2 operation(s) for lifecycle.
  name: Sonatype Nexus Repository Lifecycle API
  slug: nexus-lifecycle-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Malicious Risk On Disk API from Sonatype Nexus Repository — 2 operation(s) for malicious risk on disk.
  name: Sonatype Nexus Repository Malicious Risk On Disk API
  slug: nexus-malicious-risk-on-disk-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Manage Sonatype HTTP System Settings API from Sonatype Nexus Repository — 1 operation(s) for manage sonatype http system settings.
  name: Sonatype Nexus Repository Manage Sonatype HTTP System Settings API
  slug: nexus-manage-sonatype-http-system-settings-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Manage Sonatype Repository Firewall configuration API from Sonatype Nexus Repository — 9 operation(s) for manage sonatype repository firewall configuration.
  name: Sonatype Nexus Repository Manage Sonatype Repository Firewall configuration API
  slug: nexus-manage-sonatype-repository-firewall-configuration-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Mandatory Telemetry Acknowledgement API from Sonatype Nexus Repository — 1 operation(s) for mandatory telemetry acknowledgement.
  name: Sonatype Nexus Repository Mandatory Telemetry Acknowledgement API
  slug: nexus-mandatory-telemetry-acknowledgement-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Monthly Metrics API from Sonatype Nexus Repository — 1 operation(s) for monthly metrics.
  name: Sonatype Nexus Repository Monthly Metrics API
  slug: nexus-monthly-metrics-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Product licensing API from Sonatype Nexus Repository — 1 operation(s) for product licensing.
  name: Sonatype Nexus Repository Product licensing API
  slug: nexus-product-licensing-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Reconcile Plan API from Sonatype Nexus Repository — 4 operation(s) for reconcile plan.
  name: Sonatype Nexus Repository Reconcile Plan API
  slug: nexus-reconcile-plan-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Recovery Mode API from Sonatype Nexus Repository — 1 operation(s) for recovery mode.
  name: Sonatype Nexus Repository Recovery Mode API
  slug: nexus-recovery-mode-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Repository Browse API from Sonatype Nexus Repository — 1 operation(s) for repository browse.
  name: Sonatype Nexus Repository Repository Browse API
  slug: nexus-repository-browse-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The REPOSITORY_DASHBOARD API from Sonatype Nexus Repository — 2 operation(s) for repository_dashboard.
  name: Sonatype Nexus Repository REPOSITORY DASHBOARD API
  slug: nexus-repository-dashboard-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Repository Management API from Sonatype Nexus Repository — 144 operation(s) for repository management.
  name: Sonatype Nexus Repository Repository Management API
  slug: nexus-repository-management-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Routing rules API from Sonatype Nexus Repository — 2 operation(s) for routing rules.
  name: Sonatype Nexus Repository Routing rules API
  slug: nexus-routing-rules-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Script API from Sonatype Nexus Repository — 3 operation(s) for script.
  name: Sonatype Nexus Repository Script API
  slug: nexus-script-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security: Atlassian Crowd API from Sonatype Nexus Repository — 3 operation(s) for security: atlassian crowd.'
  name: 'Sonatype Nexus Repository Security: Atlassian Crowd API'
  slug: nexus-security-atlassian-crowd-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security: certificates API from Sonatype Nexus Repository — 3 operation(s) for security: certificates.'
  name: 'Sonatype Nexus Repository Security: certificates API'
  slug: nexus-security-certificates-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security: IP Allow List API from Sonatype Nexus Repository — 6 operation(s) for security: ip allow list.'
  name: 'Sonatype Nexus Repository Security: IP Allow List API'
  slug: nexus-security-ip-allow-list-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security Management: Anonymous Access API from Sonatype Nexus Repository — 1 operation(s) for security management: anonymous access.'
  name: 'Sonatype Nexus Repository Security Management: Anonymous Access API'
  slug: nexus-security-management-anonymous-access-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: API access API from Sonatype Nexus Repository — 1 operation(s) for security management: api access.'
  name: 'Sonatype Nexus Repository Security management: API access API'
  slug: nexus-security-management-api-access-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: api keys principals encryption API from Sonatype Nexus Repository — 1 operation(s) for security management: api keys principals encryption.'
  name: 'Sonatype Nexus Repository Security management: api keys principals encryption API'
  slug: nexus-security-management-api-keys-principals-encryption-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Security management API from Sonatype Nexus Repository — 1 operation(s) for security management.
  name: Sonatype Nexus Repository Security management API
  slug: nexus-security-management-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: JWT API from Sonatype Nexus Repository — 1 operation(s) for security management: jwt.'
  name: 'Sonatype Nexus Repository Security management: JWT API'
  slug: nexus-security-management-jwt-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: LDAP API from Sonatype Nexus Repository — 8 operation(s) for security management: ldap.'
  name: 'Sonatype Nexus Repository Security management: LDAP API'
  slug: nexus-security-management-ldap-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: OAuth2 users API from Sonatype Nexus Repository — 2 operation(s) for security management: oauth2 users.'
  name: 'Sonatype Nexus Repository Security management: OAuth2 users API'
  slug: nexus-security-management-oauth2-users-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: privileges API from Sonatype Nexus Repository — 14 operation(s) for security management: privileges.'
  name: 'Sonatype Nexus Repository Security management: privileges API'
  slug: nexus-security-management-privileges-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: realms API from Sonatype Nexus Repository — 2 operation(s) for security management: realms.'
  name: 'Sonatype Nexus Repository Security management: realms API'
  slug: nexus-security-management-realms-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: roles API from Sonatype Nexus Repository — 3 operation(s) for security management: roles.'
  name: 'Sonatype Nexus Repository Security management: roles API'
  slug: nexus-security-management-roles-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: SAML API from Sonatype Nexus Repository — 3 operation(s) for security management: saml.'
  name: 'Sonatype Nexus Repository Security management: SAML API'
  slug: nexus-security-management-saml-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: SAML users API from Sonatype Nexus Repository — 2 operation(s) for security management: saml users.'
  name: 'Sonatype Nexus Repository Security management: SAML users API'
  slug: nexus-security-management-saml-users-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: SAML users (v2) API from Sonatype Nexus Repository — 1 operation(s) for security management: saml users (v2).'
  name: 'Sonatype Nexus Repository Security management: SAML users (v2) API'
  slug: nexus-security-management-saml-users-v2-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: secrets encryption API from Sonatype Nexus Repository — 1 operation(s) for security management: secrets encryption.'
  name: 'Sonatype Nexus Repository Security management: secrets encryption API'
  slug: nexus-security-management-secrets-encryption-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: service account tokens API from Sonatype Nexus Repository — 2 operation(s) for security management: service account tokens.'
  name: 'Sonatype Nexus Repository Security management: service account tokens API'
  slug: nexus-security-management-service-account-tokens-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security Management: SSRF Protection API from Sonatype Nexus Repository — 1 operation(s) for security management: ssrf protection.'
  name: 'Sonatype Nexus Repository Security Management: SSRF Protection API'
  slug: nexus-security-management-ssrf-protection-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: user tokens API from Sonatype Nexus Repository — 2 operation(s) for security management: user tokens.'
  name: 'Sonatype Nexus Repository Security management: user tokens API'
  slug: nexus-security-management-user-tokens-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security management: users API from Sonatype Nexus Repository — 5 operation(s) for security management: users.'
  name: 'Sonatype Nexus Repository Security management: users API'
  slug: nexus-security-management-users-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The Security: OAuth2/OIDC API from Sonatype Nexus Repository — 1 operation(s) for security: oauth2/oidc.'
  name: 'Sonatype Nexus Repository Security: OAuth2/OIDC API'
  slug: nexus-security-oauth2-oidc-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Staging API from Sonatype Nexus Repository — 2 operation(s) for staging.
  name: Sonatype Nexus Repository Staging API
  slug: nexus-staging-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Support API from Sonatype Nexus Repository — 2 operation(s) for support.
  name: Sonatype Nexus Repository Support API
  slug: nexus-support-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: 'The System: Nodes API from Sonatype Nexus Repository — 2 operation(s) for system: nodes.'
  name: 'Sonatype Nexus Repository System: Nodes API'
  slug: nexus-system-nodes-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Tags API from Sonatype Nexus Repository — 3 operation(s) for tags.
  name: Sonatype Nexus Repository Tags API
  slug: nexus-tags-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Usage History API from Sonatype Nexus Repository — 1 operation(s) for usage history.
  name: Sonatype Nexus Repository Usage History API
  slug: nexus-usage-history-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Datastore API from Sonatype Nexus Repository — 1 operation(s) for datastore.
  name: Sonatype Nexus Repository Datastore API
  slug: nexus-datastore-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The BlobStores API from Sonatype Nexus Repository, for blobstores.
  name: Sonatype Nexus Repository Blob Stores API
  slug: nexus-blobstores-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Repositories API from Sonatype Nexus Repository, for repositories.
  name: Sonatype Nexus Repository Repositories API
  slug: nexus-repositories-api
- baseURL: https://repo.sonatype.com/service/rest
  baseurl_source: declared
  description: The Security API from Sonatype Nexus Repository, for security.
  name: Sonatype Nexus Repository Security API
  slug: nexus-security-api
artifact_total: 202
asyncapis:
- description: ''
  name: Nexus Webhooks
  slug: nexus-webhooks
collections:
- collection_type: open
  name: Sonatype Nexus Repository REST Assets API
  slug: open-nexus-assets-api
- collection_type: open
  name: Sonatype Nexus Repository REST Assets BlobStores API
  slug: open-nexus-blobstores-api
- collection_type: open
  name: Sonatype Nexus Repository REST Assets Components API
  slug: open-nexus-components-api
- collection_type: open
  name: Sonatype Nexus Repository REST Assets Repositories API
  slug: open-nexus-repositories-api
- collection_type: open
  name: Sonatype Nexus Repository REST Assets Search API
  slug: open-nexus-search-api
- collection_type: open
  name: Sonatype Nexus Repository REST Assets Security API
  slug: open-nexus-security-api
- collection_type: open
  name: Sonatype Nexus Repository REST Assets Status API
  slug: open-nexus-status-api
- collection_type: open
  name: Sonatype Nexus Repository REST Assets Tasks API
  slug: open-nexus-tasks-api
- collection_type: open
  name: Sonatype Nexus Repository REST API
  slug: open-nexus
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sonatype-nexus/overview
- group: start
  title: ''
  type: Portal
  url: https://www.sonatype.com/products/sonatype-nexus-repository
- group: design
  href: https://artifacts.apis.io/nexus/rules/nexus-rules.yml
  title: ''
  type: Spectral
  url: rules/nexus-rules.yml
- group: design
  href: https://artifacts.apis.io/nexus/json-ld/nexus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nexus-context.jsonld
- group: design
  href: https://artifacts.apis.io/nexus/vocabulary/nexus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nexus-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nexus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nexus/asyncapi/nexus-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nexus-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nexus/data-model/nexus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexus-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nexus/changelog/nexus-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nexus-changelog.yml
- group: design
  href: https://artifacts.apis.io/nexus/conventions/nexus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexus-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sonatype.com/
- group: auth
  href: https://artifacts.apis.io/nexus/security/nexus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nexus-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.sonatype.com/report-a-security-vulnerability
- group: auth
  href: https://artifacts.apis.io/nexus/security/nexus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nexus-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://help.sonatype.com/en/sonatype-sunsetting-information.html
- group: design
  href: https://artifacts.apis.io/nexus/lifecycle/nexus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nexus-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nexus/errors/nexus-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexus-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nexus/conformance/nexus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexus-conformance.yml
- group: other
  href: https://artifacts.apis.io/nexus/overlays/nexus-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nexus-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/nexus/llms/nexus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexus-llms.txt
- group: auth
  href: https://artifacts.apis.io/nexus/well-known/nexus-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nexus-status-security.txt
- group: agent
  href: https://artifacts.apis.io/nexus/well-known/nexus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexus-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexus/hosts/nexus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nexus-hosts.yml
- group: build
  href: https://artifacts.apis.io/nexus/integrations/nexus-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nexus-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nexus/vendors/nexus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nexus-vendors.yml
- group: build
  href: https://artifacts.apis.io/nexus/packages/nexus-packages.yml
  title: ''
  type: SDKs
  url: packages/nexus-packages.yml
- group: build
  href: https://artifacts.apis.io/nexus/packages/nexus-packages.yml
  title: ''
  type: Packages
  url: packages/nexus-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sonatype.com/
- group: commercial
  href: https://artifacts.apis.io/nexus/plans/nexus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nexus/rate-limits/nexus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nexus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nexus/finops/nexus-finops.yml
  title: ''
  type: FinOps
  url: finops/nexus-finops.yml
- group: other
  href: https://artifacts.apis.io/nexus/capabilities/nexus-capability-edges.yml
  title: Nexus Repository Manager Business Capability Map
  type: CapabilityMap
  url: capabilities/nexus-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nexus/agentic-access/nexus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nexus-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nexus/security/nexus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexus-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nexus/authentication/nexus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexus-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sonatype
- group: build
  title: ''
  type: GitHub
  url: https://github.com/sonatype/nexus-public
- group: build
  title: ''
  type: Integrations
  url: https://www.sonatype.com/products/integrations
- group: company
  title: ''
  type: Website
  url: https://www.sonatype.com/products/sonatype-nexus-repository
- group: docs
  title: ''
  type: Documentation
  url: https://help.sonatype.com/en/sonatype-nexus-repository.html
- group: docs
  title: ''
  type: APIReference
  url: https://help.sonatype.com/en/api-reference.html
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sonatype.com/en/install-nexus-repository.html
- group: operate
  title: ''
  type: Support
  url: https://support.sonatype.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sonatype
- group: company
  title: ''
  type: Blog
  url: https://www.sonatype.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.sonatype.com/blog/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sonatype.com/products/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sonatype.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sonatype.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sonatype.com/
- group: start
  title: ''
  type: Login
  url: https://my.sonatype.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sonatype.com/newsroom
- group: other
  href: https://artifacts.apis.io/nexus/privacy/nexus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nexus-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/nexus/deprecation/nexus-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/nexus-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/nexus/compliance/nexus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nexus-compliance.yml
created: '2024-01-01'
description: Sonatype Nexus Repository (formerly Nexus Repository Manager) is Sonatype's artifact repository manager for packages, containers, build artifacts and AI/ML models across Maven, npm, Docker/OCI, PyPI, NuGet, Helm, Go, Hugging Face and 25+ other formats, available as a free self-hosted Community Edition, Pro, Pro+ and Enterprise editions, and as Nexus Repository Cloud. Every instance serves its REST API under /service/rest and publishes the OpenAPI document at <nexus_url>/service/rest/swagger.json without privileges; this record carries the 470-operation document served by Sonatype's own public instance at repo.sonatype.com (3.97.2-02).
finops:
- has_sources: true
  method: derived
  name: Sonatype Nexus Repository Finops
  primary_unit: ''
  service_category: ''
  slug: nexus-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nexus.png
json_schemas:
- name: AnonymousAccessSettingsXO
  property_count: 3
  slug: nexus-anonymous-access-settings-xo
- name: AnsibleGalaxyProxyApiRepository
  property_count: 13
  slug: nexus-ansible-galaxy-proxy-api-repository
- name: ApiAccessCheckXo
  property_count: 4
  slug: nexus-api-access-check-xo
- name: ApiAccessResultXo
  property_count: 4
  slug: nexus-api-access-result-xo
- name: ApiCertificate
  property_count: 12
  slug: nexus-api-certificate
- name: ApiCreateUser
  property_count: 7
  slug: nexus-api-create-user
- name: ApiEmailConfiguration
  property_count: 12
  slug: nexus-api-email-configuration
- name: ApiEmailValidation
  property_count: 2
  slug: nexus-api-email-validation
- name: ApiKeysReEncryptionRequestApiXO
  property_count: 3
  slug: nexus-api-keys-re-encryption-request-api-xo
- name: ApiLicenseDetailsXO
  property_count: 11
  slug: nexus-api-license-details-xo
- name: ApiPermissionsResponse
  property_count: 5
  slug: nexus-api-permissions-response
- name: ApiPrivilegeApplication
  property_count: 6
  slug: nexus-api-privilege-application
- name: ApiPrivilegeRepositoryAdmin
  property_count: 7
  slug: nexus-api-privilege-repository-admin
- name: ApiPrivilegeRepositoryContentSelectorRequest
  property_count: 6
  slug: nexus-api-privilege-repository-content-selector-request
- name: ApiPrivilegeRepositoryContentSelector
  property_count: 8
  slug: nexus-api-privilege-repository-content-selector
- name: ApiPrivilegeRepositoryView
  property_count: 7
  slug: nexus-api-privilege-repository-view
- name: ApiPrivilegeScript
  property_count: 6
  slug: nexus-api-privilege-script
- name: ApiUser
  property_count: 9
  slug: nexus-api-user
- name: ApiUserSource
  property_count: 2
  slug: nexus-api-user-source
- name: AssetImportResponseXO
  property_count: 8
  slug: nexus-asset-import-response-xo
- name: AssetXO
  property_count: 18
  slug: nexus-asset-xo
- name: AzureConnectionXO
  property_count: 4
  slug: nexus-azure-connection-xo
- name: BaseTagXO
  property_count: 1
  slug: nexus-base-tag-xo
- name: BrowseNodeXO
  property_count: 7
  slug: nexus-browse-node-xo
- name: BulkUploadResultXO
  property_count: 5
  slug: nexus-bulk-upload-result-xo
- name: CapabilityDTO
  property_count: 13
  slug: nexus-capability-dto
- name: CapabilityTypeDTO
  property_count: 4
  slug: nexus-capability-type-dto
- name: CargoProxyApiRepository
  property_count: 14
  slug: nexus-cargo-proxy-api-repository
- name: CleanupPolicyResourceXO
  property_count: 9
  slug: nexus-cleanup-policy-resource-xo
- name: ComponentVersionsPageXO
  property_count: 4
  slug: nexus-component-versions-page-xo
- name: ComponentXO
  property_count: 9
  slug: nexus-component-xo
- name: ConfigurationApplyResponseXO
  property_count: 3
  slug: nexus-configuration-apply-response-xo
- name: ContentSelectorApiCreateRequest
  property_count: 3
  slug: nexus-content-selector-api-create-request
- name: ContentSelectorApiResponse
  property_count: 4
  slug: nexus-content-selector-api-response
- name: ContentSelectorApiUpdateRequest
  property_count: 2
  slug: nexus-content-selector-api-update-request
- name: CreateLdapServerXo
  property_count: 30
  slug: nexus-create-ldap-server-xo
- name: CrowdApiXO
  property_count: 7
  slug: nexus-crowd-api-xo
- name: CurrentIpXO
  property_count: 2
  slug: nexus-current-ip-xo
- name: DataStoreApiUpdateXO
  property_count: 8
  slug: nexus-data-store-api-update-xo
- name: DataStoreApiXO
  property_count: 7
  slug: nexus-data-store-api-xo
- name: DockerProxyApiRepository
  property_count: 15
  slug: nexus-docker-proxy-api-repository
- name: EntryXO
  property_count: 2
  slug: nexus-entry-xo
- name: EulaStatus
  property_count: 2
  slug: nexus-eula-status
- name: GenericBlobStoreApiResponse
  property_count: 8
  slug: nexus-generic-blob-store-api-response
- name: GlobalEvaluationSettingsXO
  property_count: 7
  slug: nexus-global-evaluation-settings-xo
- name: GlobalSettingsWithRepositoriesXO
  property_count: 5
  slug: nexus-global-settings-with-repositories-xo
- name: GoogleCloudBlobstoreApiModel
  property_count: 4
  slug: nexus-google-cloud-blobstore-api-model
- name: GroupBlobStoreApiCreateRequest
  property_count: 5
  slug: nexus-group-blob-store-api-create-request
- name: GroupBlobStoreApiModel
  property_count: 4
  slug: nexus-group-blob-store-api-model
- name: GroupBlobStoreApiUpdateRequest
  property_count: 4
  slug: nexus-group-blob-store-api-update-request
- name: HttpSettingsXo
  property_count: 6
  slug: nexus-http-settings-xo
- name: InstanceConfigurationXO
  property_count: 1
  slug: nexus-instance-configuration-xo
- name: IpAllowListEntriesPageXO
  property_count: 5
  slug: nexus-ip-allow-list-entries-page-xo
- name: IpAllowListEntryXO
  property_count: 8
  slug: nexus-ip-allow-list-entry-xo
- name: IpAllowListSettingsXO
  property_count: 7
  slug: nexus-ip-allow-list-settings-xo
- name: IqAuditXo
  property_count: 3
  slug: nexus-iq-audit-xo
- name: IqCapabilitiesXo
  property_count: 5
  slug: nexus-iq-capabilities-xo
- name: IqConnectionVerificationXo
  property_count: 3
  slug: nexus-iq-connection-verification-xo
- name: IqConnectionXo
  property_count: 12
  slug: nexus-iq-connection-xo
- name: LdapSchemaTemplateXo
  property_count: 18
  slug: nexus-ldap-schema-template-xo
- name: LdapTestUserMappingXo
  property_count: 4
  slug: nexus-ldap-test-user-mapping-xo
- name: LdapVerifyLoginXo
  property_count: 3
  slug: nexus-ldap-verify-login-xo
- name: MaliciousRiskOnDiskCountResponse
  property_count: 3
  slug: nexus-malicious-risk-on-disk-count-response
- name: MandatoryTelemetryAcknowledgementStatus
  property_count: 1
  slug: nexus-mandatory-telemetry-acknowledgement-status
- name: MonthlyMetricXO
  property_count: 9
  slug: nexus-monthly-metric-xo
- name: NodeInformation
  property_count: 1
  slug: nexus-node-information
- name: NugetProxyApiRepository
  property_count: 14
  slug: nexus-nuget-proxy-api-repository
- name: OAuth2OidcConfigurationXO
  property_count: 17
  slug: nexus-oauth2-oidc-configuration-xo
- name: OAuth2UserXO
  property_count: 6
  slug: nexus-oauth2-user-xo
- name: PageAssetXO
  property_count: 3
  slug: nexus-page-asset-xo
- name: PageComponentXO
  property_count: 3
  slug: nexus-page-component-xo
- name: Page
  property_count: 3
  slug: nexus-page
- name: PageTagXO
  property_count: 3
  slug: nexus-page-tag-xo
- name: PageTaskXO
  property_count: 3
  slug: nexus-page-task-xo
- name: PatchGlobalSettingsAndRepositoriesRequestXO
  property_count: 6
  slug: nexus-patch-global-settings-and-repositories-request-xo
- name: PatchGlobalSettingsAndRepositoriesResponseXO
  property_count: 6
  slug: nexus-patch-global-settings-and-repositories-response-xo
- name: PyPiProxyApiRepository
  property_count: 14
  slug: nexus-py-pi-proxy-api-repository
- name: ReEncryptionRequestApiXO
  property_count: 2
  slug: nexus-re-encryption-request-api-xo
- name: ReadLdapServerXo
  property_count: 31
  slug: nexus-read-ldap-server-xo
- name: RealmApiXO
  property_count: 2
  slug: nexus-realm-api-xo
- name: ReconcilePlanSummaryXO
  property_count: 5
  slug: nexus-reconcile-plan-summary-xo
- name: ReconcilePlanWithDetailsXO
  property_count: 7
  slug: nexus-reconcile-plan-with-details-xo
- name: RepositoriesForVersionResponse
  property_count: 2
  slug: nexus-repositories-for-version-response
- name: RepositoryDashboardResponse
  property_count: 8
  slug: nexus-repository-dashboard-response
- name: RepositoryEvaluationSettingsXO
  property_count: 4
  slug: nexus-repository-evaluation-settings-xo
- name: RoleXORequest
  property_count: 5
  slug: nexus-role-xorequest
- name: RoleXOResponse
  property_count: 7
  slug: nexus-role-xoresponse
- name: RoutingRuleXO
  property_count: 4
  slug: nexus-routing-rule-xo
- name: S3BlobStoreApiModel
  property_count: 4
  slug: nexus-s3-blob-store-api-model
- name: SamlConfigurationXO
  property_count: 9
  slug: nexus-saml-configuration-xo
- name: SamlUserXO
  property_count: 6
  slug: nexus-saml-user-xo
- name: ScriptResultXO
  property_count: 2
  slug: nexus-script-result-xo
- name: ScriptXO
  property_count: 3
  slug: nexus-script-xo
- name: ServiceAccountCreateXO
  property_count: 4
  slug: nexus-service-account-create-xo
- name: ServiceAccountCreatedXO
  property_count: 4
  slug: nexus-service-account-created-xo
- name: ServiceAccountXO
  property_count: 8
  slug: nexus-service-account-xo
- name: SsrfProtectionConfigurationXO
  property_count: 3
  slug: nexus-ssrf-protection-configuration-xo
- name: StagingResponse
  property_count: 3
  slug: nexus-staging-response
- name: SuggestXO
  property_count: 6
  slug: nexus-suggest-xo
- name: SupportZipGeneratorRequest
  property_count: 14
  slug: nexus-support-zip-generator-request
- name: SupportZipXO
  property_count: 4
  slug: nexus-support-zip-xo
- name: SystemCheckResultsApiDTO
  property_count: 3
  slug: nexus-system-check-results-api-dto
- name: TagXO
  property_count: 4
  slug: nexus-tag-xo
- name: TaskTemplateXO
  property_count: 9
  slug: nexus-task-template-xo
- name: TaskXO
  property_count: 18
  slug: nexus-task-xo
- name: TerraformProxyApiRepository
  property_count: 14
  slug: nexus-terraform-proxy-api-repository
- name: TransferCompleteXO
  property_count: 7
  slug: nexus-transfer-complete-xo
- name: UpdateLdapServerXo
  property_count: 31
  slug: nexus-update-ldap-server-xo
- name: UpdateScheduleRequest
  property_count: 1
  slug: nexus-update-schedule-request
- name: UpdateSettingsRequestXO
  property_count: 4
  slug: nexus-update-settings-request-xo
- name: UpdateTaskTemplateXO
  property_count: 8
  slug: nexus-update-task-template-xo
- name: UploadDefinitionXO
  property_count: 4
  slug: nexus-upload-definition-xo
- name: UsageHistoryXO
  property_count: 3
  slug: nexus-usage-history-xo
- name: UserTokenListXO
  property_count: 2
  slug: nexus-user-token-list-xo
- name: UserTokenXO
  property_count: 9
  slug: nexus-user-token-xo
- name: UserTokensApiModel
  property_count: 4
  slug: nexus-user-tokens-api-model
jsonld:
- class_count: 120
  name: Nexus Context
  property_count: 306
  slug: nexus-context
layout: provider
modified: '2026-11-05'
name: Sonatype Nexus Repository
nav: Providers
network: true
overview: 'Sonatype Nexus Repository publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 62 APIs, including Assets API, Components API, Search API, and 59 more. Tagged areas include Artifact Management, DevOps, Docker, Maven, and npm.


  The Sonatype Nexus Repository catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Sonatype Nexus Repository''s developer surface includes developer portal, changelog, authentication, GitHub presence, documentation, API reference, getting-started guide, and 48 more developer resources.'
plans:
- name: Sonatype Nexus Repository Plans Pricing
  plan_count: 7
  slug: nexus-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Sonatype Nexus Repository Rate Limits
  slug: nexus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Sonatype Nexus Repository API Rules
  rule_count: 39
  severity_counts:
    error: 22
    hint: 0
    info: 2
    warn: 15
  slug: nexus-rules
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 15.1
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.74
  coverage:
    artifact_dirs: 43
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 35.6
    contract_quality: 61.9
    developer_ergonomics: 37.8
    discoverability: 85.7
    operational_transparency: 73.8
  previous_composite: 66.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 62
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/nexus/nexus-2026-06-20T190305.png
security:
- kind: authentication
  name: Sonatype Nexus Repository Authentication
  slug: nexus-authentication
  summary_line: http/anonymous/header · 5 schemes
- kind: domain-security
  name: Sonatype Nexus Repository Domain Security
  slug: nexus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sonatype Nexus Repository Vulnerability Disclosure
  slug: nexus-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Sonatype Nexus Repository Trust Center
  slug: nexus-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, NIST CSF 2.0
skill_count: 4
skills:
- name: nexus-create-hosted-repo-and-upload
  slug: nexus-create-hosted-repo-and-upload
  url: https://artifacts.apis.io/nexus/skills/nexus-create-hosted-repo-and-upload.md
- name: nexus-manage-users-and-user-tokens
  slug: nexus-manage-users-and-user-tokens
  url: https://artifacts.apis.io/nexus/skills/nexus-manage-users-and-user-tokens.md
- name: nexus-run-maintenance-task
  slug: nexus-run-maintenance-task
  url: https://artifacts.apis.io/nexus/skills/nexus-run-maintenance-task.md
- name: nexus-search-and-download-asset
  slug: nexus-search-and-download-asset
  url: https://artifacts.apis.io/nexus/skills/nexus-search-and-download-asset.md
slug: nexus
tags:
- Artifact Management
- DevOps
- Docker
- Maven
- npm
- Package Management
- Repository Manager
- Software Supply Chain
- Repository
- Developer Tools
- Artifact Repository
- Helm
- NuGet
- OCI
- PyPI
- Sonatype
website: https://www.sonatype.com/products/sonatype-nexus-repository
---

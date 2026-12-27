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
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 67
  human_in_the_loop: 0
  name: Red Hat Enterprise Linux 8 Agentic Access
  operation_count: 259
  slug: red-hat-enterprise-linux-8-agentic-access
  summary_line: 259 operations · 67 acting
api_count: 7
apis:
- description: Cockpit is a web-based system management interface for RHEL that exposes internal D-Bus and system APIs through a WebSocket-based transport. The Cockpit API provides access to system configuration, st
  name: RHEL 8 Cockpit Web Console API
  slug: cockpit-api
- description: RHEL System Roles are a collection of Ansible roles and modules for automating RHEL system configuration tasks including networking, storage, certificate management, SELinux, time sync, and firewall c
  name: RHEL 8 System Roles API
  slug: system-roles-api
- baseURL: https://access.redhat.com/hydra/rest/securitydata
  baseurl_source: declared
  description: OVAL XML definitions for vulnerability scanning
  name: Red Hat Enterprise Linux 8 OVAL API
  slug: red-hat-enterprise-linux-8-oval-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The accounts_staleness API from Red Hat Enterprise Linux 8 — 2 operation(s) for accounts_staleness.
  name: Red Hat Enterprise Linux 8 Accounts Staleness API
  slug: red-hat-enterprise-linux-8-accounts-staleness-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The ack API from Red Hat Enterprise Linux 8 — 3 operation(s) for ack.
  name: Red Hat Enterprise Linux 8 Ack API
  slug: red-hat-enterprise-linux-8-ack-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The ackcount API from Red Hat Enterprise Linux 8 — 2 operation(s) for ackcount.
  name: Red Hat Enterprise Linux 8 Ackcount API
  slug: red-hat-enterprise-linux-8-ackcount-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Announcement API from Red Hat Enterprise Linux 8 — 1 operation(s) for announcement.
  name: Red Hat Enterprise Linux 8 Announcement API
  slug: red-hat-enterprise-linux-8-announcement-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Apistatus API from Red Hat Enterprise Linux 8 — 1 operation(s) for apistatus.
  name: Red Hat Enterprise Linux 8 Apistatus API
  slug: red-hat-enterprise-linux-8-apistatus-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The architecture API from Red Hat Enterprise Linux 8 — 1 operation(s) for architecture.
  name: Red Hat Enterprise Linux 8 Architecture API
  slug: red-hat-enterprise-linux-8-architecture-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The autosubexclusion API from Red Hat Enterprise Linux 8 — 2 operation(s) for autosubexclusion.
  name: Red Hat Enterprise Linux 8 Autosubexclusion API
  slug: red-hat-enterprise-linux-8-autosubexclusion-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The blueprint API from Red Hat Enterprise Linux 8 — 5 operation(s) for blueprint.
  name: Red Hat Enterprise Linux 8 Blueprint API
  slug: red-hat-enterprise-linux-8-blueprint-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Business Risk API from Red Hat Enterprise Linux 8 — 1 operation(s) for business risk.
  name: Red Hat Enterprise Linux 8 Business Risk API
  slug: red-hat-enterprise-linux-8-business-risk-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The compose API from Red Hat Enterprise Linux 8 — 4 operation(s) for compose.
  name: Red Hat Enterprise Linux 8 Compose API
  slug: red-hat-enterprise-linux-8-compose-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Composes API from Red Hat Enterprise Linux 8 — 1 operation(s) for composes.
  name: Red Hat Enterprise Linux 8 Composes API
  slug: red-hat-enterprise-linux-8-composes-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Content API from Red Hat Enterprise Linux 8 — 16 operation(s) for content.
  name: Red Hat Enterprise Linux 8 Content API
  slug: red-hat-enterprise-linux-8-content-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Dashbar API from Red Hat Enterprise Linux 8 — 1 operation(s) for dashbar.
  name: Red Hat Enterprise Linux 8 Dashbar API
  slug: red-hat-enterprise-linux-8-dashbar-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Dashboard API from Red Hat Enterprise Linux 8 — 1 operation(s) for dashboard.
  name: Red Hat Enterprise Linux 8 Dashboard API
  slug: red-hat-enterprise-linux-8-dashboard-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The disabled-rules API from Red Hat Enterprise Linux 8 — 2 operation(s) for disabled-rules.
  name: Red Hat Enterprise Linux 8 Disabled Rules API
  slug: red-hat-enterprise-linux-8-disabled-rules-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The distribution API from Red Hat Enterprise Linux 8 — 3 operation(s) for distribution.
  name: Red Hat Enterprise Linux 8 Distribution API
  slug: red-hat-enterprise-linux-8-distribution-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Experimental API from Red Hat Enterprise Linux 8 — 1 operation(s) for experimental.
  name: Red Hat Enterprise Linux 8 Experimental API
  slug: red-hat-enterprise-linux-8-experimental-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Feature API from Red Hat Enterprise Linux 8 — 1 operation(s) for feature.
  name: Red Hat Enterprise Linux 8 Feature API
  slug: red-hat-enterprise-linux-8-feature-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The groups API from Red Hat Enterprise Linux 8 — 6 operation(s) for groups.
  name: Red Hat Enterprise Linux 8 Groups API
  slug: red-hat-enterprise-linux-8-groups-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The hostack API from Red Hat Enterprise Linux 8 — 2 operation(s) for hostack.
  name: Red Hat Enterprise Linux 8 Hostack API
  slug: red-hat-enterprise-linux-8-hostack-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The hosts API from Red Hat Enterprise Linux 8 — 10 operation(s) for hosts.
  name: Red Hat Enterprise Linux 8 Hosts API
  slug: red-hat-enterprise-linux-8-hosts-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Ids API from Red Hat Enterprise Linux 8 — 6 operation(s) for ids.
  name: Red Hat Enterprise Linux 8 IDs API
  slug: red-hat-enterprise-linux-8-ids-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The kcs API from Red Hat Enterprise Linux 8 — 2 operation(s) for kcs.
  name: Red Hat Enterprise Linux 8 Kcs API
  slug: red-hat-enterprise-linux-8-kcs-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The meta API from Red Hat Enterprise Linux 8 — 3 operation(s) for meta.
  name: Red Hat Enterprise Linux 8 Meta API
  slug: red-hat-enterprise-linux-8-meta-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The noAuth API from Red Hat Enterprise Linux 8 — 1 operation(s) for noauth.
  name: Red Hat Enterprise Linux 8 No Auth API
  slug: red-hat-enterprise-linux-8-noauth-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Notifications API from Red Hat Enterprise Linux 8 — 1 operation(s) for notifications.
  name: Red Hat Enterprise Linux 8 Notifications API
  slug: red-hat-enterprise-linux-8-notifications-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The oscap API from Red Hat Enterprise Linux 8 — 3 operation(s) for oscap.
  name: Red Hat Enterprise Linux 8 Oscap API
  slug: red-hat-enterprise-linux-8-oscap-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The package API from Red Hat Enterprise Linux 8 — 1 operation(s) for package.
  name: Red Hat Enterprise Linux 8 Package API
  slug: red-hat-enterprise-linux-8-package-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Packages API from Red Hat Enterprise Linux 8 — 4 operation(s) for packages.
  name: Red Hat Enterprise Linux 8 Packages API
  slug: red-hat-enterprise-linux-8-packages-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The pathway API from Red Hat Enterprise Linux 8 — 5 operation(s) for pathway.
  name: Red Hat Enterprise Linux 8 Pathway API
  slug: red-hat-enterprise-linux-8-pathway-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Playbooks API from Red Hat Enterprise Linux 8 — 1 operation(s) for playbooks.
  name: Red Hat Enterprise Linux 8 Playbooks API
  slug: red-hat-enterprise-linux-8-playbooks-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Policies API from Red Hat Enterprise Linux 8 — 11 operation(s) for policies.
  name: Red Hat Enterprise Linux 8 Policies API
  slug: red-hat-enterprise-linux-8-policies-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The rating API from Red Hat Enterprise Linux 8 — 4 operation(s) for rating.
  name: Red Hat Enterprise Linux 8 Rating API
  slug: red-hat-enterprise-linux-8-rating-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The recommendations API from Red Hat Enterprise Linux 8 — 1 operation(s) for recommendations.
  name: Red Hat Enterprise Linux 8 Recommendations API
  slug: red-hat-enterprise-linux-8-recommendations-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Report API from Red Hat Enterprise Linux 8 — 2 operation(s) for report.
  name: Red Hat Enterprise Linux 8 Report API
  slug: red-hat-enterprise-linux-8-report-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Reports API from Red Hat Enterprise Linux 8 — 12 operation(s) for reports.
  name: Red Hat Enterprise Linux 8 Reports API
  slug: red-hat-enterprise-linux-8-reports-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The resource-types API from Red Hat Enterprise Linux 8 — 2 operation(s) for resource-types.
  name: Red Hat Enterprise Linux 8 Resource Types API
  slug: red-hat-enterprise-linux-8-resource-types-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The rule API from Red Hat Enterprise Linux 8 — 8 operation(s) for rule.
  name: Red Hat Enterprise Linux 8 Rule API
  slug: red-hat-enterprise-linux-8-rule-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The rulecategory API from Red Hat Enterprise Linux 8 — 2 operation(s) for rulecategory.
  name: Red Hat Enterprise Linux 8 Rulecategory API
  slug: red-hat-enterprise-linux-8-rulecategory-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The stats API from Red Hat Enterprise Linux 8 — 5 operation(s) for stats.
  name: Red Hat Enterprise Linux 8 Stats API
  slug: red-hat-enterprise-linux-8-stats-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The system API from Red Hat Enterprise Linux 8 — 3 operation(s) for system.
  name: Red Hat Enterprise Linux 8 System API
  slug: red-hat-enterprise-linux-8-system-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The system_profile API from Red Hat Enterprise Linux 8 — 4 operation(s) for system_profile.
  name: Red Hat Enterprise Linux 8 System Profile API
  slug: red-hat-enterprise-linux-8-system-profile-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The systemtype API from Red Hat Enterprise Linux 8 — 2 operation(s) for systemtype.
  name: Red Hat Enterprise Linux 8 Systemtype API
  slug: red-hat-enterprise-linux-8-systemtype-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Templates API from Red Hat Enterprise Linux 8 — 4 operation(s) for templates.
  name: Red Hat Enterprise Linux 8 Templates API
  slug: red-hat-enterprise-linux-8-templates-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The topic API from Red Hat Enterprise Linux 8 — 4 operation(s) for topic.
  name: Red Hat Enterprise Linux 8 Topic API
  slug: red-hat-enterprise-linux-8-topic-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The user-preferences API from Red Hat Enterprise Linux 8 — 1 operation(s) for user-preferences.
  name: Red Hat Enterprise Linux 8 User Preferences API
  slug: red-hat-enterprise-linux-8-user-preferences-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Version API from Red Hat Enterprise Linux 8 — 1 operation(s) for version.
  name: Red Hat Enterprise Linux 8 Version API
  slug: red-hat-enterprise-linux-8-version-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Vulnerabilities API from Red Hat Enterprise Linux 8 — 2 operation(s) for vulnerabilities.
  name: Red Hat Enterprise Linux 8 Vulnerabilities API
  slug: red-hat-enterprise-linux-8-vulnerabilities-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The weeklyreportautosubscribe API from Red Hat Enterprise Linux 8 — 1 operation(s) for weeklyreportautosubscribe.
  name: Red Hat Enterprise Linux 8 Weeklyreportautosubscribe API
  slug: red-hat-enterprise-linux-8-weeklyreportautosubscribe-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The weeklyreportsubscription API from Red Hat Enterprise Linux 8 — 1 operation(s) for weeklyreportsubscription.
  name: Red Hat Enterprise Linux 8 Weeklyreportsubscription API
  slug: red-hat-enterprise-linux-8-weeklyreportsubscription-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Advisories API from Red Hat Enterprise Linux 8 — 5 operation(s) for advisories.
  name: Red Hat Enterprise Linux 8 Advisories API
  slug: red-hat-enterprise-linux-8-advisories-api
- baseURL: https://access.redhat.com/labs/securitydataapi
  baseurl_source: declared
  description: Common Vulnerabilities and Exposures data for Red Hat products
  name: Red Hat Enterprise Linux 8 CVEs API
  slug: red-hat-enterprise-linux-8-cves-api
- baseURL: https://console.redhat.com/
  baseurl_source: declared
  description: The Export API from Red Hat Enterprise Linux 8 — 12 operation(s) for export.
  name: Red Hat Enterprise Linux 8 Export API
  slug: red-hat-enterprise-linux-8-export-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Status API from Red Hat Enterprise Linux 8 — 4 operation(s) for status.
  name: Red Hat Enterprise Linux 8 Status API
  slug: red-hat-enterprise-linux-8-status-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Systems API from Red Hat Enterprise Linux 8 — 16 operation(s) for systems.
  name: Red Hat Enterprise Linux 8 Systems API
  slug: red-hat-enterprise-linux-8-systems-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Tags API from Red Hat Enterprise Linux 8 — 1 operation(s) for tags.
  name: Red Hat Enterprise Linux 8 Tags API
  slug: red-hat-enterprise-linux-8-tags-api
- baseURL: https://localhost:9090/cockpit
  baseurl_source: declared
  description: The Views API from Red Hat Enterprise Linux 8 — 6 operation(s) for views.
  name: Red Hat Enterprise Linux 8 Views API
  slug: red-hat-enterprise-linux-8-views-api
artifact_total: 123
collections:
- collection_type: open
  name: Red Hat Security Data Advisories API
  slug: open-red-hat-enterprise-linux-8-advisories-api
- collection_type: open
  name: Red Hat Security Data Advisories CVEs API
  slug: open-red-hat-enterprise-linux-8-cves-api
- collection_type: open
  name: Red Hat Security Data Advisories OVAL API
  slug: open-red-hat-enterprise-linux-8-oval-api
- collection_type: open
  name: Red Hat Security Data API
  slug: open-red-hat-enterprise-linux-8-security-data
common:
- group: design
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/lifecycle/red-hat-enterprise-linux-8-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/red-hat-enterprise-linux-8-lifecycle.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redhat.com/zh-cn/technologies/management/ansible/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.redhat.com/zh-cn/technologies/cloud-computing/openshift/get-started
- group: design
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/rules/red-hat-enterprise-linux-8-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-enterprise-linux-8-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/rules/red-hat-enterprise-linux-8-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/red-hat-enterprise-linux-8-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/json-ld/red-hat-enterprise-linux-8-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/red-hat-enterprise-linux-8-context.jsonld
- group: design
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/data-model/red-hat-enterprise-linux-8-data-model.yml
  title: ''
  type: DataModel
  url: data-model/red-hat-enterprise-linux-8-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://access.redhat.com/compliance
- group: design
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/errors/red-hat-enterprise-linux-8-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/red-hat-enterprise-linux-8-problem-types.yml
- group: design
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/conformance/red-hat-enterprise-linux-8-conformance.yml
  title: ''
  type: Conformance
  url: conformance/red-hat-enterprise-linux-8-conformance.yml
- group: agent
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/llms/red-hat-enterprise-linux-8-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/red-hat-enterprise-linux-8-llms.txt
- group: auth
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/well-known/red-hat-enterprise-linux-8-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/red-hat-enterprise-linux-8-security.txt
- group: auth
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/well-known/red-hat-enterprise-linux-8-cockpit-project-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/red-hat-enterprise-linux-8-cockpit-project-security.txt
- group: agent
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/well-known/red-hat-enterprise-linux-8-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/red-hat-enterprise-linux-8-well-known.yml
- group: other
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/hosts/red-hat-enterprise-linux-8-hosts.yml
  title: ''
  type: Hosts
  url: hosts/red-hat-enterprise-linux-8-hosts.yml
- group: other
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/vendors/red-hat-enterprise-linux-8-vendors.yml
  title: ''
  type: Vendors
  url: vendors/red-hat-enterprise-linux-8-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.redhat.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.redhat.com/en/about/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://access.redhat.com/management
- group: auth
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/authentication/red-hat-enterprise-linux-8-authentication.yml
  title: ''
  type: Authentication
  url: authentication/red-hat-enterprise-linux-8-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.redhat.com/en/technologies/linux-platforms/enterprise-linux
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/red-hat-enterprise-linux-8/overview
- group: commercial
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/plans/red-hat-enterprise-linux-8-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/red-hat-enterprise-linux-8-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/rate-limits/red-hat-enterprise-linux-8-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/red-hat-enterprise-linux-8-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/finops/red-hat-enterprise-linux-8-finops.yml
  title: ''
  type: FinOps
  url: finops/red-hat-enterprise-linux-8-finops.yml
- group: other
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/capabilities/red-hat-enterprise-linux-8-capability-edges.yml
  title: Red Hat Enterprise Linux 8 Business Capability Map
  type: CapabilityMap
  url: capabilities/red-hat-enterprise-linux-8-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.redhat.com/
- group: agent
  title: MCP Server for Red Hat Enterprise Linux
  type: MCPServer
  url: https://github.com/rhel-lightspeed/linux-mcp-server
- group: docs
  title: RHEL MCP Server Documentation
  type: MCPDocumentation
  url: https://rhel-lightspeed.github.io/linux-mcp-server/
- group: agent
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/agentic-access/red-hat-enterprise-linux-8-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/red-hat-enterprise-linux-8-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/security/red-hat-enterprise-linux-8-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/red-hat-enterprise-linux-8-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/security/red-hat-enterprise-linux-8-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/red-hat-enterprise-linux-8-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/security/red-hat-enterprise-linux-8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/red-hat-enterprise-linux-8-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://access.redhat.com/
- group: start
  title: ''
  type: Customer Portal
  url: https://console.redhat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/
- group: other
  title: ''
  type: Knowledge Base
  url: https://access.redhat.com/knowledgebase/
- group: operate
  title: ''
  type: Support
  url: https://access.redhat.com/support/
- group: other
  title: ''
  type: Downloads
  url: https://access.redhat.com/downloads/
- group: company
  title: ''
  type: Blog
  url: https://www.redhat.com/en/blog/channel/red-hat-enterprise-linux
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/8/html/8.0_release_notes/index
- group: auth
  title: ''
  type: Security
  url: https://access.redhat.com/security/
- group: learn
  title: ''
  type: Training
  url: https://www.redhat.com/en/services/training-and-certification
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/redhat-developer
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redhat.com/en/about/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redhat.com/en/about/agreements
- group: docs
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/openapi/_original/red-hat-enterprise-linux-8-security-data-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/red-hat-enterprise-linux-8-security-data-openapi.yml
- group: design
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/json-ld/red-hat-enterprise-linux-8-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/red-hat-enterprise-linux-8-context.jsonld
- group: docs
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/json-schema/red-hat-enterprise-linux-8-cve-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/red-hat-enterprise-linux-8-cve-schema.json
- group: design
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/json-structure/red-hat-enterprise-linux-8-cve-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/red-hat-enterprise-linux-8-cve-structure.json
- group: design
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/rules/red-hat-enterprise-linux-8-rules.yml
  title: ''
  type: SpectralRuleset
  url: rules/red-hat-enterprise-linux-8-rules.yml
- group: design
  href: https://artifacts.apis.io/red-hat-enterprise-linux-8/vocabulary/red-hat-enterprise-linux-8-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/red-hat-enterprise-linux-8-vocabulary.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.redhat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.redhat.com/
- group: company
  title: ''
  type: Blog
  url: https://www.redhat.com/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redhat.com/en/about/terms-use
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/RedHatInsights
created: '2024-01-15'
description: Red Hat Enterprise Linux 8 (RHEL 8) is an enterprise-grade Linux distribution that provides a stable, secure, and high-performance operating system platform for modern IT environments. RHEL 8 is managed and accessed programmatically through Red Hat's cloud console APIs, subscription management APIs, security data APIs, and system management interfaces including Insights, Image Builder, and Cockpit. These APIs enable automated provisioning, configuration, security scanning, patch management, and compliance reporting for RHEL deployments at scale.
examples:
- key_count: 2
  name: Red Hat Enterprise Linux 8 Get Cve Example
  slug: red-hat-enterprise-linux-8-get-cve-example
- key_count: 2
  name: Red Hat Enterprise Linux 8 List Advisories Example
  slug: red-hat-enterprise-linux-8-list-advisories-example
finops:
- has_sources: true
  method: generated
  name: Red Hat Enterprise Linux 8 Finops
  primary_unit: ''
  service_category: Operating System Subscription
  slug: red-hat-enterprise-linux-8-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/red-hat-enterprise-linux-8.png
json_schemas:
- name: Host data
  property_count: 5
  slug: red-hat-enterprise-linux-8-active-tags
- name: AdvisoryDetail
  property_count: 11
  slug: red-hat-enterprise-linux-8-advisory-detail
- name: AdvisorySummary
  property_count: 7
  slug: red-hat-enterprise-linux-8-advisory-summary
- name: AdvisoryDetail
  property_count: 4
  slug: red-hat-enterprise-linux-8-advisorydetail
- name: AdvisorySummary
  property_count: 7
  slug: red-hat-enterprise-linux-8-advisorysummary
- name: AffectedSystemsOut
  property_count: 3
  slug: red-hat-enterprise-linux-8-affected-systems-out
- name: BlueprintExportResponse
  property_count: 8
  slug: red-hat-enterprise-linux-8-blueprint-export-response
- name: BlueprintResponse
  property_count: 8
  slug: red-hat-enterprise-linux-8-blueprint-response
- name: ComposeRequest
  property_count: 7
  slug: red-hat-enterprise-linux-8-compose-request
- name: controllers.AdvisoriesDBLookup
  property_count: 12
  slug: red-hat-enterprise-linux-8-controllers-advisories-dblookup
- name: controllers.AdvisorySystemDBLookup
  property_count: 21
  slug: red-hat-enterprise-linux-8-controllers-advisory-system-dblookup
- name: controllers.PackageSystemItem
  property_count: 18
  slug: red-hat-enterprise-linux-8-controllers-package-system-item
- name: controllers.SystemAdvisoriesDBLookup
  property_count: 11
  slug: red-hat-enterprise-linux-8-controllers-system-advisories-dblookup
- name: controllers.SystemDBLookup
  property_count: 38
  slug: red-hat-enterprise-linux-8-controllers-system-dblookup
- name: controllers.TemplateSystemsDBLookup
  property_count: 17
  slug: red-hat-enterprise-linux-8-controllers-template-systems-dblookup
- name: CreateBlueprintRequest
  property_count: 7
  slug: red-hat-enterprise-linux-8-create-blueprint-request
- name: Customizations
  property_count: 27
  slug: red-hat-enterprise-linux-8-customizations
- name: CveDetailOut
  property_count: 2
  slug: red-hat-enterprise-linux-8-cve-detail-out
- name: CveDetail
  property_count: 11
  slug: red-hat-enterprise-linux-8-cve-detail
- name: Red Hat RHEL CVE
  property_count: 11
  slug: red-hat-enterprise-linux-8-cve
- name: CveSummary
  property_count: 7
  slug: red-hat-enterprise-linux-8-cve-summary
- name: CveDetail
  property_count: 4
  slug: red-hat-enterprise-linux-8-cvedetail
- name: CveSummary
  property_count: 7
  slug: red-hat-enterprise-linux-8-cvesummary
- name: Dashboard
  property_count: 7
  slug: red-hat-enterprise-linux-8-dashboard
- name: DistributionDetails
  property_count: 8
  slug: red-hat-enterprise-linux-8-distribution-details
- name: ExecutiveReport
  property_count: 10
  slug: red-hat-enterprise-linux-8-executive-report
- name: HostAck
  property_count: 8
  slug: red-hat-enterprise-linux-8-host-ack
- name: Host Out
  property_count: 28
  slug: red-hat-enterprise-linux-8-host-out
- name: A Host Inventory query result
  property_count: 5
  slug: red-hat-enterprise-linux-8-host-query-output
- name: Pathway
  property_count: 17
  slug: red-hat-enterprise-linux-8-pathway
- name: report
  property_count: 14
  slug: red-hat-enterprise-linux-8-report
- name: An Inventory Groups query result in resource-types response format
  property_count: 3
  slug: red-hat-enterprise-linux-8-resource-types-groups-query-output
- name: RuleExport
  property_count: 25
  slug: red-hat-enterprise-linux-8-rule-export
- name: RuleForAccount
  property_count: 26
  slug: red-hat-enterprise-linux-8-rule-for-account
- name: rule_result
  property_count: 13
  slug: red-hat-enterprise-linux-8-rule-result
- name: rule
  property_count: 13
  slug: red-hat-enterprise-linux-8-rule
- name: Account Staleness Out
  property_count: 10
  slug: red-hat-enterprise-linux-8-staleness-output
- name: SystemCvesOut
  property_count: 3
  slug: red-hat-enterprise-linux-8-system-cves-out
- name: SystemListOut
  property_count: 3
  slug: red-hat-enterprise-linux-8-system-list-out
- name: system
  property_count: 14
  slug: red-hat-enterprise-linux-8-system
- name: Tailoring File
  property_count: 1
  slug: red-hat-enterprise-linux-8-tailoring-file-json
- name: test_result
  property_count: 14
  slug: red-hat-enterprise-linux-8-test-result
- name: View Response
  property_count: 11
  slug: red-hat-enterprise-linux-8-view-out
json_structures:
- name: Red Hat Enterprise Linux 8 Cve Structure
  property_count: 0
  slug: red-hat-enterprise-linux-8-cve-structure
- name: Red Hat Enterprise Linux 8 Structure
  property_count: 0
  slug: red-hat-enterprise-linux-8-structure
jsonld:
- class_count: 3
  name: Red Hat Enterprise Linux 8 Context
  property_count: 19
  slug: red-hat-enterprise-linux-8-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server for Red Hat Enterprise Linux
  slug: mcp-server-for-red-hat-enterprise-linux
modified: '2026-11-25'
name: Red Hat Enterprise Linux 8
nav: Providers
network: true
overview: 'Red Hat Enterprise Linux 8 publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 60 APIs, including OVAL API, Accounts Staleness API, Ack API, and 57 more. Tagged areas include Compliance, Enterprise, Linux, Operating System, and Patch Management.


  The Red Hat Enterprise Linux 8 catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Red Hat Enterprise Linux 8''s developer surface includes pricing, getting-started guide, authentication, developer portal, documentation, support, engineering blog, and 50 more developer resources.'
plans:
- name: Red Hat Enterprise Linux 8 Plans Pricing
  plan_count: 6
  slug: red-hat-enterprise-linux-8-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: Red Hat Enterprise Linux 8 Rate Limits
  slug: red-hat-enterprise-linux-8-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Red Hat Enterprise Linux 8 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: red-hat-enterprise-linux-8-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Red Hat Enterprise Linux 8 API Rules
  rule_count: 11
  severity_counts:
    error: 3
    hint: 0
    info: 2
    warn: 6
  slug: red-hat-enterprise-linux-8-rules
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 54.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.65
  coverage:
    artifact_dirs: 34
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 71.4
    developer_ergonomics: 50.0
    discoverability: 83.9
    operational_transparency: 47.6
  previous_composite: 57.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 43.1
      derived: 0
      marker_coverage: 0.0
      total: 58
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/red-hat-enterprise-linux-8/red-hat-enterprise-linux-8-2026-06-20T192718.png
security:
- kind: authentication
  name: Red Hat Enterprise Linux 8 Authentication
  slug: red-hat-enterprise-linux-8-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Red Hat Enterprise Linux 8 Domain Security
  slug: red-hat-enterprise-linux-8-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Red Hat Enterprise Linux 8 Vulnerability Disclosure
  slug: red-hat-enterprise-linux-8-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Red Hat Enterprise Linux 8 Trust Center
  slug: red-hat-enterprise-linux-8-trust-center
  summary_line: ISO 27001, ISO 27018, HIPAA
slug: red-hat-enterprise-linux-8
tags:
- Compliance
- Enterprise
- Linux
- Operating System
- Patch Management
- RHEL
- Red Hat
- Security
- Vulnerability Management
website: https://www.redhat.com/en/technologies/linux-platforms/enterprise-linux
---

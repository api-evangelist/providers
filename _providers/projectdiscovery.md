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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Asset API from ProjectDiscovery — 8 operation(s) for asset.
  name: ProjectDiscovery Asset API
  phrasing_intents:
  - id: patch-v1-asset-enumerate-enumerate_id-config
    intent: Update an asset enumeration's config
    question: How do I change the ports an asset enumeration scans?
  - id: get-v1-asset-enumerate-enumerate_id-history
    intent: Get an asset enumeration's history
    question: What did an asset enumeration find over time?
  - id: get-v1-asset-enumerate-misconfiguration
    intent: List asset enumeration misconfigurations
    question: Which assets had dangling DNS or exposed origin IPs?
  - id: get-v1-asset-policy
    intent: List asset policies
    question: What asset policies are configured on my account?
  - id: post-v1-asset-policy
    intent: Create an asset policy
    question: How do I automatically alert on new assets?
  - id: get-v1-asset-policy-policy_id
    intent: Get an asset policy
    question: What conditions and action does one asset policy have?
  - id: patch-v1-asset-policy-policy_id
    intent: Update an asset policy
    question: How do I add alerting configs to an existing policy?
  - id: delete-v1-asset-policy-policy_id
    intent: Delete an asset policy
    question: How do I stop a policy from taking action on assets?
  phrasing_ops: 11
  slug: projectdiscovery-asset-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The assets API from ProjectDiscovery — 3 operation(s) for assets.
  name: ProjectDiscovery Assets API
  phrasing_intents:
  - id: get-v1-asset-assetId-changelogs
    intent: Get an asset's changelogs
    question: What changed on an asset over time?
  - id: patch-v1-asset-labels
    intent: Update labels across assets
    question: How do I replace labels on several assets at once?
  - id: post-v1-asset-id-labels
    intent: Add labels to an asset
    question: How do I tag a single asset with new labels?
  - id: patch-v1-asset-id-labels
    intent: Modify an asset's labels
    question: How do I change the labels on one asset?
  - id: delete-v1-asset-id-labels
    intent: Remove labels from an asset
    question: How do I remove labels from an asset?
  phrasing_ops: 5
  slug: projectdiscovery-assets-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The chaos API from ProjectDiscovery — 1 operation(s) for chaos.
  name: ProjectDiscovery Chaos API
  phrasing_intents:
  - id: associated-domains
    intent: Find domains related to one
    question: Which domains were acquired by the same company as my domain?
  phrasing_ops: 1
  slug: projectdiscovery-chaos-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The configurations API from ProjectDiscovery — 6 operation(s) for configurations.
  name: ProjectDiscovery Configurations API
  phrasing_intents:
  - id: get-v1-scans-config
    intent: List scan configurations
    question: Which scan configurations have I saved?
  - id: post-v1-scans-config
    intent: Create a scan configuration
    question: How do I save a new scan configuration?
  - id: get-v1-scans-config-config_id
    intent: Get a scan configuration
    question: What does one of my saved scan configs contain?
  - id: patch-v1-scans-config-config_id
    intent: Update a scan configuration
    question: How do I rename an existing scan configuration?
  - id: delete-v1-scans-config-config_id
    intent: Delete a scan configuration
    question: How do I delete a scan configuration?
  - id: get-scans-config-exclude
    intent: List excluded templates and targets
    question: Which templates and targets are excluded from my scans?
  - id: post-scans-config-exclude
    intent: Add excluded templates or targets
    question: How do I exclude a template from my scans?
  - id: delete-scans-config-exclude
    intent: Remove excluded templates or targets
    question: How do I unexclude a template or target?
  phrasing_ops: 13
  slug: projectdiscovery-configurations-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The enumerations API from ProjectDiscovery — 11 operation(s) for enumerations.
  name: ProjectDiscovery Enumerations API
  phrasing_intents:
  - id: get-v1-asset-enumerate
    intent: List asset enumerations
    question: Which asset enumerations have been run in my team?
  - id: post-v1-asset-enumerate
    intent: Start a new asset enumeration
    question: How do I start a new enumeration of a domain?
  - id: delete-v1-asset-enumerates
    intent: Delete several enumerations at once
    question: Can I delete multiple enumerations by their IDs?
  - id: get-v1-asset-enumerate-enumerate_id
    intent: Get one enumeration
    question: What are the settings of a specific enumeration?
  - id: patch-v1-asset-enumerate-enumerate_id
    intent: Rename an enumeration
    question: Can I rename an existing enumeration?
  - id: delete-v1-asset-enumerate-enumerate_id
    intent: Delete one enumeration
    question: How do I delete a single enumeration?
  - id: post-v1-asset-enumerate-enumerate_id-rescan
    intent: Re-run an existing enumeration
    question: Can I re-run an enumeration that already finished?
  - id: get-enumerate-id-export
    intent: Export discovered assets from one enumeration
    question: How do I export the discovered assets from one enumeration?
  phrasing_ops: 18
  slug: projectdiscovery-enumerations-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The export API from ProjectDiscovery — 2 operation(s) for export.
  name: ProjectDiscovery Export API
  phrasing_intents:
  - id: post-v1-scans-results-export
    intent: Export filtered scan results
    question: How do I export the results of a scan?
  - id: post-v1-leaks-export
    intent: Export leaked credentials
    question: How do I export leaked credentials for a domain?
  phrasing_ops: 2
  slug: projectdiscovery-export-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The history API from ProjectDiscovery — 1 operation(s) for history.
  name: ProjectDiscovery History API
  phrasing_intents:
  - id: get-vulns-history
    intent: Get the scan log history of a vulnerability
    question: How do I see the revision history of a vulnerability scan?
  phrasing_ops: 1
  slug: projectdiscovery-history-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The internal API from ProjectDiscovery — 3 operation(s) for internal.
  name: ProjectDiscovery Internal API
  phrasing_intents:
  - id: get-v1-user-team
    intent: Get my team's metadata
    question: What details are stored for my team?
  - id: post-v1-user-team
    intent: Create a new team
    question: How do I create a new team?
  - id: patch-v1-user-team
    intent: Rename an existing team
    question: Can I rename a team I already have?
  - id: delete-v1-user-team
    intent: Delete a team
    question: How do I delete a team?
  - id: get-v1-user-team-member
    intent: List my team's members
    question: Who are the members of my team?
  - id: post-v1-user-team-member
    intent: Invite a new team member
    question: How do I invite someone to my team?
  - id: delete-v1-user-team-member
    intent: Remove a team member
    question: How do I remove a member from my team?
  - id: patch-v1-user-team-member
    intent: Accept a team invite
    question: How do I accept an invitation to join a team?
  phrasing_ops: 11
  slug: projectdiscovery-internal-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Leaks API from ProjectDiscovery — 5 operation(s) for leaks.
  name: ProjectDiscovery Leaks API
  phrasing_intents:
  - id: get-v1-leaks
    intent: List leaked credentials
    question: What personal, employee and customer credentials have been leaked?
  - id: get-v1-leaks-stats-domain
    intent: Get leak stats for a domain
    question: How many employee and customer leaks has a domain had?
  - id: get-v1-leaks-stats-email
    intent: Get public leak stats for an email
    question: Which leaked services and data is attached to an email?
  - id: post-v1-leaks-status
    intent: Mark leaks as fixed or reopened
    question: Can I mark a leaked credential as fixed?
  - id: post-v1-leaks-info
    intent: Get detailed leak information
    question: What details are stored for a leaked credential?
  phrasing_ops: 5
  slug: projectdiscovery-leaks-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The results API from ProjectDiscovery — 4 operation(s) for results.
  name: ProjectDiscovery Results API
  phrasing_intents:
  - id: get-v1-scans-vuln-:vulnId
    intent: Get one scan vulnerability
    question: How do I look up a single vulnerability result by its ID?
  - id: get-v1-scans-vuln-vuln_id-changelogs
    intent: Get changelogs for one vulnerability
    question: How has a specific vulnerability changed over time?
  - id: get-v1-scans-vuln-changelogs
    intent: Get changelogs for all vulnerabilities
    question: Can I see the history of every vulnerability across my scans?
  - id: get-v1-results
    intent: List scan results
    question: What vulnerabilities did my scans find?
  phrasing_ops: 4
  slug: projectdiscovery-results-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The retests API from ProjectDiscovery — 1 operation(s) for retests.
  name: ProjectDiscovery Retests API
  phrasing_intents:
  - id: get-v1-retest-vuln_id
    intent: Get a retest vulnerability
    question: Has the retest for a vulnerability been completed?
  phrasing_ops: 1
  slug: projectdiscovery-retests-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The scan_log API from ProjectDiscovery — 1 operation(s) for scan_log.
  name: ProjectDiscovery Scan Log API
  phrasing_intents:
  - id: get-scans-id-scan-log-export
    intent: Export a scan's log file
    question: How do I download the raw log output of a completed scan?
  phrasing_ops: 1
  slug: projectdiscovery-scan-log-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The scans API from ProjectDiscovery — 17 operation(s) for scans.
  name: ProjectDiscovery Scans API
  phrasing_intents:
  - id: get-v1-scans
    intent: List my vulnerability scans
    question: Which vulnerability scans have I run?
  - id: post-v1-scans
    intent: Trigger a vulnerability scan
    question: How do I start a new vulnerability scan?
  - id: delete-v1-scans
    intent: Delete several scans at once
    question: How do I bulk delete scans by ID?
  - id: get-v1-scans-scan_id
    intent: Get a scan's details
    question: What are the details of one scan?
  - id: delete-v1-scans-scan_id
    intent: Delete a scan
    question: How do I delete a single scan?
  - id: patch-v1-scans-scan_id
    intent: Rename a scan
    question: How do I rename an existing scan?
  - id: post-v1-scans-import
    intent: Import an OSS scan
    question: How do I import an open-source scan into my account?
  - id: post-v1-scans-scan_id-stop
    intent: Stop a running scan
    question: How do I stop a scan that is still running?
  phrasing_ops: 26
  slug: projectdiscovery-scans-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Team API from ProjectDiscovery — 2 operation(s) for team.
  name: ProjectDiscovery Team API
  phrasing_intents:
  - id: get-v1-audit-log
    intent: List team audit log entries
    question: Who changed settings in our team recently?
  - id: get-v1-team-audit-log-search
    intent: Search team audit logs
    question: Can I search team audit logs for a status code or source?
  phrasing_ops: 2
  slug: projectdiscovery-team-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The Template API from ProjectDiscovery — 1 operation(s) for template.
  name: ProjectDiscovery Template API
  phrasing_intents:
  - id: patch-v1-template-share-template_id
    intent: Update a shared template
    question: Can I change who a shared template is shared with?
  - id: delete-v1-template-share-template_id
    intent: Unshare a template
    question: How do I stop sharing a template with users?
  phrasing_ops: 2
  slug: projectdiscovery-template-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The template/v2 API from ProjectDiscovery — 1 operation(s) for template/v2.
  name: ProjectDiscovery Template/v2 API
  phrasing_intents:
  - id: get-v2-template-search
    intent: Search templates
    question: How do I search the template library for a specific template?
  phrasing_ops: 1
  slug: projectdiscovery-template-v2-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  conformant_ops: 0
  description: The templates API from ProjectDiscovery — 9 operation(s) for templates.
  name: ProjectDiscovery Templates API
  phrasing_intents:
  - id: get-v1-template-public
    intent: List public templates
    question: Which public templates are available to share?
  - id: get-v1-early-templates
    intent: List early-access templates
    question: What early-access templates exist for my team?
  - id: get-v1-early-templates-id
    intent: Get an early-access template
    question: Can I read the text of an early-access template?
  - id: get-v1-public-template-data
    intent: Get a public template
    question: Can I fetch the text of a public template?
  - id: get-v1-templates
    intent: List my private templates
    question: Which private templates have I saved?
  - id: post-v1-template
    intent: Create a private template
    question: How do I save a new private template?
  - id: patch-v1-template
    intent: Update a private template
    question: Can I edit an existing private template?
  - id: get-v1-template-t_id
    intent: Get a private template
    question: Can I read the text of a private template by ID?
  phrasing_ops: 13
  slug: projectdiscovery-templates-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The users API from ProjectDiscovery — 2 operation(s) for users.
  name: ProjectDiscovery Users API
  phrasing_intents:
  - id: get-v1-user-apikey
    intent: Get my API key
    question: What is my current ProjectDiscovery API key?
  - id: post-v1-user-apikey
    intent: Create an API key
    question: How do I generate a new API key for my account?
  - id: delete-v1-user-apikey
    intent: Delete my API key
    question: How do I revoke my API key?
  - id: post-v1-user-apikey-rotate
    intent: Rotate my API key
    question: How do I rotate my API key to a new one?
  phrasing_ops: 4
  slug: projectdiscovery-users-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  description: The vuln API from ProjectDiscovery — 1 operation(s) for vuln.
  name: ProjectDiscovery Vuln API
  phrasing_intents:
  - id: get-vulns-history
    intent: Get the vulnerability scan history
    question: How do I see the history of a vulnerability scan?
  phrasing_ops: 1
  slug: projectdiscovery-vuln-api
- baseURL: https://api.projectdiscovery.io
  baseurl_source: declared
  conformant_ops: 0
  description: The Vulnerability API from ProjectDiscovery — 4 operation(s) for vulnerability.
  name: ProjectDiscovery Vulnerability API
  phrasing_intents:
  - id: get-v2-vulnerability-search
    intent: Search vulnerabilities by keyword
    question: How do I search the vulnerability database for a CVE or keyword?
  - id: get-vulnerability-by-id
    intent: Get a vulnerability by ID
    question: What details are available for one vulnerability?
  - id: get-v2-vulnerability-filters
    intent: List filters for vulnerabilities
    question: What filters can I use when searching vulnerabilities?
  - id: get-vulnerability-timeline
    intent: Get a vulnerability's timeline
    question: When was a vulnerability first detected and when did its severity change?
  phrasing_ops: 4
  slug: projectdiscovery-vulnerability-api
artifact_total: 51
collections:
- collection_type: open
  name: PDCP Asset API
  slug: open-projectdiscovery-asset-api
- collection_type: open
  name: PDCP Asset assets API
  slug: open-projectdiscovery-assets-api
- collection_type: open
  name: PDCP Asset chaos API
  slug: open-projectdiscovery-chaos-api
- collection_type: open
  name: PDCP Asset configurations API
  slug: open-projectdiscovery-configurations-api
- collection_type: open
  name: PDCP Asset enumerations API
  slug: open-projectdiscovery-enumerations-api
- collection_type: open
  name: PDCP Asset export API
  slug: open-projectdiscovery-export-api
- collection_type: open
  name: PDCP Asset history API
  slug: open-projectdiscovery-history-api
- collection_type: open
  name: PDCP Asset internal API
  slug: open-projectdiscovery-internal-api
- collection_type: open
  name: PDCP Asset Leaks API
  slug: open-projectdiscovery-leaks-api
- collection_type: open
  name: PDCP Asset results API
  slug: open-projectdiscovery-results-api
- collection_type: open
  name: PDCP Asset retests API
  slug: open-projectdiscovery-retests-api
- collection_type: open
  name: PDCP Asset scan_log API
  slug: open-projectdiscovery-scan-log-api
- collection_type: open
  name: PDCP Asset scans API
  slug: open-projectdiscovery-scans-api
- collection_type: open
  name: PDCP Asset Team API
  slug: open-projectdiscovery-team-api
- collection_type: open
  name: PDCP Asset Template API
  slug: open-projectdiscovery-template-api
- collection_type: open
  name: PDCP Asset template/v2 API
  slug: open-projectdiscovery-template-v2-api
- collection_type: open
  name: PDCP Asset templates API
  slug: open-projectdiscovery-templates-api
- collection_type: open
  name: PDCP Asset users API
  slug: open-projectdiscovery-users-api
- collection_type: open
  name: PDCP Asset vuln API
  slug: open-projectdiscovery-vuln-api
- collection_type: open
  name: PDCP Asset Vulnerability API
  slug: open-projectdiscovery-vulnerability-api
common:
- group: commercial
  href: https://artifacts.apis.io/projectdiscovery/plans/projectdiscovery-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/projectdiscovery-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://projectdiscovery.io/rss.xml
- group: other
  href: https://artifacts.apis.io/projectdiscovery/capabilities/projectdiscovery-capability-edges.yml
  title: ProjectDiscovery Business Capability Map
  type: CapabilityMap
  url: capabilities/projectdiscovery-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/projectdiscovery/overlays/projectdiscovery-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/projectdiscovery-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.projectdiscovery.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.projectdiscovery.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.projectdiscovery.io/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.projectdiscovery.io/cloud/introduction
- group: company
  title: ''
  type: Blog
  url: https://projectdiscovery.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/projectdiscovery
- group: commercial
  title: ''
  type: Pricing
  url: https://projectdiscovery.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloud.projectdiscovery.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://projectdiscovery.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://projectdiscovery.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://projectdiscovery.io/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.projectdiscovery.io
- group: auth
  href: https://artifacts.apis.io/projectdiscovery/authentication/projectdiscovery-authentication.yml
  title: ''
  type: Authentication
  url: authentication/projectdiscovery-authentication.yml
- group: build
  href: https://artifacts.apis.io/projectdiscovery/packages/projectdiscovery-packages.yml
  title: ''
  type: Packages
  url: packages/projectdiscovery-packages.yml
- group: build
  href: https://artifacts.apis.io/projectdiscovery/packages/projectdiscovery-packages.yml
  title: ''
  type: SDKs
  url: packages/projectdiscovery-packages.yml
- group: build
  href: https://artifacts.apis.io/projectdiscovery/cli/projectdiscovery-cli.yml
  title: ''
  type: CLI
  url: cli/projectdiscovery-cli.yml
- group: agent
  href: https://artifacts.apis.io/projectdiscovery/mcp/projectdiscovery-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/projectdiscovery-mcp.yml
- group: agent
  href: https://artifacts.apis.io/projectdiscovery/llms/projectdiscovery-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/projectdiscovery-llms.txt
- group: design
  href: https://artifacts.apis.io/projectdiscovery/conventions/projectdiscovery-conventions.yml
  title: ''
  type: Conventions
  url: conventions/projectdiscovery-conventions.yml
- group: design
  href: https://artifacts.apis.io/projectdiscovery/errors/projectdiscovery-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/projectdiscovery-problem-types.yml
- group: design
  href: https://artifacts.apis.io/projectdiscovery/lifecycle/projectdiscovery-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/projectdiscovery-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/projectdiscovery/data-model/projectdiscovery-data-model.yml
  title: ''
  type: DataModel
  url: data-model/projectdiscovery-data-model.yml
- group: design
  href: https://artifacts.apis.io/projectdiscovery/conformance/projectdiscovery-conformance.yml
  title: ''
  type: Conformance
  url: conformance/projectdiscovery-conformance.yml
- group: auth
  href: https://artifacts.apis.io/projectdiscovery/security/projectdiscovery-trust-center.yml
  title: ''
  type: Compliance
  url: security/projectdiscovery-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/projectdiscovery/security/projectdiscovery-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/projectdiscovery-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/projectdiscovery/security/projectdiscovery-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/projectdiscovery-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/projectdiscovery/security/projectdiscovery-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/projectdiscovery-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/projectdiscovery/security/projectdiscovery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/projectdiscovery-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/projectdiscovery/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://projectdiscovery.io
- group: commercial
  href: https://artifacts.apis.io/projectdiscovery/terms/projectdiscovery-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/projectdiscovery-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/projectdiscovery/privacy/projectdiscovery-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/projectdiscovery-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/projectdiscovery/eligibility/projectdiscovery-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/projectdiscovery-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/projectdiscovery/ai-preferences/projectdiscovery-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/projectdiscovery-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/projectdiscovery/data-license/projectdiscovery-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/projectdiscovery-data-license.yml
created: '2026-07-17'
description: ProjectDiscovery builds the open-source security toolchain trusted across offensive security and attack-surface management -- Nuclei, Subfinder, httpx, Katana, Naabu, dnsx and more -- and the ProjectDiscovery Cloud Platform (PDCP) that operationalizes them for continuous exposure management. Its REST API at api.projectdiscovery.io exposes asset discovery and enumeration, template-driven vulnerability scanning, credential-leak monitoring, scan scheduling, configuration, and template management, authenticated with a single X-API-Key header over HTTPS. Founded by the creators of Nuclei and backed by Accel, ProjectDiscovery serves security teams automating attack-surface discovery and vulnerability detection at scale.
finops:
- has_sources: true
  method: derived
  name: ProjectDiscovery Finops
  primary_unit: seat
  service_category: ''
  slug: projectdiscovery-finops
  template: false
image: https://projectdiscovery.io/images/ProjectDiscovery_share.png
layout: provider
modified: '2026-10-06'
name: ProjectDiscovery
nav: Providers
network: true
overview: 'ProjectDiscovery publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Asset API, Assets API, Chaos API, and 17 more. Tagged areas include Company, Cybersecurity, Security, Vulnerability Scanning, and Attack Surface Management.


  The ProjectDiscovery catalog on APIs.io includes 1 Spectral governance ruleset.


  ProjectDiscovery''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 32 more developer resources.'
plans:
- name: ProjectDiscovery Plans Pricing
  plan_count: 3
  slug: projectdiscovery-plans-pricing
- name: ProjectDiscovery Price Estimates
  plan_count: 0
  slug: projectdiscovery-price-estimates
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: ProjectDiscovery API Rules
  rule_count: 56
  severity_counts:
    error: 39
    hint: 0
    info: 7
    warn: 10
  slug: projectdiscovery-rules
score:
  band: strong
  composite: 66.4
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
    base: 60.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.37
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 62.4
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 66.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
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
screenshot: https://apis.io/screenshots/projectdiscovery/projectdiscovery-2026-08-17T081344.png
security:
- kind: authentication
  name: ProjectDiscovery Authentication
  slug: projectdiscovery-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ProjectDiscovery Domain Security
  slug: projectdiscovery-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ProjectDiscovery Vulnerability Disclosure
  slug: projectdiscovery-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: ProjectDiscovery Trust Center
  slug: projectdiscovery-trust-center
  summary_line: SOC 2 Type 2, EU-US Data Privacy Framework (DPF), UK Extension to EU-US DPF
skill_count: 3
skills:
- name: Check a domain or email for credential leaks
  slug: projectdiscovery-check-credential-leaks
  url: https://artifacts.apis.io/projectdiscovery/skills/projectdiscovery-check-credential-leaks.md
- name: Discover an attack surface via asset enumeration
  slug: projectdiscovery-discover-assets
  url: https://artifacts.apis.io/projectdiscovery/skills/projectdiscovery-discover-assets.md
- name: Run a cloud scan and triage vulnerabilities
  slug: projectdiscovery-run-scan-and-triage
  url: https://artifacts.apis.io/projectdiscovery/skills/projectdiscovery-run-scan-and-triage.md
slug: projectdiscovery
tags:
- Company
- Cybersecurity
- Security
- Vulnerability Scanning
- Attack Surface Management
- Vulnerability Management
- Asset Discovery
- DevSecOps
- Nuclei
website: https://projectdiscovery.io
---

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
  band: agent-aware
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
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 37
  human_in_the_loop: 1
  name: UpGuard Agentic Access
  operation_count: 133
  slug: upguard-agentic-access
  summary_line: 133 operations · 37 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The breaches API from UpGuard — 5 operation(s) for breaches.
  name: UpGuard Breaches API
  phrasing_intents:
  - id: identity_breach
    intent: Get details of an identity breach
    question: How do I see the details of one breached email address?
  - id: breached_identities
    intent: List identities that have been breached
    question: Which of my identities have been exposed in data breaches?
  - id: vip_list
    intent: List VIPs on the account
    question: Who are the VIPs on my account?
  - id: add_vip
    intent: Add a VIP to the account
    question: How do I add a VIP to my account?
  - id: remove_vip
    intent: Remove a VIP from the account
    question: How do I remove a VIP from my account?
  phrasing_ops: 5
  slug: upguard-breaches-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The bulk API from UpGuard — 4 operation(s) for bulk.
  name: UpGuard Bulk API
  phrasing_intents:
  - id: bulk_list_hostnames
    intent: List registered hostnames and their risks
    question: Which hostnames are registered in my UpGuard account and what risks do they carry?
  - id: bulk_register_hostnames
    intent: Register hostnames for bulk scanning
    question: How do I register a batch of hostnames for risk scanning?
  - id: bulk_deregister_hostnames
    intent: Deregister hostnames
    question: How do I stop scanning a batch of hostnames?
  - id: bulk_get_hostnames_stats
    intent: Get bulk hostname statistics
    question: How many hostnames are registered in my bulk account?
  - id: bulk_get_hostname_details
    intent: Get details for one hostname
    question: What risks and vendors are found on a specific hostname?
  - id: bulk_hostname_put_labels
    intent: Assign labels to a hostname
    question: How do I tag a hostname with new labels?
  phrasing_ops: 6
  slug: upguard-bulk-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The dataleaks API from UpGuard — 2 operation(s) for dataleaks.
  name: UpGuard Dataleaks API
  phrasing_intents:
  - id: dataleaks_disclosures
    intent: List data leak disclosures
    question: Which data leak disclosures have been reported in my account?
  - id: dataleaks_disclosures_update_status
    intent: Update a data leak disclosure's status
    question: How do I mark a data leak disclosure as resolved?
  phrasing_ops: 2
  slug: upguard-dataleaks-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The domains API from UpGuard — 3 operation(s) for domains.
  name: UpGuard Domains API
  phrasing_intents:
  - id: domain_details
    intent: Get a domain's details
    question: What risk score and exposure does a domain have?
  - id: domain_update_labels
    intent: Label or relabel a domain
    question: How do I tag a domain with a label?
  - id: domains
    intent: List domains
    question: Which domains are in my account?
  - id: add_custom_domains
    intent: Add custom domains
    question: How do I add my own domains to the account?
  - id: remove_custom_domains
    intent: Remove custom domains
    question: How do I remove domains I no longer own?
  phrasing_ops: 5
  slug: upguard-domains-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The labels API from UpGuard — 1 operation(s) for labels.
  name: UpGuard Labels API
  phrasing_intents:
  - id: labels
    intent: List labels in the account
    question: What labels are registered in my UpGuard account?
  phrasing_ops: 1
  slug: upguard-labels-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The notifications API from UpGuard — 1 operation(s) for notifications.
  name: UpGuard Notifications API
  phrasing_intents:
  - id: get_notifications
    intent: List recent notifications
    question: What notifications have been sent to my organization recently?
  phrasing_ops: 1
  slug: upguard-notifications-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The organisation API from UpGuard — 1 operation(s) for organisation.
  name: UpGuard Organisation API
  phrasing_intents:
  - id: getOrganisationV1
    intent: Get the organisation tied to my API key
    question: Which organisation does my API key belong to?
  phrasing_ops: 1
  slug: upguard-organisation-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The reports API from UpGuard — 3 operation(s) for reports.
  name: UpGuard Reports API
  phrasing_intents:
  - id: custom_reports_list
    intent: List custom report templates
    question: Which custom report templates are defined for my account?
  - id: queue_report
    intent: Queue a report export
    question: How do I export a vendor risk assessment as a PDF?
  - id: report_status
    intent: Check a queued report's status
    question: Has my queued report finished exporting?
  phrasing_ops: 3
  slug: upguard-reports-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The risks API from UpGuard — 13 operation(s) for risks.
  name: UpGuard Risks API
  phrasing_intents:
  - id: available_risks
    intent: List the platform's available risk types
    question: What risk types are available in UpGuard CyberRisk?
  - id: risk
    intent: Get details for one risk type
    question: What does a specific risk type cover?
  - id: available_risks_v2
    intent: Browse the catalog of detectable risk types
    question: Which risk types can UpGuard CyberRisk detect, with their details?
  - id: risks
    intent: List active risks for my account
    question: Which risks have been detected for my account?
  - id: org_risks_diff
    intent: See risk changes for my account over a period
    question: How many risks did my account gain or lose between two dates?
  - id: vendor_risks
    intent: List active risks for a vendor
    question: Which risks have been detected for a particular vendor?
  - id: vendor_risk_overview_params
    intent: Get a vendor risk profile overview
    question: What is the overall cybersecurity risk profile of my vendor portfolio?
  - id: vendor_risks_diff
    intent: See risk changes for a vendor over a period
    question: How many risks did a vendor gain or lose between two dates?
  phrasing_ops: 13
  slug: upguard-risks-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The subsidiaries API from UpGuard — 8 operation(s) for subsidiaries.
  name: UpGuard Subsidiaries API
  phrasing_intents:
  - id: subsidiaries
    intent: List subsidiaries
    question: Which subsidiaries are in my UpGuard account?
  - id: subsidiary_domain_details
    intent: Get details for a domain
    question: What details are stored for a domain like upguard.com?
  - id: subsidiary_domain_update_labels
    intent: Label a domain
    question: How do I tag a domain with labels?
  - id: subsidiary_domains
    intent: List a subsidiary's domains
    question: Which domains belong to a subsidiary?
  - id: subsidiary_ip_details
    intent: Get details for a subsidiary IP address
    question: What does the risk profile look like for one IP address?
  - id: subsidiary_ip_update_labels
    intent: Label a subsidiary IP address
    question: How do I tag an IP address with labels?
  - id: subsidiary_ips
    intent: List a subsidiary's IP addresses
    question: Which IP addresses belong to a subsidiary?
  - id: subsidiary_ranges
    intent: List a subsidiary's IP ranges
    question: Which IP ranges are assigned to a subsidiary?
  phrasing_ops: 8
  slug: upguard-subsidiaries-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The threatmonitoring API from UpGuard — 9 operation(s) for threatmonitoring.
  name: UpGuard Threatmonitoring API
  phrasing_intents:
  - id: threatmonitoring_details
    intent: Get a threat's details
    question: What details are stored for a specific threat?
  - id: threatmonitoring_close_threat
    intent: Close a threat
    question: How do I close a threat as a false positive?
  - id: threatmonitoring_add_comment
    intent: Comment on a threat
    question: Can I add a comment to a threat that is still being investigated?
  - id: threatmonitoring_results_count
    intent: Count Threat Monitoring threats
    question: How many threats does Threat Monitoring find in a given period?
  - id: threatmonitoring_assign_investigator
    intent: Assign an investigator to a threat
    question: How do I assign an investigator to a threat?
  - id: threatmonitoring_results
    intent: List Threat Monitoring threats
    question: What threats has Threat Monitoring found?
  - id: threatmonitoring_remediation
    intent: Request remediation for a threat
    question: How do I ask someone to fix a threat?
  - id: threatmonitoring_remediation_close
    intent: Close a threat's remediation request
    question: How do I mark a threat's remediation request as closed?
  phrasing_ops: 9
  slug: upguard-threatmonitoring-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The trust_exchange API from UpGuard — 15 operation(s) for trust_exchange.
  name: UpGuard Trust Exchange API
  phrasing_intents:
  - id: getContentLibraryDocument
    intent: Get a document from the content library
    question: How do I fetch a specific document from my organization's content library?
  - id: createContentLibraryDocument
    intent: Upload a document to the content library
    question: How do I upload a new SOC 2 report or ISO 27001 certificate to the content library?
  - id: archiveContentLibraryDocument
    intent: Archive or unarchive a content library document
    question: How do I archive a document in the content library so it's no longer visible?
  - id: deleteContentLibraryDocument
    intent: Delete a content library document
    question: How do I permanently delete a document from the content library?
  - id: downloadContentLibraryDocument
    intent: Download a content library document version
    question: How do I download a specific version of a content library document?
  - id: getContentLibraryDocumentHistory
    intent: List changes to a content library document
    question: What changes have been made to a content library document over time?
  - id: listContentLibraryDocuments
    intent: List content library documents
    question: Which documents are in my organization's content library?
  - id: updateContentLibraryDocument
    intent: Update a content library document
    question: How do I change the name or description of a content library document?
  phrasing_ops: 16
  slug: upguard-trust-exchange-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The typosquat API from UpGuard — 2 operation(s) for typosquat.
  name: UpGuard Typosquat API
  phrasing_intents:
  - id: listTyposquatDomains
    intent: List enabled typosquat domains
    question: Which domains have typosquatting enabled?
  - id: typosquat_details
    intent: Get typosquat details for a domain
    question: Is a particular domain being typosquatted?
  phrasing_ops: 2
  slug: upguard-typosquat-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The userrisk API from UpGuard — 15 operation(s) for userrisk.
  name: UpGuard Userrisk API
  phrasing_intents:
  - id: getUserRiskAppCategoriesList
    intent: List app categories
    question: What categories are apps grouped into in User Risk?
  - id: getUserRiskAppsList
    intent: List apps
    question: Which apps are employees using that I should watch out for?
  - id: getUserRiskAppsPermissionsList
    intent: List permissions granted to an app
    question: What permissions has a particular app been granted?
  - id: getUserRiskAppUsersList
    intent: List users of an app
    question: Who uses a given application?
  - id: getUserRiskIdentityBreachesList
    intent: List identity breaches
    question: What identity breaches have affected my organization?
  - id: listIdentityBreachUsers
    intent: List users involved in a breach
    question: Which users were involved in a specific identity breach?
  - id: getUserRiskPermissionsAppsList
    intent: List apps granted a permission
    question: Which apps were granted a particular permission?
  - id: getUserRiskPermissionsList
    intent: List permissions
    question: What permissions exist in my organization's User Risk data?
  phrasing_ops: 15
  slug: upguard-userrisk-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The vendors API from UpGuard — 32 operation(s) for vendors.
  name: UpGuard Vendors API
  phrasing_intents:
  - id: fourth_parties_params
    intent: List fourth-party vendors
    question: Which of my supply chain vendors have a cyber risk score below a threshold?
  - id: onboardingRequestGet
    intent: Get a vendor onboarding request
    question: What vendor data and assessment links are attached to a specific onboarding request?
  - id: onboardingRequestsList
    intent: List vendor onboarding requests
    question: Which vendors have not yet responded to their onboarding questionnaire?
  - id: vendor
    intent: Get a vendor's risk data
    question: What is the cyber risk score of a particular vendor?
  - id: additional_evidence
    intent: Download vendor additional evidence documents
    question: How do I download the evidence documents a vendor uploaded?
  - id: additional_evidences_list
    intent: List a vendor's additional evidence
    question: What evidence documents have been uploaded for a vendor?
  - id: vendor_update_attributes
    intent: Set or update vendor attributes
    question: How do I set attributes on a vendor, like a contact or tier?
  - id: vendor_contact_get
    intent: Get a vendor contact
    question: What are the contact details for a specific vendor contact?
  phrasing_ops: 33
  slug: upguard-vendors-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The vulnerabilities API from UpGuard — 2 operation(s) for vulnerabilities.
  name: UpGuard Vulnerabilities API
  phrasing_intents:
  - id: org_vulnerabilities
    intent: List potential vulnerabilities for my domains and IPs
    question: Which of my domains and IP addresses have potential vulnerabilities?
  - id: vendor_vulnerabilities
    intent: List potential vulnerabilities for a vendor
    question: What potential vulnerabilities have been detected for a vendor?
  phrasing_ops: 2
  slug: upguard-vulnerabilities-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The webhooks API from UpGuard — 3 operation(s) for webhooks.
  name: UpGuard Webhooks API
  phrasing_intents:
  - id: list_webhooks
    intent: List registered webhooks
    question: Which webhooks are registered to receive notifications?
  - id: create_webhook
    intent: Create a webhook for notifications
    question: How do I get notifications sent to my URL when a risk alert happens?
  - id: delete_webhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving notifications?
  - id: webhooks_notification_types
    intent: List webhook notification types
    question: What notification types can I subscribe a webhook to?
  - id: sample_webhook
    intent: Get example webhook payload data
    question: What does a sample webhook payload look like for a notification type?
  phrasing_ops: 5
  slug: upguard-webhooks-api
- baseURL: https://cyber-risk.upguard.com/api/public
  baseurl_source: declared
  description: The ips API from UpGuard — 4 operation(s) for ips.
  name: UpGuard Ips API
  phrasing_intents:
  - id: ip_details
    intent: Get details for an IP address
    question: What details are available for a given IP address?
  - id: ip_update_labels
    intent: Label or relabel an IP
    question: How do I tag an IP address with labels?
  - id: ips
    intent: List IP addresses
    question: Which IP addresses are in my account?
  - id: add_custom_ips
    intent: Add custom IP addresses
    question: How do I add my own IP addresses to UpGuard?
  - id: remove_custom_ips
    intent: Remove custom IP addresses
    question: How do I remove custom IPs I added?
  - id: ranges
    intent: List IP ranges
    question: What IP ranges are in my account?
  phrasing_ops: 6
  slug: upguard-ips-api
artifact_total: 50
asyncapis:
- description: ''
  name: Upguard Webhooks
  slug: upguard-webhooks
collections:
- collection_type: open
  name: UpGuard CyberRisk breaches API
  slug: open-upguard-breaches-api
- collection_type: open
  name: UpGuard CyberRisk breaches bulk API
  slug: open-upguard-bulk-api
- collection_type: open
  name: UpGuard CyberRisk breaches dataleaks API
  slug: open-upguard-dataleaks-api
- collection_type: open
  name: UpGuard CyberRisk breaches domains API
  slug: open-upguard-domains-api
- collection_type: open
  name: UpGuard CyberRisk breaches ips API
  slug: open-upguard-ips-api
- collection_type: open
  name: UpGuard CyberRisk breaches labels API
  slug: open-upguard-labels-api
- collection_type: open
  name: UpGuard CyberRisk breaches notifications API
  slug: open-upguard-notifications-api
- collection_type: open
  name: UpGuard CyberRisk breaches organisation API
  slug: open-upguard-organisation-api
- collection_type: open
  name: UpGuard CyberRisk breaches reports API
  slug: open-upguard-reports-api
- collection_type: open
  name: UpGuard CyberRisk breaches risks API
  slug: open-upguard-risks-api
- collection_type: open
  name: UpGuard CyberRisk breaches subsidiaries API
  slug: open-upguard-subsidiaries-api
- collection_type: open
  name: UpGuard CyberRisk breaches threatmonitoring API
  slug: open-upguard-threatmonitoring-api
- collection_type: open
  name: UpGuard CyberRisk breaches trust_exchange API
  slug: open-upguard-trust-exchange-api
- collection_type: open
  name: UpGuard CyberRisk breaches typosquat API
  slug: open-upguard-typosquat-api
- collection_type: open
  name: UpGuard CyberRisk breaches userrisk API
  slug: open-upguard-userrisk-api
- collection_type: open
  name: UpGuard CyberRisk breaches vendors API
  slug: open-upguard-vendors-api
- collection_type: open
  name: UpGuard CyberRisk breaches vulnerabilities API
  slug: open-upguard-vulnerabilities-api
- collection_type: open
  name: UpGuard CyberRisk breaches webhooks API
  slug: open-upguard-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/upguard/plans/upguard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upguard-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.upguard.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/upguard/capabilities/upguard-capability-edges.yml
  title: UpGuard Business Capability Map
  type: CapabilityMap
  url: capabilities/upguard-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/upguard/overlays/upguard-cyberrisk-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/upguard-cyberrisk-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/upguard/security/upguard-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/upguard-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/upguard/security/upguard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upguard-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/upguard/agentic-access/upguard-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upguard-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/upguard/authentication/upguard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upguard-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.upguard.com
- group: docs
  title: ''
  type: Documentation
  url: https://cyber-risk.upguard.com/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cyber-risk.upguard.com/api/docs
- group: operate
  title: ''
  type: Support
  url: https://help.upguard.com
- group: company
  title: ''
  type: Blog
  url: https://www.upguard.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.upguard.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.upguard.com/demo
- group: start
  title: ''
  type: Login
  url: https://cyber-risk.upguard.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upguard.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upguard.com/company/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ScriptRock
- group: build
  title: ''
  type: Integrations
  url: https://www.upguard.com/integrations
- group: operate
  title: ''
  type: StatusPage
  url: https://status.upguard.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.upguard.com/releases
- group: operate
  href: https://artifacts.apis.io/upguard/changelog/upguard-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/upguard-changelog.yml
- group: agent
  href: https://artifacts.apis.io/upguard/llms/upguard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upguard-llms.txt
- group: agent
  href: https://artifacts.apis.io/upguard/well-known/upguard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upguard-well-known.yml
- group: design
  href: https://artifacts.apis.io/upguard/lifecycle/upguard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/upguard-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/upguard/errors/upguard-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/upguard-problem-types.yml
- group: design
  href: https://artifacts.apis.io/upguard/conventions/upguard-conventions.yml
  title: ''
  type: Conventions
  url: conventions/upguard-conventions.yml
- group: design
  href: https://artifacts.apis.io/upguard/conformance/upguard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upguard-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.upguard.com/security
- group: auth
  title: ''
  type: Security
  url: https://www.upguard.com/security
- group: auth
  href: https://artifacts.apis.io/upguard/security/upguard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/upguard-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/upguard/packages/upguard-packages.yml
  title: ''
  type: Packages
  url: packages/upguard-packages.yml
- group: build
  href: https://artifacts.apis.io/upguard/packages/upguard-packages.yml
  title: ''
  type: SDKs
  url: packages/upguard-packages.yml
- group: agent
  href: https://artifacts.apis.io/upguard/mcp/upguard-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/upguard-mcp.yml
- group: design
  href: https://artifacts.apis.io/upguard/asyncapi/upguard-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/upguard-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/upguard/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/upguard/data-model/upguard-data-model.yml
  title: ''
  type: DataModel
  url: data-model/upguard-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/upguard/terms/upguard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/upguard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/upguard/privacy/upguard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upguard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/upguard/compliance/upguard-compliance.yml
  title: ''
  type: Attestations
  url: compliance/upguard-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/upguard/data-license/upguard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/upguard-data-license.yml
created: '2026-07-17'
description: UpGuard is a cybersecurity platform that helps organizations manage and reduce their cyber risk. Its products cover third-party vendor risk management (Vendor Risk), attack surface management and external threat monitoring (Breach Risk), and AI-powered security questionnaire automation and trust center tooling (Trust Exchange). The UpGuard CyberRisk API exposes the platform programmatically — vendors and security ratings, risks and vulnerabilities, domains and IPs, data leak disclosures, identity breaches, typosquatting, questionnaires, subsidiaries, labels, notifications, and webhooks — authenticated with an API key from CyberRisk account settings.
finops:
- has_sources: true
  method: derived
  name: UpGuard Finops
  primary_unit: subscription
  service_category: ''
  slug: upguard-finops
  template: false
image: https://content.upguard.com/hubfs/open-graph/home.png
layout: provider
modified: '2026-10-06'
name: UpGuard
nav: Providers
network: true
overview: 'UpGuard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Breaches API, Bulk API, Dataleaks API, and 15 more. Tagged areas include Company, Cybersecurity, Third-Party Risk Management, Attack Surface Management, and Vendor Risk.


  The UpGuard catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  UpGuard''s developer surface includes authentication, documentation, API reference, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: UpGuard Plans Pricing
  plan_count: 4
  slug: upguard-plans-pricing
- name: UpGuard Price Estimates
  plan_count: 0
  slug: upguard-price-estimates
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: UpGuard API Rules
  rule_count: 58
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 12
  slug: upguard-rules
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.64
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 56.3
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 60.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/upguard/upguard-2026-08-17T082637.png
security:
- kind: authentication
  name: UpGuard Authentication
  slug: upguard-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: UpGuard Domain Security
  slug: upguard-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: UpGuard Vulnerability Disclosure
  slug: upguard-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: UpGuard Trust Center
  slug: upguard-trust-center
  summary_line: SOC 2 Type II
skill_count: 4
skills:
- name: Monitor a vendor and review its risks
  slug: upguard-monitor-a-vendor
  url: https://artifacts.apis.io/upguard/skills/upguard-monitor-a-vendor.md
- name: Send and read a vendor security questionnaire
  slug: upguard-send-vendor-questionnaire
  url: https://artifacts.apis.io/upguard/skills/upguard-send-vendor-questionnaire.md
- name: Watch your own attack surface
  slug: upguard-watch-attack-surface
  url: https://artifacts.apis.io/upguard/skills/upguard-watch-attack-surface.md
- name: Wire platform notifications to a webhook
  slug: upguard-wire-webhooks
  url: https://artifacts.apis.io/upguard/skills/upguard-wire-webhooks.md
slug: upguard
tags:
- Company
- Cybersecurity
- Third-Party Risk Management
- Attack Surface Management
- Vendor Risk
- Security Ratings
- Data Leaks
- Threat Intelligence
- Risk Management
website: https://www.upguard.com
---

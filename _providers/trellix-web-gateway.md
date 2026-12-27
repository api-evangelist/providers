---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: Trellix Web Gateway Agentic Access
  operation_count: 63
  slug: trellix-web-gateway-agentic-access
  summary_line: 63 operations · 27 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: Anti-malware scanning configuration
  name: Trellix Web Gateway Anti-Malware API
  phrasing_intents:
  - id: listAntiMalwareEngines
    intent: List anti-malware scanning engines
    question: Which anti-malware engines are configured on the web gateway?
  - id: getAntiMalwareSettings
    intent: Get anti-malware scanning settings
    question: What anti-malware settings are currently configured?
  - id: updateAntiMalwareSettings
    intent: Update anti-malware scanning settings
    question: How do I turn malware scanning on or off?
  phrasing_ops: 3
  slug: trellix-web-gateway-anti-malware-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: Authentication policy settings
  name: Trellix Web Gateway Authentication API
  phrasing_intents:
  - id: getAuthenticationSettings
    intent: Get the Web Gateway authentication settings
    question: Which authentication methods and directory servers are configured on the Web Gateway?
  - id: updateAuthenticationSettings
    intent: Update the Web Gateway authentication settings
    question: How do I change the primary authentication method on the Web Gateway?
  - id: login
    intent: Log in to the Web Gateway
    question: How do I authenticate as an administrator and get a session cookie?
  - id: logout
    intent: End the Web Gateway session
    question: How do I sign out of the Web Gateway?
  phrasing_ops: 4
  slug: trellix-web-gateway-authentication-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: Configuration management and commit operations
  name: Trellix Web Gateway Configuration API
  phrasing_intents:
  - id: getConfiguration
    intent: Get the running configuration
    question: What does the Web Gateway appliance currently look like in XML?
  - id: commitConfiguration
    intent: Commit pending configuration changes
    question: How do I make my pending changes take effect?
  - id: rollbackConfiguration
    intent: Discard pending configuration changes
    question: Can I throw away all my pending changes and go back to the last committed state?
  - id: createBackup
    intent: Create a configuration backup
    question: Can I back up the current configuration before making changes?
  - id: restoreBackup
    intent: Restore a configuration backup
    question: Can I restore the appliance to a previous configuration?
  phrasing_ops: 5
  slug: trellix-web-gateway-configuration-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: Dashboard data for visualization
  name: Trellix Web Gateway Dashboards API
  phrasing_intents:
  - id: getDashboardOverview
    intent: Get the main reporting dashboard overview
    question: How many threats were detected on the web gateway in the last period?
  phrasing_ops: 1
  slug: trellix-web-gateway-dashboards-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: DLP policy configuration
  name: Trellix Web Gateway Data Loss Prevention API
  phrasing_intents:
  - id: getDlpSettings
    intent: Get the Data Loss Prevention settings
    question: What classifiers and actions are currently enabled for Data Loss Prevention?
  - id: updateDlpSettings
    intent: Update the Data Loss Prevention settings
    question: How do I turn on Data Loss Prevention scanning of file uploads?
  - id: listDlpClassifiers
    intent: List Data Loss Prevention classifiers
    question: Which data classifiers are available for content inspection?
  phrasing_ops: 3
  slug: trellix-web-gateway-data-loss-prevention-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: File upload and download operations
  name: Trellix Web Gateway Files API
  phrasing_intents:
  - id: listFiles
    intent: List files on the appliance
    question: Which rule set exports and configuration files are available on the appliance?
  - id: downloadFile
    intent: Download a file from the appliance
    question: How do I download a rule set export from the appliance?
  - id: uploadFile
    intent: Upload a file to the appliance
    question: How do I upload a rule set import to the appliance?
  - id: deleteFile
    intent: Delete a file from the appliance
    question: How do I remove a stale configuration file from the appliance?
  phrasing_ops: 4
  slug: trellix-web-gateway-files-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: Manage custom lists used in policy rules
  name: Trellix Web Gateway Lists API
  phrasing_intents:
  - id: listCustomLists
    intent: List custom lists
    question: What URL whitelists and blacklists are configured on the appliance?
  - id: getCustomList
    intent: Get a custom list
    question: What entries are in a specific custom list?
  - id: updateCustomList
    intent: Replace a custom list's entries
    question: How do I overwrite all entries in a custom list?
  - id: addListEntry
    intent: Add an entry to a custom list
    question: How do I add a single URL to an existing list?
  - id: deleteListEntry
    intent: Delete an entry from a custom list
    question: How do I remove one entry from a custom list?
  phrasing_ops: 5
  slug: trellix-web-gateway-lists-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: Report generation and retrieval
  name: Trellix Web Gateway Reports API
  phrasing_intents:
  - id: listReports
    intent: List available reports
    question: Which report definitions and generated reports are available?
  - id: generateReport
    intent: Generate a report
    question: How do I generate a report of blocked requests for a time range?
  - id: getReport
    intent: Check a report's status
    question: Has my report finished generating?
  - id: deleteReport
    intent: Delete a generated report
    question: How do I delete a report I no longer need?
  - id: downloadReport
    intent: Download a generated report
    question: How do I download a generated report as CSV?
  phrasing_ops: 5
  slug: trellix-web-gateway-reports-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: Manage individual policy rules within rule sets
  name: Trellix Web Gateway Rules API
  phrasing_intents:
  - id: listRules
    intent: List the rules in a rule set
    question: What rules are in a given rule set?
  - id: createRule
    intent: Add a rule to a rule set
    question: How do I block a category of websites in a rule set?
  - id: getRule
    intent: Get one rule from a rule set
    question: What condition and action does a specific rule have?
  - id: updateRule
    intent: Update a rule in a rule set
    question: How do I change the action of an existing rule?
  - id: deleteRule
    intent: Delete a rule from a rule set
    question: How do I remove a rule from a rule set?
  phrasing_ops: 5
  slug: trellix-web-gateway-rules-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: Security event and threat detection data
  name: Trellix Web Gateway Security Events API
  phrasing_intents:
  - id: getSecurityEvents
    intent: Query security events
    question: Which malware detections and policy violations were logged in a time range?
  - id: getSecurityEvent
    intent: Get a security event
    question: What threat analysis data is attached to one security event?
  phrasing_ops: 2
  slug: trellix-web-gateway-security-events-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: SSL/TLS inspection configuration
  name: Trellix Web Gateway SSL Scanning API
  phrasing_intents:
  - id: getSslSettings
    intent: Get the SSL inspection settings
    question: Is SSL inspection currently enabled on the web gateway?
  - id: updateSslSettings
    intent: Update the SSL inspection settings
    question: How do I turn on SSL inspection for outbound traffic?
  - id: listSslCertificates
    intent: List the SSL inspection certificates
    question: Which SSL certificates are installed for SSL inspection?
  - id: uploadSslCertificate
    intent: Upload an SSL certificate for inspection
    question: How do I upload a new certificate for SSL inspection?
  phrasing_ops: 4
  slug: trellix-web-gateway-ssl-scanning-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: Aggregated traffic and security statistics
  name: Trellix Web Gateway Statistics API
  phrasing_intents:
  - id: getTrafficStatistics
    intent: Get aggregated traffic statistics
    question: How many requests went through the web gateway last week?
  - id: getThreatStatistics
    intent: Get aggregated threat statistics
    question: How many malware detections and blocked URLs did the gateway log?
  - id: getTopUrls
    intent: Find the most visited URLs
    question: Which URLs were visited most this month?
  - id: getTopCategories
    intent: Find the most accessed URL categories
    question: Which website categories were accessed most in a period?
  phrasing_ops: 4
  slug: trellix-web-gateway-statistics-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: System information and appliance management
  name: Trellix Web Gateway System API
  phrasing_intents:
  - id: getSystemInfo
    intent: Get Web Gateway system information
    question: Which version of Web Gateway is this appliance running?
  - id: listAppliances
    intent: List managed Web Gateway appliances
    question: Which Web Gateway appliances are in my management cluster?
  - id: getAppliance
    intent: Get details of one managed appliance
    question: What are the details of a specific managed appliance?
  phrasing_ops: 3
  slug: trellix-web-gateway-system-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: Web traffic log access and search
  name: Trellix Web Gateway Traffic Logs API
  phrasing_intents:
  - id: getTrafficLogs
    intent: Query web traffic access logs
    question: Which URLs did a user request through the web gateway yesterday?
  - id: getTrafficLogEntry
    intent: Get one traffic log entry
    question: What happened in a specific web traffic log entry?
  phrasing_ops: 2
  slug: trellix-web-gateway-traffic-logs-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: Log access and diagnostic operations
  name: Trellix Web Gateway Troubleshooting API
  phrasing_intents:
  - id: getLogs
    intent: Retrieve system and audit logs
    question: Where can I pull system logs from the Web Gateway for troubleshooting?
  - id: getFeedbackFiles
    intent: List diagnostic feedback files
    question: Which feedback and diagnostic files are available on the appliance?
  phrasing_ops: 2
  slug: trellix-web-gateway-troubleshooting-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: URL categorization and filtering settings
  name: Trellix Web Gateway URL Filtering API
  phrasing_intents:
  - id: listUrlCategories
    intent: List URL categories for filtering
    question: What URL categories can I block or allow in web filtering?
  - id: lookupUrl
    intent: Look up a URL's category and reputation
    question: Is a given URL blocked by my web filtering policy?
  - id: getUrlFilterSettings
    intent: Get the current URL filtering settings
    question: Which URL categories are currently blocked by my filtering settings?
  - id: updateUrlFilterSettings
    intent: Update URL filtering settings
    question: How do I block uncategorized URLs or allow exceptions in filtering?
  phrasing_ops: 4
  slug: trellix-web-gateway-url-filtering-api
- baseURL: https://<mwg-server>:<port>/Konfigurator/REST
  baseurl_source: declared
  description: Manage policy rule sets
  name: Trellix Web Gateway Rulesets API
  phrasing_intents:
  - id: listRuleSets
    intent: List web filtering rule sets
    question: Which rule sets are configured on my web gateway?
  - id: createRuleSet
    intent: Create a web filtering rule set
    question: How do I create a new rule set for URL filtering?
  - id: getRuleSet
    intent: Get a web filtering rule set
    question: What rules and conditions are in a specific rule set?
  - id: updateRuleSet
    intent: Update a web filtering rule set
    question: How do I change the order of a rule set?
  - id: deleteRuleSet
    intent: Delete a web filtering rule set
    question: How do I remove a rule set and its rules?
  - id: enableRuleSet
    intent: Enable a web filtering rule set
    question: How do I turn on a disabled rule set?
  - id: disableRuleSet
    intent: Disable a web filtering rule set
    question: How do I turn off a rule set without deleting it?
  phrasing_ops: 7
  slug: trellix-web-gateway-rulesets-api
artifact_total: 67
collections:
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware API
  slug: postman-trellix-web-gateway-anti-malware-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware Authentication API
  slug: postman-trellix-web-gateway-authentication-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware Configuration API
  slug: postman-trellix-web-gateway-configuration-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware Dashboards API
  slug: postman-trellix-web-gateway-dashboards-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware Data Loss Prevention API
  slug: postman-trellix-web-gateway-data-loss-prevention-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware Files API
  slug: postman-trellix-web-gateway-files-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware Lists API
  slug: postman-trellix-web-gateway-lists-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware Reports API
  slug: postman-trellix-web-gateway-reports-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware Rule Sets API
  slug: postman-trellix-web-gateway-rule-sets-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware Rules API
  slug: postman-trellix-web-gateway-rules-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware Security Events API
  slug: postman-trellix-web-gateway-security-events-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware SSL Scanning API
  slug: postman-trellix-web-gateway-ssl-scanning-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware Statistics API
  slug: postman-trellix-web-gateway-statistics-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware System API
  slug: postman-trellix-web-gateway-system-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware Traffic Logs API
  slug: postman-trellix-web-gateway-traffic-logs-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware Troubleshooting API
  slug: postman-trellix-web-gateway-troubleshooting-api
- collection_type: postman
  name: Trellix Web Gateway Policy Anti-Malware URL Filtering API
  slug: postman-trellix-web-gateway-url-filtering-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware API
  slug: open-trellix-web-gateway-anti-malware-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware Authentication API
  slug: open-trellix-web-gateway-authentication-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware Configuration API
  slug: open-trellix-web-gateway-configuration-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware Dashboards API
  slug: open-trellix-web-gateway-dashboards-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware Data Loss Prevention API
  slug: open-trellix-web-gateway-data-loss-prevention-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware Files API
  slug: open-trellix-web-gateway-files-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware Lists API
  slug: open-trellix-web-gateway-lists-api
- collection_type: open
  name: Trellix Web Gateway Policy API
  slug: open-trellix-web-gateway-policy
- collection_type: open
  name: Trellix Web Gateway Reporting API
  slug: open-trellix-web-gateway-reporting
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware Reports API
  slug: open-trellix-web-gateway-reports-api
- collection_type: open
  name: Trellix Web Gateway REST API
  slug: open-trellix-web-gateway-rest
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware Rule Sets API
  slug: open-trellix-web-gateway-rule-sets-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware Rules API
  slug: open-trellix-web-gateway-rules-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware Security Events API
  slug: open-trellix-web-gateway-security-events-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware SSL Scanning API
  slug: open-trellix-web-gateway-ssl-scanning-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware Statistics API
  slug: open-trellix-web-gateway-statistics-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware System API
  slug: open-trellix-web-gateway-system-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware Traffic Logs API
  slug: open-trellix-web-gateway-traffic-logs-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware Troubleshooting API
  slug: open-trellix-web-gateway-troubleshooting-api
- collection_type: open
  name: Trellix Web Gateway Policy Anti-Malware URL Filtering API
  slug: open-trellix-web-gateway-url-filtering-api
common:
- group: commercial
  href: https://artifacts.apis.io/trellix-web-gateway/plans/trellix-web-gateway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trellix-web-gateway-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trellix-web-gateway/rate-limits/trellix-web-gateway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trellix-web-gateway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trellix-web-gateway/finops/trellix-web-gateway-finops.yml
  title: ''
  type: FinOps
  url: finops/trellix-web-gateway-finops.yml
- group: other
  href: https://artifacts.apis.io/trellix-web-gateway/capabilities/trellix-web-gateway-capability-edges.yml
  title: Trellix Web Gateway Business Capability Map
  type: CapabilityMap
  url: capabilities/trellix-web-gateway-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://trellix.com
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/trellix-web-gateway/overview
- group: agent
  href: https://artifacts.apis.io/trellix-web-gateway/agentic-access/trellix-web-gateway-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trellix-web-gateway-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trellix-web-gateway/security/trellix-web-gateway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trellix-web-gateway-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trellix-web-gateway/authentication/trellix-web-gateway-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trellix-web-gateway-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trellixsecurity
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trellix.com/bundle/web-gateway-getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.trellix.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.trellix.com/bundle/web-gateway-release-notes
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trellix.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trellix.com/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trellix.com/privacy/
- group: start
  title: ''
  type: Portal
  url: https://www.trellix.com/login/
- group: build
  title: ''
  type: SDKs
  url: https://github.com/trellix-enterprise/mwg-sdk
- group: design
  href: https://artifacts.apis.io/trellix-web-gateway/json-ld/trellix-web-gateway-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trellix-web-gateway-context.jsonld
- group: docs
  href: https://artifacts.apis.io/trellix-web-gateway/json-schema/trellix-web-gateway-security-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/trellix-web-gateway-security-event-schema.json
- group: docs
  href: https://artifacts.apis.io/trellix-web-gateway/json-schema/trellix-web-gateway-rule-set-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/trellix-web-gateway-rule-set-schema.json
- group: design
  href: https://artifacts.apis.io/trellix-web-gateway/json-structure/trellix-web-gateway-security-event-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/trellix-web-gateway-security-event-structure.json
- group: design
  href: https://artifacts.apis.io/trellix-web-gateway/rules/trellix-web-gateway-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/trellix-web-gateway-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/trellix-web-gateway/vocabulary/trellix-web-gateway-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trellix-web-gateway-vocabulary.yml
created: '2024'
description: Trellix Web Gateway (formerly McAfee Web Gateway) provides advanced threat protection and secure web access for enterprises. It offers URL filtering, malware detection, data loss prevention, SSL inspection, and cloud security capabilities through a comprehensive web security platform with REST APIs for appliance management, policy configuration, and security reporting.
examples:
- key_count: 2
  name: Trellix Web Gateway Get Security Events Example
  slug: trellix-web-gateway-get-security-events-example
finops:
- has_sources: true
  method: generated
  name: Trellix Web Gateway Finops
  primary_unit: ''
  service_category: Cybersecurity
  slug: trellix-web-gateway-finops
  template: false
image: https://www.trellix.com/assets/images/trellix-logo.png
json_schemas:
- name: Trellix Web Gateway Rule Set
  property_count: 8
  slug: trellix-web-gateway-rule-set
- name: Trellix Web Gateway Security Event
  property_count: 11
  slug: trellix-web-gateway-security-event
json_structures:
- name: Trellix Web Gateway Security Event Structure
  property_count: 0
  slug: trellix-web-gateway-security-event-structure
jsonld:
- class_count: 0
  name: Trellix Web Gateway Context
  property_count: 9
  slug: trellix-web-gateway-context
layout: provider
modified: '2026-09-16'
name: Trellix Web Gateway
nav: Providers
network: true
overview: 'Trellix Web Gateway publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Anti-Malware API, Authentication API, Configuration API, and 14 more. Tagged areas include Cybersecurity, Data Loss Prevention, Enterprise Security, Malware Protection, and Network Security.


  The Trellix Web Gateway catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Trellix Web Gateway''s developer surface includes authentication, getting-started guide, changelog, developer portal, and 20 more developer resources.'
plans:
- name: Trellix Web Gateway Plans Pricing
  plan_count: 1
  slug: trellix-web-gateway-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Trellix Web Gateway Rate Limits
  slug: trellix-web-gateway-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Trellix Web Gateway — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: trellix-web-gateway-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Trellix Web Gateway API Rules
  rule_count: 19
  severity_counts:
    error: 3
    hint: 0
    info: 4
    warn: 12
  slug: trellix-web-gateway-spectral-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.45
  coverage:
    artifact_dirs: 23
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 27.3
    contract_quality: 63.5
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 36.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 17
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trellix-web-gateway/trellix-web-gateway-2026-06-20T195750.png
security:
- kind: authentication
  name: Trellix Web Gateway Authentication
  slug: trellix-web-gateway-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Trellix Web Gateway Domain Security
  slug: trellix-web-gateway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trellix-web-gateway
tags:
- Cybersecurity
- Data Loss Prevention
- Enterprise Security
- Malware Protection
- Network Security
- SSL Inspection
- Threat Protection
- URL Filtering
- Web Gateway
website: https://trellix.com
---

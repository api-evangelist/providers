---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
api_count: 7
apis:
- baseURL: https://api.cybelangel.com
  baseurl_source: contract
  description: Manipulate ADM inventory assets and threats.
  name: CybelAngel ADM Inventory API
  phrasing_intents:
  - id: get-inventory-assets
    intent: List all inventory assets
    question: What assets does Asset Discovery and Monitoring know about?
  - id: get-inventory-assets-hostnames
    intent: List hostnames for IP assets
    question: Which hostnames resolve to a given IP asset?
  - id: get-inventory-threats-with-asset-info
    intent: List threats on inventory assets
    question: What threats are recorded against my inventory assets?
  - id: put-inventory-assets-status
    intent: Update inventory asset status
    question: How do I mark several inventory assets as ignored?
  - id: put-inventory-assets-threats-status
    intent: Update inventory threat status
    question: How do I mark a threat on an asset as resolved?
  - id: get-organization-inventory-assets
    intent: List an organization's inventory assets
    question: What assets does a client organization have in its inventory?
  - id: get-organization-inventory-assets-hostnames
    intent: List an organization's IP hostnames
    question: Which hostnames are mapped to a client organization's IP assets?
  - id: get-organization-inventory-threats-with-asset-info
    intent: List an organization's asset threats
    question: What threats are recorded against a client organization's assets?
  phrasing_ops: 10
  slug: cybelangel-adm-inventory-api
- baseURL: https://api.cybelangel.com
  baseurl_source: contract
  description: Alerts
  name: CybelAngel Alerts API
  phrasing_intents:
  - id: alerts_search_alerts_alerts_get
    intent: Search alerts
    question: Which data breaches or credential leaks did my organization get alerted about?
  - id: alerts_search_an_alert_alerts__alert_id__get
    intent: Get an alert
    question: What does a single alert contain?
  - id: alerts_patch_an_alert_alerts__alert_id__customer_patch
    intent: Assess an alert
    question: How do I mark an alert as a real threat?
  - id: alerts_get_alert_credentials_deprecated_alerts__alert_id__credentials_get
    intent: Get leak credentials (deprecated)
    question: Can I still use the deprecated leak credentials endpoint?
  - id: alerts_get_alert_credentials_alerts__alert_id__leak_credentials_get
    intent: Get leak credentials
    question: What credentials were leaked in a data breach alert?
  - id: alerts_get_codeshare_findings_alerts__alert_id__codeshare_findings_get
    intent: Get code snippets from a codeshare alert
    question: Where are the sensitive code snippets in a codeshare alert?
  - id: alerts_get_alert_dns_screenshot_alerts__alert_id__dns_screenshot_get
    intent: Get a website screenshot from a DNS alert
    question: Can I see the website screenshot from a DNS alert?
  - id: alerts_get_leak_credentials_leak_credentials_get
    intent: List collected leak credentials
    question: What credential leaks have we collected?
  phrasing_ops: 8
  slug: cybelangel-alerts-api
- baseURL: https://platform.cybelangel.com/api
  baseurl_source: declared
  description: Accessing the application assets
  name: CybelAngel Asset API
  phrasing_intents:
  - id: get-report-asset
    intent: Download a report attachment
    question: How do I download a screenshot or attachment from a report?
  phrasing_ops: 1
  slug: cybelangel-asset-api
- baseURL: https://api.cybelangel.com
  baseurl_source: contract
  description: Audit Logs Public API
  name: CybelAngel audit logs API
  phrasing_intents:
  - id: audit_logs_search_audit_logs__organization_id__audit_logs_get
    intent: Search an organization's audit logs
    question: Who changed a user's role in my organization?
  phrasing_ops: 1
  slug: cybelangel-audit-logs-api
- baseURL: https://platform.cybelangel.com/api
  baseurl_source: declared
  description: Credentials incident reports and credentials
  name: CybelAngel Credential watchlist API
  phrasing_intents:
  - id: get-reports-credentials-count
    intent: Count credentials reports
    question: How many credentials reports exist for a given email?
  - id: get-credential-watchlist
    intent: List monitored credentials
    question: Which credentials are currently monitored for a user?
  - id: get-volume-of-credentials
    intent: Count monitored credentials
    question: How many credentials are monitored for a user?
  - id: get-export-credential-watchlist
    intent: Export the credential watchlist
    question: Can I download the credential watchlist as a CSV?
  - id: update-status-of-credential
    intent: Update credential watchlist status
    question: How do I mark credentials as resolved?
  phrasing_ops: 5
  slug: cybelangel-credential-watchlist-api
- baseURL: https://platform.cybelangel.com/api
  baseurl_source: declared
  description: Domain Protection
  name: CybelAngel Domain watchlist API
  phrasing_intents:
  - id: get-domain-watchlist
    intent: List monitored domains
    question: Which domains are on my domain watchlist?
  phrasing_ops: 1
  slug: cybelangel-domain-watchlist-api
- baseURL: https://platform.cybelangel.com/api
  baseurl_source: declared
  description: Manipulate incident reports.
  name: CybelAngel Incident reports API
  phrasing_intents:
  - id: get-v2-reports
    intent: List incident reports between two dates
    question: Which dark web and data breach incident reports were sent between two dates?
  - id: get-v2-reports-by-id
    intent: Get an incident report by ID
    question: How do I fetch one incident report by its ID?
  - id: get-mirror-by-report-id
    intent: Get mirror details of a report
    question: Where can I see the Russian Market and Access to Cache mirror details for a report?
  - id: get-mirror-csv-by-report-id
    intent: Download mirror details as CSV
    question: Can I get the mirror files for a report as a CSV?
  - id: get-mirror-archive-by-report-id
    intent: Download the mirror archive of a report
    question: Can I download all mirror files for a report as an archive?
  - id: update-report-status-by-report-id
    intent: Update one report's status
    question: How do I change the status of a single incident report?
  - id: update-multiple-reports-statuses
    intent: Update statuses of several reports at once
    question: Can I update the status of many reports in one request?
  - id: get-report-comments
    intent: List comments on a report
    question: What comments have been left on an incident report?
  phrasing_ops: 12
  slug: cybelangel-incident-reports-api
- baseURL: https://api.cybelangel.com
  baseurl_source: contract
  description: Manipulate keywords.
  name: CybelAngel Keywords API
  phrasing_intents:
  - id: get-keywords
    intent: List my organization's keywords
    question: Which keywords are in my organization?
  - id: create-keywords
    intent: Add keywords to my organization
    question: How do I add keywords to my organization?
  - id: update-keywords
    intent: Update keywords in my organization
    question: Can I edit keywords in my organization?
  - id: update-keywords-status
    intent: Deactivate keywords in my organization
    question: How do I deactivate keywords in my organization?
  - id: get-organization-keywords
    intent: List keywords for a client organization
    question: What keywords does one of my client organizations have?
  - id: create-organization-keywords
    intent: Add keywords to a client organization
    question: How do I add keywords to one of my client organizations?
  - id: delete-organization-keywords
    intent: Delete keywords from a client organization
    question: How do I remove keywords from a client organization?
  - id: update-organization-keywords-status
    intent: Deactivate keywords in a client organization
    question: How do I deactivate keywords in a client organization?
  phrasing_ops: 8
  slug: cybelangel-keywords-api
- baseURL: https://platform.cybelangel.com/api
  baseurl_source: declared
  description: The Reports API from CybelAngel — 1 operation(s) for reports.
  name: CybelAngel Reports API
  phrasing_intents:
  - id: getReportPermissions
    intent: List my report permissions
    question: Which report permissions do I have?
  phrasing_ops: 1
  slug: cybelangel-reports-api
- baseURL: https://platform.cybelangel.com/api
  baseurl_source: declared
  description: Statistics on the reports, keywords, etc.
  name: CybelAngel Stats API
  phrasing_intents:
  - id: get-v2-stats-reports
    intent: Get the volume of reports received
    question: How many reports has CybelAngel received over a given period?
  phrasing_ops: 1
  slug: cybelangel-stats-api
- baseURL: https://api.cybelangel.com
  baseurl_source: contract
  description: Alerts - Stix
  name: CybelAngel Stix API
  phrasing_intents:
  - id: stix_search_stix_alerts_stix_alerts_get
    intent: Search STIX 2.1 alerts
    question: How do I get STIX 2.1 bundles of alerts from a stream?
  phrasing_ops: 1
  slug: cybelangel-stix-api
- baseURL: https://api.cybelangel.com
  baseurl_source: contract
  description: Fetch threat intelligence data from the CybelAngel platform.
  name: CybelAngel Threat Intelligence API
  phrasing_intents:
  - id: get-threat-intelligence-claimed-attacks
    intent: List claimed attacks
    question: Which threat actors have claimed attacks against my industry?
  phrasing_ops: 1
  slug: cybelangel-threat-intelligence-api
- baseURL: https://api.cybelangel.com
  baseurl_source: contract
  description: List workspaces.
  name: CybelAngel Workspaces API
  phrasing_intents:
  - id: get-workspaces
    intent: List workspaces in my organization
    question: Which workspaces exist in my organization?
  - id: get-organization-workspaces
    intent: List workspaces for one organization
    question: What workspaces belong to a specific organization?
  phrasing_ops: 2
  slug: cybelangel-workspaces-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/cybelangel/capabilities/cybelangel-capability-edges.yml
  title: CybelAngel Business Capability Map
  type: CapabilityMap
  url: capabilities/cybelangel-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cybelangel/overlays/cybelangel-platform-reports-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cybelangel-platform-reports-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cybelangel/overlays/cybelangel-alerts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cybelangel-alerts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cybelangel/overlays/cybelangel-adm-inventory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cybelangel-adm-inventory-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cybelangel/overlays/cybelangel-keywords-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cybelangel-keywords-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cybelangel/overlays/cybelangel-threat-intelligence-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cybelangel-threat-intelligence-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cybelangel/overlays/cybelangel-audit-logs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cybelangel-audit-logs-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cybelangel/overlays/cybelangel-partner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cybelangel-partner-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.cybelangel.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cybelangel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cybelangel.com/docs/cybelangel-platform-api/39d4926befc14-what-can-i-do-with-this-api
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cybelangel.com/docs/cybelangel-platform-api/68a341c676710-references
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cybelangel.com/docs/cybelangel-platform-api/05d245301ecc5-get-your-api-credentials
- group: operate
  title: ''
  type: Support
  url: https://cybelangel.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://cybelangel.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://cybelangel.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CybelAngel
- group: operate
  title: ''
  type: ChangeLog
  url: https://cybelangel.com/changelog/
- group: operate
  title: ''
  type: Roadmap
  url: https://cybelangel.com/changelog/
- group: start
  title: ''
  type: SignUp
  url: https://cybelangel.com/request-a-demo/
- group: start
  title: ''
  type: Login
  url: https://platform.cybelangel.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cybelangel.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cybelangel.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://cybelangel.com/solutions/compliance-cybelangel/
- group: auth
  title: ''
  type: Security
  url: https://cybelangel.com/security.txt
- group: auth
  href: https://artifacts.apis.io/cybelangel/well-known/cybelangel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cybelangel-security.txt
- group: agent
  href: https://artifacts.apis.io/cybelangel/well-known/cybelangel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cybelangel-well-known.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://auth.cybelangel.com/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/cybelangel/authentication/cybelangel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cybelangel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cybelangel/scopes/cybelangel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cybelangel-scopes.yml
- group: design
  href: https://artifacts.apis.io/cybelangel/conventions/cybelangel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cybelangel-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cybelangel/rate-limits/cybelangel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cybelangel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cybelangel/plans/cybelangel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cybelangel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cybelangel/lifecycle/cybelangel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cybelangel-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cybelangel/changelog/cybelangel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cybelangel-changelog.yml
- group: design
  href: https://artifacts.apis.io/cybelangel/errors/cybelangel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cybelangel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cybelangel/data-model/cybelangel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cybelangel-data-model.yml
- group: design
  href: https://artifacts.apis.io/cybelangel/conformance/cybelangel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cybelangel-conformance.yml
- group: build
  href: https://artifacts.apis.io/cybelangel/packages/cybelangel-packages.yml
  title: ''
  type: Packages
  url: packages/cybelangel-packages.yml
- group: start
  href: https://artifacts.apis.io/cybelangel/sandbox/cybelangel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cybelangel-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/cybelangel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cybelangel/llms/cybelangel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cybelangel-llms.txt
- group: auth
  href: https://artifacts.apis.io/cybelangel/security/cybelangel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cybelangel-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cybelangel/security/cybelangel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cybelangel-vulnerability-disclosure.yml
- group: build
  title: ''
  type: Integrations
  url: https://developers.cybelangel.com/docs/connectors-apps/141b1fbcacfd2-welcome-to-cybel-angel-connect-docs
- group: commercial
  href: https://artifacts.apis.io/cybelangel/terms/cybelangel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cybelangel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cybelangel/privacy/cybelangel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cybelangel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cybelangel/compliance/cybelangel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cybelangel-compliance.yml
- group: other
  href: https://artifacts.apis.io/cybelangel/eligibility/cybelangel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cybelangel-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cybelangel/data-license/cybelangel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cybelangel-data-license.yml
created: '2026-08-17'
description: CybelAngel is a Paris- and Boston-based external risk protection company that scans the public internet, the deep and dark web, connected devices, cloud storage, code-sharing and paste sites for a customer's exposed data and unmanaged assets. Its platform covers external attack surface (ADM) inventory, data-breach prevention, credential intelligence, brand protection and domain/social-media impersonation, cyber threat intelligence, and analyst-led remediation. For developers it publishes seven documented REST APIs on a Stoplight developer portal — Reports (incident reports, credential and domain watchlists, assets, remediation requests), Alerts in Feed (real-time alerts, also served in OASIS STIX format), ADM Inventory, Keywords, Threat Intelligence claimed-attacks, Audit Logs and a Partner API for MSSPs managing client organizations — all authenticated with OAuth 2.0 client-credentials bearer tokens minted by an Auth0 tenant, plus CybelAngel Connect, a no-code automation studio
  for ServiceNow, Jira, Splunk, Slack, Cortex XSOAR, IBM Security SOAR and Azure Sentinel.
finops:
- has_sources: true
  method: derived
  name: CybelAngel Finops
  primary_unit: ''
  service_category: ''
  slug: cybelangel-finops
  template: true
image: https://cybelangel.com/wp-content/uploads/2026/08/langEN-1-90764-1280x460.avif
layout: provider
modified: '2026-08-17'
name: CybelAngel
nav: Providers
network: true
overview: 'CybelAngel publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including ADM Inventory API, Alerts API, Asset API, and 10 more. Tagged areas include Company, Cybersecurity, Threat Intelligence, External Attack Surface Management, and Data Breach Prevention.


  The CybelAngel catalog on APIs.io includes 1 Spectral governance ruleset.


  CybelAngel''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, signup flow, and 43 more developer resources.'
plans:
- name: CybelAngel Plans Pricing
  plan_count: 0
  slug: cybelangel-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 4
  name: CybelAngel Rate Limits
  slug: cybelangel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: CybelAngel API Rules
  rule_count: 74
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 16
  slug: cybelangel-rules
scopes:
- name: CybelAngel Scopes
  scope_count: 10
  slug: cybelangel-scopes
  summary_line: 10 scopes · clientCredentials
score:
  band: strong
  composite: 64.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 56.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.28
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 31.8
    contract_quality: 62.7
    developer_ergonomics: 61.0
    discoverability: 71.4
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/cybelangel/cybelangel-2026-09-02T145211.png
security:
- kind: authentication
  name: CybelAngel Authentication
  slug: cybelangel-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: CybelAngel Domain Security
  slug: cybelangel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CybelAngel Vulnerability Disclosure
  slug: cybelangel-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 7
skills:
- name: Authenticate to the CybelAngel APIs
  slug: cybelangel-authenticate
  url: https://artifacts.apis.io/cybelangel/skills/cybelangel-authenticate.md
- name: Export CybelAngel audit logs and threat intelligence
  slug: cybelangel-export-audit-logs
  url: https://artifacts.apis.io/cybelangel/skills/cybelangel-export-audit-logs.md
- name: Manage monitored keywords
  slug: cybelangel-manage-keywords
  url: https://artifacts.apis.io/cybelangel/skills/cybelangel-manage-keywords.md
- name: Poll the CybelAngel alert feed into a SIEM
  slug: cybelangel-poll-alert-feed
  url: https://artifacts.apis.io/cybelangel/skills/cybelangel-poll-alert-feed.md
- name: Triage the external attack surface
  slug: cybelangel-triage-attack-surface
  url: https://artifacts.apis.io/cybelangel/skills/cybelangel-triage-attack-surface.md
- name: Triage leaked credentials
  slug: cybelangel-triage-leaked-credentials
  url: https://artifacts.apis.io/cybelangel/skills/cybelangel-triage-leaked-credentials.md
- name: Work CybelAngel incident reports end to end
  slug: cybelangel-work-incident-reports
  url: https://artifacts.apis.io/cybelangel/skills/cybelangel-work-incident-reports.md
slug: cybelangel
tags:
- Company
- Cybersecurity
- Threat Intelligence
- External Attack Surface Management
- Data Breach Prevention
- Credential Intelligence
- Brand Protection
- Dark Web Monitoring
- Digital Risk Protection
- STIX
- Security Alerts
- Asset Inventory
- Audit Logs
website: https://www.cybelangel.com/
---

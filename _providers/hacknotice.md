---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server operated by HackNotice, speaking JSON-RPC 2.0 over Streamable HTTP at https://mcp.hacknotice.com:13330/mcp. It publishes 80 tools across third-party, first-party, '
  name: HackNotice MCP Server
  slug: hacknotice-mcp
- baseURL: https://extensionapi.hacknotice.com
  baseurl_source: declared
  description: Cross-service alert retrieval.
  name: HackNotice Alerts API
  phrasing_intents:
  - id: postReadFirstPartyAlertsPage
    intent: List first-party domain breach alerts
    question: Does my company have any first-party credential alerts on its own domains?
  - id: postReadEndUserAlertsPage
    intent: Read end-user breach alerts
    question: Has a specific email appeared in any credential leaks?
  - id: postReadThirdPartyAlertsPage
    intent: List third-party vendor breach alerts
    question: Which of my third-party vendors have had breaches?
  - id: postSearchResearchPhraseFilenameAlertsPage
    intent: Search dark-web research by phrase and filename
    question: Did a leaked file with a particular name show up on a dark-web site?
  - id: postSearchResearchWordPoolAlertsPage
    intent: Search dark-web research by word pool
    question: Can I search several words together and get research alerts matching enough of them?
  - id: postSearchResearchPhraseAlertsPage
    intent: Search dark-web research by a single phrase
    question: Can I search dark-web research for one specific phrase?
  - id: getListSavedSearchesByProductKey
    intent: List saved research searches
    question: What saved research searches exist for my product line?
  phrasing_ops: 7
  slug: hacknotice-alerts-api
- baseURL: https://extensionapi.hacknotice.com
  baseurl_source: declared
  description: Authentication, leak/leakfile search, customer records, metrics, habits, downloads, utilities and item notes shared by every business account.
  name: HackNotice All Business Accounts API
  phrasing_intents:
  - id: postSignIn
    intent: Sign in to HackNotice
    question: How do I log in to HackNotice with my email and password?
  - id: getSignOut
    intent: Sign out of HackNotice
    question: How do I log out of HackNotice on this device?
  - id: getSignOutAllSessions
    intent: Sign out of all sessions
    question: How do I log out of every device at once?
  - id: post2FaSignIn
    intent: Sign in with 2FA
    question: How do I log in to HackNotice using a Google Authenticator token?
  - id: getReadADocument5
    intent: Read a customer habits document
    question: How do I read the habits document for a customer?
  - id: putUpdateHabits
    intent: Update a customer's habits
    question: How do I update a customer's remediation habits?
  - id: getReadADocument3
    intent: Read a customer document
    question: How do I read a customer document by its ID?
  - id: postUpdateADocument
    intent: Update a customer document
    question: How do I update a customer's contact information?
  phrasing_ops: 36
  slug: hacknotice-all-business-accounts-api
- baseURL: https://extensionapi.hacknotice.com
  baseurl_source: declared
  description: Aggregate/rollup calculation endpoints for breaches, threat actors and per-service alerts.
  name: HackNotice Calc endpoints API
  phrasing_intents:
  - id: postBreachcalcsAggregatedates
    intent: Aggregate breach counts by date
    question: How many credential breaches were reported each day over a date range?
  - id: postBreachcalcsCount
    intent: Count breach landscape records
    question: How many breaches are recorded in the landscape?
  - id: postBreachcalcsListdates
    intent: List breach landscape records by date
    question: What breaches were reported on each day?
  - id: postBreachcalcsPagePagenum
    intent: Page through breach landscape records
    question: Can I page through the breach landscape records?
  - id: getBreachcalcsDocid
    intent: Get one breach landscape record
    question: How do I look up a single breach landscape record?
  - id: postDomainalertcalcsAggregatedates
    intent: Sum first-party credential exposure totals
    question: How many credential dumps and data leaks have been found for my domains?
  - id: postDomainalertcalcsCount
    intent: Count first-party credential exposure records
    question: How many credential exposures have been found for my domains?
  - id: postDomainalertcalcsListdates
    intent: List first-party credential exposure records
    question: What credential exposures have been found for my domains?
  phrasing_ops: 28
  slug: hacknotice-calc-endpoints-api
- baseURL: https://extensionapi.hacknotice.com
  baseurl_source: declared
  description: Endpoints HackNotice groups as deprecated in its published collection (dark hash alerts, Teams accounts).
  name: HackNotice Deprecated API
  phrasing_intents:
  - id: getReadCountForAlerts3
    intent: Count dark hash alerts
    question: How many dark web hash alerts have been found?
  - id: postReadCountForTerm
    intent: Count dark hash alerts for a term
    question: How many dark hash alerts contain a specific term?
  - id: getReadCountForANumberOfPreviousDaysOfAlerts2
    intent: Count dark hash alerts from previous days
    question: How many dark hash alerts were found in the last N days?
  - id: getReadAPageOfAlerts2
    intent: Read a page of dark hash alerts
    question: What dark hash alerts are on a given page?
  - id: postAPageOfAlertsWithOptions2
    intent: Read a page of dark hash alerts with options
    question: Can I sort dark hash alerts by published date instead of timestamp?
  - id: postSearchEmailWithinAlerts2
    intent: Search for an email across dark web alerts
    question: Can I find dark web alerts that mention a specific email address?
  - id: getReadADocument11
    intent: Read a dark hash alert document
    question: How do I read the details of one dark hash alert?
  - id: getReadADocument12
    intent: Read an enterprise habits document
    question: How do I read a habits document from an enterprise account?
  phrasing_ops: 11
  slug: hacknotice-deprecated-api
- baseURL: https://extensionapi.hacknotice.com
  baseurl_source: declared
  description: 'First-party domain monitoring: domain watchlists, domain leaks, domain alerts and downloads.'
  name: HackNotice Domain Business Accounts API
  phrasing_intents:
  - id: putFixDomainalertsForAListOfAlertIds
    intent: Mark a list of domain alerts as fixed
    question: How do I mark several domain alerts as fixed at once?
  - id: postReadCountForAnAccount
    intent: Count all domain alerts
    question: How many domain alerts does my account have across all domains?
  - id: getReadPageOfDeletedAlertsForAnAccount
    intent: List deleted domain alerts
    question: Which domain alerts have been deleted on my account?
  - id: getReadAlertsLastDate
    intent: Get the last alert date for my account
    question: When did my account last receive a domain alert?
  - id: getReadPageForAnAccount
    intent: List recent domain alerts
    question: What are the most recent domain alerts across all my domains?
  - id: postSearchHitValue
    intent: Search all domain alerts
    question: Can I search every domain alert for a keyword?
  - id: putUpdateAllAlertsForADomain
    intent: Bulk update domain alerts
    question: How do I bulk mark every alert on a domain as remediated?
  - id: putUpdateAllAlertsForADomainAndAnEmail
    intent: Bulk update a domain alert for one email
    question: Can I bulk update a single email's alerts on a domain?
  phrasing_ops: 34
  slug: hacknotice-domain-business-accounts-api
- baseURL: https://extensionapi.hacknotice.com
  baseurl_source: declared
  description: 'End-user monitoring: end-user watchlists, end-user leaks and end-user alerts.'
  name: HackNotice Enduser Business Accounts API
  phrasing_intents:
  - id: putFixEnduseralertsForAListOfAlertIds
    intent: Mark a list of end-user alerts as fixed
    question: How do I mark several end-user alerts as fixed at once?
  - id: getReadCountForAlerts2
    intent: Count end-user alerts
    question: How many end-user alerts do I have?
  - id: getReadCountForANumberOfPreviousDaysOfAlerts
    intent: Count end-user alerts from recent days
    question: How many end-user alerts came in over the last 30 days?
  - id: getReadAPageOfDeletedAlerts
    intent: Read a page of deleted end-user alerts
    question: Which end-user alerts have been deleted?
  - id: postUpdateEnduseralertsTagsForAnEmail
    intent: Update tags on end-user alerts for an email
    question: How do I tag all end-user alerts for a specific email address?
  - id: getReadLastAlertDate2
    intent: Get the most recent end-user alert date
    question: When was the most recent end-user alert?
  - id: getReadAPageOfAlerts
    intent: Read a page of end-user alerts
    question: What end-user alerts have come in most recently?
  - id: postSearchEmailWithinAlerts
    intent: Search end-user alerts for an email
    question: Which end-user alerts mention a particular email address?
  phrasing_ops: 23
  slug: hacknotice-enduser-business-accounts-api
- baseURL: https://extensionapi.hacknotice.com
  baseurl_source: declared
  description: Threat-research search over terms, filenames and word pools, plus saved searches.
  name: HackNotice Research Service Accounts API
  phrasing_intents:
  - id: postCountSearchFilenameTerm
    intent: Count documents matching a filename term
    question: How many documents contain a given filename term?
  - id: postCountWordPool
    intent: Count documents in a word pool
    question: How many documents are in a word pool?
  - id: postCountSearchTerm
    intent: Count how often a word appears across sources
    question: How many times does a given term appear in credential feeds?
  - id: postSearchFilenameTermAndPage
    intent: Search documents by filename term
    question: Which documents contain a given filename term?
  - id: postSearchWordPoolAndPage
    intent: Search word pools with paged results
    question: Can I search word pools for a keyword within a date range and get results one page at a time?
  - id: postSearchTermAndPage
    intent: Search a term across feeds
    question: Can I search a term across credential feeds page by page?
  - id: getTheCountOfDocuments3
    intent: Count saved research search documents
    question: How many saved research search documents do I have?
  - id: postCreateADoc2
    intent: Save a search as a document
    question: Can I save a search as a document?
  phrasing_ops: 14
  slug: hacknotice-research-service-accounts-api
- baseURL: https://extensionapi.hacknotice.com
  baseurl_source: declared
  description: 'Third-party vendor monitoring: hacks, hack updates, watchlists, alerts and vendor security assessments.'
  name: HackNotice Third Party Accounts API
  phrasing_intents:
  - id: postGetTheCountOfDocuments2
    intent: Count assessment data files
    question: How many assessment data files does my customer have?
  - id: getDownloadADoc2
    intent: Download an assessment data file
    question: How do I download an assessment data file I uploaded?
  - id: postCreateADoc5
    intent: Upload an invited assessment data file
    question: How do I upload a file for an invited user to access in an assessment?
  - id: postGetTheCountOfDocuments
    intent: Count invited assessment data files
    question: How many invited assessment data files does an assessment have?
  - id: getDownloadADoc
    intent: Download an invited assessment data file
    question: Can I download the file attached to an invited assessment?
  - id: postReadAPageOfDocuments3
    intent: List invited assessment data files
    question: How do I page through invited assessment data files for an assessment?
  - id: getReadADoc6
    intent: Get invited assessment data file metadata
    question: How do I read the metadata of an invited assessment data file?
  - id: deleteADoc6
    intent: Delete an invited assessment data file
    question: How do I delete an assessment data file an invited user uploaded?
  phrasing_ops: 93
  slug: hacknotice-third-party-accounts-api
artifact_total: 23
asyncapis:
- description: ''
  name: Hacknotice Webhooks
  slug: hacknotice-webhooks
common:
- group: other
  href: https://artifacts.apis.io/hacknotice/capabilities/hacknotice-capability-edges.yml
  title: HackNotice Business Capability Map
  type: CapabilityMap
  url: capabilities/hacknotice-capability-edges.yml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/HackNotice/n8n-nodes-hacknotice-mcp/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/hacknotice/security/hacknotice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hacknotice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hacknotice.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.hacknotice.com
- group: docs
  title: ''
  type: Documentation
  url: https://hacknotice.zendesk.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.hacknotice.com
- group: start
  title: ''
  type: GettingStarted
  url: https://hacknotice.zendesk.com/hc/en-us/articles/13771563959828-Overview-Getting-Started-for-Sec-Teams
- group: operate
  title: ''
  type: Support
  url: https://hacknotice.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://hacknotice.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://hacknotice.com/category/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://hacknotice.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HackNotice
- group: commercial
  title: ''
  type: Pricing
  url: https://hacknotice.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://hacknotice.com/free-account/
- group: start
  title: ''
  type: Login
  url: https://app.hacknotice.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hacknotice.com/businesstandc/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hacknotice.com/privacy/
- group: build
  title: ''
  type: Postman
  url: https://api-docs.hacknotice.com
- group: docs
  href: https://artifacts.apis.io/hacknotice/openapi/_original/hacknotice-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/hacknotice-openapi.yml
- group: agent
  href: https://artifacts.apis.io/hacknotice/mcp/hacknotice-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hacknotice-mcp.yml
- group: build
  href: https://artifacts.apis.io/hacknotice/mcp/hacknotice-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/hacknotice-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/hacknotice/packages/hacknotice-packages.yml
  title: ''
  type: Packages
  url: packages/hacknotice-packages.yml
- group: build
  href: https://artifacts.apis.io/hacknotice/packages/hacknotice-packages.yml
  title: ''
  type: SDKs
  url: packages/hacknotice-packages.yml
- group: auth
  href: https://artifacts.apis.io/hacknotice/authentication/hacknotice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hacknotice-authentication.yml
- group: operate
  href: https://artifacts.apis.io/hacknotice/rate-limits/hacknotice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hacknotice-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hacknotice/plans/hacknotice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hacknotice-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hacknotice/conventions/hacknotice-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hacknotice-conventions.yml
- group: design
  href: https://artifacts.apis.io/hacknotice/errors/hacknotice-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hacknotice-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hacknotice/lifecycle/hacknotice-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hacknotice-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hacknotice/conformance/hacknotice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hacknotice-conformance.yml
- group: design
  href: https://artifacts.apis.io/hacknotice/data-model/hacknotice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hacknotice-data-model.yml
- group: other
  href: https://artifacts.apis.io/hacknotice/overlays/hacknotice-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hacknotice-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/hacknotice/asyncapi/hacknotice-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/hacknotice-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/hacknotice/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hacknotice/llms/hacknotice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hacknotice-llms.txt
- group: commercial
  href: https://artifacts.apis.io/hacknotice/terms/hacknotice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hacknotice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hacknotice/privacy/hacknotice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hacknotice-privacy-policy.yml
created: '2026-08-22'
description: HackNotice is an external threat-intelligence and cyber-risk platform founded in 2018 and headquartered in Austin, Texas. It continuously collects intelligence from ransomware groups, infostealer malware logs, data breaches, dark-web marketplaces, hacker forums and public disclosures, then matches that intelligence against the domains, employees, customers and vendors an organization asks it to watch. The product is organized around four monitoring services — first-party domain monitoring, third-party vendor risk monitoring, end-user credential monitoring, and threat research and investigations — plus AI-assisted vendor security assessments. HackNotice exposes this surface programmatically through a REST API documented as a public Postman collection at api-docs.hacknotice.com, a remote Model Context Protocol server at mcp.hacknotice.com whose tool catalogue answers anonymously, first-party n8n automation nodes on npm, and webhook, Splunk HEC and SIEM/SOAR alert delivery.
finops:
- has_sources: true
  method: derived
  name: HackNotice Finops
  primary_unit: credits
  service_category: ''
  slug: hacknotice-finops
  template: false
image: https://hacknotice.com/wp-content/uploads/2022/12/favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hacknotice.com:13330 over streamable HTTP requiring an API key; 80 tools listed.
  name: HackNotice MCP Server
  slug: hacknotice
modified: '2026-09-16'
name: HackNotice
nav: Providers
network: true
overview: 'HackNotice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Alerts API, All Business Accounts API, Calc endpoints API, and 6 more. Tagged areas include Company, Security, Threat Intelligence, Cybersecurity, and Dark Web Monitoring.


  The HackNotice catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  HackNotice''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: HackNotice Plans Pricing
  plan_count: 15
  slug: hacknotice-plans-pricing
- name: HackNotice Price Estimates
  plan_count: 0
  slug: hacknotice-price-estimates
random_paper: 9
rate_limits:
- limit_count: 1
  name: HackNotice Rate Limits
  slug: hacknotice-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: HackNotice API Rules
  rule_count: 60
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 9
  slug: hacknotice-rules
score:
  band: developing
  composite: 53.6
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
    base: 53.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.64
  coverage:
    artifact_dirs: 33
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 61.8
    developer_ergonomics: 48.3
    discoverability: 68.3
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 53.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/hacknotice/hacknotice-2026-09-02T145647.png
security:
- kind: authentication
  name: HackNotice Authentication
  slug: hacknotice-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: HackNotice Domain Security
  slug: hacknotice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Authenticate against the HackNotice API
  slug: hacknotice-authenticate-and-call
  url: https://artifacts.apis.io/hacknotice/skills/hacknotice-authenticate-and-call.md
- name: Monitor first-party domains and end-user credentials
  slug: hacknotice-monitor-first-party-and-end-users
  url: https://artifacts.apis.io/hacknotice/skills/hacknotice-monitor-first-party-and-end-users.md
- name: Monitor third-party vendors for breaches
  slug: hacknotice-monitor-third-party-vendors
  url: https://artifacts.apis.io/hacknotice/skills/hacknotice-monitor-third-party-vendors.md
- name: Research breaches, leaks and threat-actor chatter
  slug: hacknotice-research-breaches-and-leaks
  url: https://artifacts.apis.io/hacknotice/skills/hacknotice-research-breaches-and-leaks.md
- name: Run an AI-scored vendor security assessment
  slug: hacknotice-run-vendor-assessment
  url: https://artifacts.apis.io/hacknotice/skills/hacknotice-run-vendor-assessment.md
slug: hacknotice
tags:
- Company
- Security
- Threat Intelligence
- Cybersecurity
- Dark Web Monitoring
- Data Breaches
- Credential Monitoring
- Third-Party Risk Management
- Vulnerability Management
- Ransomware
- Security Assessments
- Alerts
- Monitoring
website: https://hacknotice.com/
---

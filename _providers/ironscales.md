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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: Remote Model Context Protocol server operated by IRONSCALES at mcp.ironscales.com, served over streamable HTTP at /mcp/. Access is OAuth 2.0 protected — an unauthenticated tools/list returns an RFC 67
  name: IRONSCALES MCP Server
  slug: ironscales-mcp-server
- baseURL: https://appapi.ironscales.com/appapi
  baseurl_source: declared
  description: The Authorization API from IRONSCALES — 1 operation(s) for authorization.
  name: IRONSCALES Authorization API
  phrasing_intents:
  - id: getJWTToken
    intent: Get a JWT token for the AppAPI
    question: How do I get a JWT token to call the AppAPI endpoints?
  phrasing_ops: 1
  slug: ironscales-authorization-api
- baseURL: https://appapi.ironscales.com/appapi
  baseurl_source: declared
  description: The Campaigns API from IRONSCALES — 3 operation(s) for campaigns.
  name: IRONSCALES Campaigns API
  phrasing_intents:
  - id: GetCampaignsDetails
    intent: List phishing campaigns
    question: Which phishing campaigns have been run against my company?
  - id: PerformParticipantsAction
    intent: Report or train campaign participants
    question: How do I mark a phishing participant as reported?
  - id: GetCampaignParticipantsDetails
    intent: List participants of a campaign
    question: Who opened or reported a phishing email?
  phrasing_ops: 3
  slug: ironscales-campaigns-api
- baseURL: https://appapi.ironscales.com/appapi
  baseurl_source: declared
  description: The Deepfake API from IRONSCALES — 1 operation(s) for deepfake.
  name: IRONSCALES Deepfake API
  phrasing_intents:
  - id: GetListOfDeepfakeSIEMEvents
    intent: List deepfake lifecycle events
    question: What happened to the suspicious emails flagged as deepfakes?
  phrasing_ops: 1
  slug: ironscales-deepfake-api
- baseURL: https://appapi.ironscales.com/appapi
  baseurl_source: declared
  description: The Emails API from IRONSCALES — 1 operation(s) for emails.
  name: IRONSCALES Emails API
  phrasing_intents:
  - id: ListOfEscalatedEmails
    intent: List escalated emails
    question: Which emails were escalated to the security team?
  phrasing_ops: 1
  slug: ironscales-emails-api
- baseURL: https://appapi.ironscales.com/appapi
  baseurl_source: declared
  description: The Incident API from IRONSCALES — 10 operation(s) for incident.
  name: IRONSCALES Incident API
  phrasing_intents:
  - id: GetAccountTakeoverIncidentDetails
    intent: Get details of an account takeover incident
    question: What happened in a specific account takeover incident?
  - id: CreateAccountTakeoverRemediation
    intent: Mark an account takeover incident and remediate
    question: How do I mark a compromised mailbox as safe?
  - id: ClassifySpecificIncident
    intent: Classify an incident
    question: How do I classify an incident as phishing or spam?
  - id: GetDetailsOfSpecificIncident
    intent: Get details of an incident
    question: What is the classification and state of a specific incident?
  - id: GetListOfIncidents
    intent: List incidents
    question: Which phishing and spam incidents need my attention?
  - id: ReclusterIncident
    intent: Move mitigations back to their original incident
    question: How do I undo an uncluster and put mitigations back?
  - id: GetListOfScanbackIncidents
    intent: List scanback incidents
    question: Which scanback incidents are still open?
  - id: RemediationStatusesStats
    intent: Get remediation status stats
    question: What percentage of incidents were remediated within a date range?
  phrasing_ops: 10
  slug: ironscales-incident-api
- baseURL: https://appapi.ironscales.com/appapi
  baseurl_source: declared
  description: The Mailboxes API from IRONSCALES — 3 operation(s) for mailboxes.
  name: IRONSCALES Mailboxes API
  phrasing_intents:
  - id: GetComplianceReport
    intent: Get a company's mailbox compliance report
    question: How has each mailbox performed against phishing awareness over the last year?
  - id: ListOfACompanyMailboxes
    intent: List a company's mailboxes
    question: Which mailboxes are protected and enabled in a company?
  - id: BulkEditOfACompanyMailboxes
    intent: Bulk edit a company's mailboxes
    question: How do I enable or disable several mailboxes at once?
  - id: GetUserCampaignPerformance
    intent: Get user performance on campaigns
    question: How do I see how users in a country performed on phishing campaigns?
  phrasing_ops: 4
  slug: ironscales-mailboxes-api
- baseURL: https://appapi.ironscales.com/appapi
  baseurl_source: declared
  description: The Mitigation API from IRONSCALES — 8 operation(s) for mitigation.
  name: IRONSCALES Mitigation API
  phrasing_intents:
  - id: GetDetailsOfMitigationsPerMailbox
    intent: Get mitigation activity per mailbox
    question: How many phishing attempts were mitigated per mailbox in the last 30 days?
  - id: GetTheLatestCompanyImpersonationIncidents
    intent: List latest impersonation incidents
    question: What impersonation attempts have been reported recently?
  - id: GetTheLatestCompanyImpersonationPaginatedIncidents
    intent: Paginate impersonation incidents
    question: Can I page through impersonation incidents for a period?
  - id: GetACompanyMitigationDetails
    intent: Get company-wide mitigation details
    question: What is the overall mitigation activity for a company?
  - id: GetACompanyMitigationStatistics
    intent: Get company mitigation statistics
    question: How many phishing incidents has a company mitigated overall?
  - id: GetEmailsStats
    intent: Get email phishing statistics
    question: How many phishing emails were sent to a company's users over a date range?
  - id: MostTargetedDepartments
    intent: Find most targeted departments
    question: Which departments received the most phishing attempts?
  - id: MostTargetedEmployees
    intent: Find most targeted employees
    question: Who are the most targeted employees in a company?
  phrasing_ops: 9
  slug: ironscales-mitigation-api
- baseURL: https://appapi.ironscales.com/appapi
  baseurl_source: declared
  description: The SAT API from IRONSCALES — 15 operation(s) for sat.
  name: IRONSCALES SAT API
  phrasing_intents:
  - id: GetCampaignsList
    intent: List security awareness campaigns
    question: Which phishing and training campaigns exist in my company?
  - id: CreateDraftCampaign
    intent: Create a draft security awareness campaign
    question: How do I create a new phishing training campaign that starts later?
  - id: GetCampaignsLookup
    intent: Look up campaign IDs by name
    question: What campaign IDs match a name I'm thinking of?
  - id: GetCampaignDetails
    intent: Get a campaign's details
    question: What are the settings of a specific campaign?
  - id: DeleteCampaign
    intent: Delete a campaign
    question: How do I delete a campaign I no longer need?
  - id: ApproveCampaign
    intent: Approve a draft campaign
    question: How do I approve a draft campaign so it can run?
  - id: StopCampaign
    intent: Stop an active campaign
    question: How do I stop a phishing campaign that is still running?
  - id: GetCallForActionPages
    intent: List call for action pages
    question: Which call for action pages are available for my campaigns?
  phrasing_ops: 18
  slug: ironscales-sat-api
- baseURL: https://appapi.ironscales.com/appapi
  baseurl_source: declared
  description: The Settings API from IRONSCALES — 4 operation(s) for settings.
  name: IRONSCALES Settings API
  phrasing_intents:
  - id: GetAccountTakeoverSensitivitySettings
    intent: Get account takeover sensitivity settings
    question: What account takeover sensitivity level is my company set to?
  - id: UpdateAccountTakeoverSensitivitySettings
    intent: Set account takeover sensitivity
    question: How do I make account takeover detection more sensitive?
  - id: GetAllowListSettings
    intent: List the allow list
    question: Which IP addresses, domains and sender addresses are on our allow list?
  - id: CreateAllowListSettings
    intent: Add an entry to the allow list
    question: How do I allowlist a sender address or domain?
  - id: UpdateAllowListEntry
    intent: Update an allow list entry
    question: How do I change an existing allow list entry?
  - id: DeleteAllowListEntries
    intent: Remove allow list entries
    question: How do I remove several allow list entries at once?
  - id: GetChallengedNotificationSettings
    intent: Get challenged alert recipients
    question: Who receives challenged alert notifications?
  - id: CreateChallengedNotificationSettings
    intent: Set challenged alert recipients
    question: How do I replace the challenged alert recipients?
  phrasing_ops: 14
  slug: ironscales-settings-api
artifact_total: 34
collections:
- collection_type: open
  name: IRONSCALES Management Authorization API
  slug: open-ironscales-authorization-api
- collection_type: open
  name: IRONSCALES Management Campaigns API
  slug: open-ironscales-campaigns-api
- collection_type: open
  name: IRONSCALES Management Deepfake API
  slug: open-ironscales-deepfake-api
- collection_type: open
  name: IRONSCALES Management Emails API
  slug: open-ironscales-emails-api
- collection_type: open
  name: IRONSCALES Management Incident API
  slug: open-ironscales-incident-api
- collection_type: open
  name: IRONSCALES Management Mailboxes API
  slug: open-ironscales-mailboxes-api
- collection_type: open
  name: IRONSCALES Management Mitigation API
  slug: open-ironscales-mitigation-api
- collection_type: open
  name: IRONSCALES Management SAT API
  slug: open-ironscales-sat-api
- collection_type: open
  name: IRONSCALES Management Settings API
  slug: open-ironscales-settings-api
common:
- group: commercial
  href: https://artifacts.apis.io/ironscales/plans/ironscales-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ironscales-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://ironscales.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/ironscales/capabilities/ironscales-capability-edges.yml
  title: IRONSCALES Business Capability Map
  type: CapabilityMap
  url: capabilities/ironscales-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ironscales/overlays/ironscales-management-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ironscales-management-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/ironscales/security/ironscales-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ironscales-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ironscales/security/ironscales-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ironscales-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ironscales/security/ironscales-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ironscales-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ironscales.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://appapi.ironscales.com/appapi/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://ironscales.com/platform/api
- group: docs
  title: ''
  type: APIReference
  url: https://appapi.ironscales.com/appapi/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://ironscales.com/platform/api
- group: operate
  title: ''
  type: Support
  url: https://ironscales.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.ironscales.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://ironscales.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ironscales.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://secure.ironscales.com/free-trial
- group: start
  title: ''
  type: Login
  url: https://members.ironscales.com/signin/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ironscales.com/hubfs/PDFs/Ironscales%20EULA%20Template%20(January%202025).pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ironscales.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ironscales.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://ironscales.com/blog/tag/release-notes
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ironscales.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ironscales.com/
- group: auth
  title: ''
  type: Security
  url: https://trust.ironscales.com/
- group: agent
  href: https://artifacts.apis.io/ironscales/llms/ironscales-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ironscales-llms.txt
- group: agent
  href: https://artifacts.apis.io/ironscales/mcp/ironscales-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ironscales-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ironscales/well-known/ironscales-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ironscales-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ironscales/authentication/ironscales-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ironscales-authentication.yml
- group: design
  href: https://artifacts.apis.io/ironscales/conventions/ironscales-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ironscales-conventions.yml
- group: operate
  href: https://artifacts.apis.io/ironscales/rate-limits/ironscales-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ironscales-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ironscales/errors/ironscales-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ironscales-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ironscales/lifecycle/ironscales-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ironscales-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ironscales/changelog/ironscales-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ironscales-changelog.yml
- group: design
  href: https://artifacts.apis.io/ironscales/conformance/ironscales-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ironscales-conformance.yml
- group: design
  href: https://artifacts.apis.io/ironscales/data-model/ironscales-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ironscales-data-model.yml
- group: build
  href: https://artifacts.apis.io/ironscales/packages/ironscales-packages.yml
  title: ''
  type: Packages
  url: packages/ironscales-packages.yml
- group: agent
  href: https://artifacts.apis.io/ironscales/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ironscales/terms/ironscales-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ironscales-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ironscales/privacy/ironscales-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ironscales-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ironscales/eligibility/ironscales-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ironscales-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ironscales/ai-preferences/ironscales-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ironscales-ai-preferences.yml
created: '2026-08-04'
description: IRONSCALES is an AI-powered, API-based email security platform protecting organizations against phishing, business email compromise (BEC), account takeover (ATO), VIP impersonation, QR-code phishing, malicious URLs and attachments, and deepfake-assisted social engineering. Rather than sitting inline as a secure email gateway, IRONSCALES connects to Microsoft 365 and Google Workspace through their APIs and operates at the mailbox level — no MX record changes — combining adaptive AI detection, computer-vision analysis, automated multi-mailbox remediation, a crowdsourced threat-intelligence network, phishing simulation testing, and security awareness training in one platform. The public IRONSCALES Management API (appapi.ironscales.com) exposes incidents, mitigation statistics, escalated emails, mailbox management, deepfake SIEM events, phishing-simulation campaigns, SAT training campaigns, and tenant security settings, and is the surface behind the company's SIEM/SOAR/XDR integrations.
  IRONSCALES also operates an OAuth-protected remote MCP server for agent-based access.
finops:
- has_sources: true
  method: derived
  name: IRONSCALES Finops
  primary_unit: ''
  service_category: ''
  slug: ironscales-finops
  template: true
image: https://ironscales.com/hubfs/Icons%20and%20Logos/ironscales_icon_only_dark_blue-01.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.ironscales.com over HTTP.
  name: IRONSCALES MCP Server
  slug: ironscales
modified: '2026-10-06'
name: IRONSCALES
nav: Providers
network: true
overview: 'IRONSCALES publishes 10 API contracts indexed on the [APIs.io](https://apis.io/) network, including Authorization API, Campaigns API, Deepfake API, and 7 more. Tagged areas include Email Security, Cybersecurity, Phishing, Anti-Phishing, and Business Email Compromise.


  The IRONSCALES catalog on APIs.io includes 1 Spectral governance ruleset.


  IRONSCALES''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 35 more developer resources.'
plans:
- name: IRONSCALES Plans Pricing
  plan_count: 7
  slug: ironscales-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: IRONSCALES Rate Limits
  slug: ironscales-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: IRONSCALES API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 4
    warn: 11
  slug: ironscales-rules
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 17.9
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.51
  coverage:
    artifact_dirs: 36
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 56.3
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 57.1
  previous_composite: 63.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/ironscales/ironscales-2026-08-07T170920.png
security:
- kind: authentication
  name: IRONSCALES Authentication
  slug: ironscales-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: IRONSCALES Domain Security
  slug: ironscales-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: IRONSCALES Vulnerability Disclosure
  slug: ironscales-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: IRONSCALES Trust Center
  slug: ironscales-trust-center
  summary_line: ISO/IEC 27001:2022, ISO/IEC 42001:2023, SOC 2 Type 2
skill_count: 6
skills:
- name: Authenticate and pull the IRONSCALES incident queue
  slug: ironscales-authenticate-and-pull-incidents
  url: https://artifacts.apis.io/ironscales/skills/ironscales-authenticate-and-pull-incidents.md
- name: Manage IRONSCALES tenant security settings
  slug: ironscales-manage-tenant-security-settings
  url: https://artifacts.apis.io/ironscales/skills/ironscales-manage-tenant-security-settings.md
- name: Report IRONSCALES email security posture
  slug: ironscales-report-email-security-posture
  url: https://artifacts.apis.io/ironscales/skills/ironscales-report-email-security-posture.md
- name: Respond to an IRONSCALES account takeover incident
  slug: ironscales-respond-to-account-takeover
  url: https://artifacts.apis.io/ironscales/skills/ironscales-respond-to-account-takeover.md
- name: Run an IRONSCALES phishing simulation and training campaign
  slug: ironscales-run-phishing-simulation-campaign
  url: https://artifacts.apis.io/ironscales/skills/ironscales-run-phishing-simulation-campaign.md
- name: Triage and classify an IRONSCALES phishing incident
  slug: ironscales-triage-and-classify-incident
  url: https://artifacts.apis.io/ironscales/skills/ironscales-triage-and-classify-incident.md
slug: ironscales
tags:
- Email Security
- Cybersecurity
- Phishing
- Anti-Phishing
- Business Email Compromise
- Account Takeover
- Threat Intelligence
- Incident Response
- Security Awareness Training
- Phishing Simulation
- Microsoft 365
- Google Workspace
- SOC Automation
- Deepfake Detection
- MCP
website: https://ironscales.com/
---

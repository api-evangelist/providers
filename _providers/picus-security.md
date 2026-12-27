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
  trial: false
  try_now: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Picus Security Agentic Access
  operation_count: 84
  slug: picus-security-agentic-access
  summary_line: 84 operations · 24 acting
api_count: 15
apis:
- baseURL: https://api.picussecurity.com/
  baseurl_source: declared
  description: The Activity-Logs API from Picus Security — 1 operation(s) for activity-logs.
  name: Picus Security Activity Logs API
  phrasing_intents:
  - id: activityLogsFilterParams
    intent: Get activity logs
    question: What actions have been logged in my Picus environment recently?
  phrasing_ops: 1
  slug: picus-security-activity-logs-api
- baseURL: https://api.picussecurity.com/
  baseurl_source: declared
  description: The Agents API from Picus Security — 6 operation(s) for agents.
  name: Picus Security Agents API
  phrasing_intents:
  - id: Result
    intent: List all agents
    question: Which agents are installed on my network?
  - id: downloadLinkParams
    intent: Get an agent download link
    question: Where do I download the agent for my OS?
  - id: installTokenParams
    intent: Get an agent install token
    question: How do I install an agent on a new machine?
  - id: downloadK8sAgentYamlParams
    intent: Download a Kubernetes agent YAML
    question: How do I deploy an agent to Kubernetes?
  - id: reinstallTokenParams
    intent: Get an agent reinstall token
    question: How do I reinstall an agent that was uninstalled?
  - id: agentParams
    intent: Get an agent's details
    question: What modules and devices does a specific agent have?
  phrasing_ops: 6
  slug: picus-security-agents-api
- baseURL: https://api.picussecurity.com/
  baseurl_source: declared
  description: The Authentication API from Picus Security — 2 operation(s) for authentication.
  name: Picus Security Authentication API
  phrasing_intents:
  - id: RegenerateRefreshTokenParam
    intent: Regenerate a refresh token
    question: How do I get a new refresh token when the old one is expired?
  - id: AuthTokenParam
    intent: Get an access token from a refresh token
    question: How long does an access token stay valid after I request it?
  phrasing_ops: 2
  slug: picus-security-authentication-api
- baseURL: https://api.picussecurity.com/
  baseurl_source: declared
  description: The Instances API from Picus Security — 1 operation(s) for instances.
  name: Picus Security Instances API
  phrasing_intents:
  - id: listInstanceScoresParams
    intent: Score host-exposure pairs for exposure instances
    question: What exposure scores do my hosts have for each exposure?
  phrasing_ops: 1
  slug: picus-security-instances-api
- baseURL: https://api.picussecurity.com/
  baseurl_source: declared
  description: The Integrations API from Picus Security — 2 operation(s) for integrations.
  name: Picus Security Integrations API
  phrasing_intents:
  - id: integrationList
    intent: List integrations
    question: Which integrations are connected to my Picus account?
  - id: integrationAgent
    intent: List integration agents
    question: Which integration agents are installed and alive?
  phrasing_ops: 2
  slug: picus-security-integrations-api
- baseURL: https://api.picussecurity.com/
  baseurl_source: declared
  description: The Mitigation API from Picus Security — 15 operation(s) for mitigation.
  name: Picus Security Mitigation API
  phrasing_intents:
  - id: getCustomDetectionContentParams
    intent: List custom detection content
    question: What custom detection content items exist in my account?
  - id: createCustomDetectionContentParams
    intent: Create custom detection content
    question: How do I add my own detection content to Picus?
  - id: getCustomDetectionContentByIdParams
    intent: Get a custom detection content item
    question: How do I look up one custom detection content item by its ID?
  - id: updateCustomDetectionContentParams
    intent: Update custom detection content
    question: Can I change the description or techniques of existing custom detection content?
  - id: deleteCustomDetectionContentParams
    intent: Delete custom detection content
    question: How do I remove custom detection content I no longer use?
  - id: getDetectionDevicesParams
    intent: List detection content devices
    question: Which devices like Splunk or QRadar can I create detection content for?
  - id: getMitreSubTechniquesParams
    intent: List MITRE ATT&CK sub-techniques
    question: What sub-techniques belong to each MITRE ATT&CK technique?
  - id: getMitreTacticsParams
    intent: List MITRE ATT&CK tactics
    question: Which MITRE ATT&CK tactics can I attach to custom detection content?
  phrasing_ops: 18
  slug: picus-security-mitigation-api
- baseURL: https://api.picussecurity.com/
  baseurl_source: declared
  description: The Simulation-Latest-Result API from Picus Security — 7 operation(s) for simulation-latest-result.
  name: Picus Security Simulation Latest Result API
  phrasing_intents:
  - id: latestRunParams
    intent: Get the latest result of a simulation
    question: What did my latest simulation run achieve and fail?
  - id: latestRunDetailParams
    intent: Get a simulation's latest result by framework
    question: How does my latest simulation run score against MITRE ATT&CK or the Unified Kill Chain?
  - id: latestRunThreatParams
    intent: List a simulation's latest threats and objectives
    question: Which threats did my latest simulation run include, and which objectives did they achieve?
  - id: latestActionDetailsListParams
    intent: List action results for a threat in a simulation
    question: What did each action of a threat achieve in my latest simulation run?
  - id: latestActionDetailsParams
    intent: Get one action result in a simulation
    question: What exactly did one specific action of a threat achieve in my latest run?
  - id: latestActionAlertsParams
    intent: Get alerts from an integration for an action
    question: Did an action trigger an alert in a specific integration?
  - id: latestActionLogsParams
    intent: Get logs from an integration for an action
    question: What logs did an action produce in a specific integration?
  phrasing_ops: 7
  slug: picus-security-simulation-latest-result-api
- baseURL: https://api.picussecurity.com/
  baseurl_source: declared
  description: The Simulation-Result API from Picus Security — 8 operation(s) for simulation-result.
  name: Picus Security Simulation Result API
  phrasing_intents:
  - id: simulationRunParams
    intent: Get a simulation run's prevention and detection results
    question: How many threats were blocked versus not blocked in a simulation run?
  - id: runDetailParams
    intent: Get a run's results mapped to ATT&CK and kill chain
    question: Which MITRE ATT&CK techniques and kill chain stages did a simulation run cover?
  - id: runThreatParams
    intent: List the threats and objectives of a run
    question: Which threats did a simulation run include, and what objectives did the attacker pursue?
  - id: actionDetailsListParams
    intent: List the actions of a threat in a run
    question: What actions did a threat take in a simulation run, and were they logged or alerted?
  - id: actionDetailsParams
    intent: Get one action's details in a run
    question: What start and end times did a single action take in a simulation run?
  - id: actionAlertsParams
    intent: Get alerts generated by an action
    question: Which SIEM integrations raised alerts for a threat's action?
  - id: actionLogsParams
    intent: Get logs generated by an action
    question: Which log sources recorded a threat's action?
  - id: rawLogsParams
    intent: Get raw log file download links for a peer
    question: Where do I download the raw logs for a threat on a specific peer and integration?
  phrasing_ops: 8
  slug: picus-security-simulation-result-api
- baseURL: https://api.picussecurity.com/
  baseurl_source: declared
  description: The Simulation-Result-Reports API from Picus Security — 4 operation(s) for simulation-result-reports.
  name: Picus Security Simulation Result Reports API
  phrasing_intents:
  - id: generateSimulationReportParams
    intent: Generate a simulation result report
    question: How do I get a summary report of a simulation's results?
  - id: reportParams
    intent: Get a simulation result report
    question: What does a specific simulation result report contain?
  - id: reportDownloadParams
    intent: Download a simulation result report
    question: How do I download a simulation result report file?
  - id: reportDownloadUrlParams
    intent: Get a download URL for a simulation result report
    question: Can I get a download link for a simulation result report?
  phrasing_ops: 4
  slug: picus-security-simulation-result-reports-api
- baseURL: https://api.picussecurity.com/
  baseurl_source: declared
  description: The Simulations API from Picus Security — 4 operation(s) for simulations.
  name: Picus Security Simulations API
  phrasing_intents:
  - id: simulationListParams
    intent: List security simulations
    question: Which security simulations are running or stopped?
  - id: createSimulationParams
    intent: Create a security simulation
    question: How do I start a new security simulation?
  - id: simulationParams
    intent: Get a security simulation
    question: What is the status of one simulation?
  - id: updateSimulationParams
    intent: Update a security simulation
    question: Can I change the schedule of an existing simulation?
  - id: simulationDeleteParams
    intent: Delete a security simulation
    question: How do I delete a simulation?
  - id: simulationCancelParams
    intent: Cancel a running simulation
    question: How do I stop a simulation that is still running?
  - id: simulateNowParams
    intent: Re-run a simulation
    question: How do I re-run a simulation that already ran?
  phrasing_ops: 7
  slug: picus-security-simulations-api
- baseURL: https://api.picussecurity.com/
  baseurl_source: declared
  description: The Summary API from Picus Security — 1 operation(s) for summary.
  name: Picus Security Summary API
  phrasing_intents:
  - id: summaryOverallParams
    intent: Get an overall account summary
    question: What is the overall summary of my account?
  phrasing_ops: 1
  slug: picus-security-summary-api
- baseURL: https://api.picussecurity.com/
  baseurl_source: declared
  description: The Templates API from Picus Security — 2 operation(s) for templates.
  name: Picus Security Templates API
  phrasing_intents:
  - id: templateListParams
    intent: List simulation templates
    question: Which simulation templates are available in Picus?
  - id: createTemplateParams
    intent: Create a simulation template
    question: How do I create a new simulation template with my own threats?
  - id: templateParams
    intent: Get a simulation template
    question: What rules and threats does a specific template contain?
  phrasing_ops: 3
  slug: picus-security-templates-api
- baseURL: https://api.picussecurity.com/
  baseurl_source: declared
  description: The Threats API from Picus Security — 13 operation(s) for threats.
  name: Picus Security Threats API
  phrasing_intents:
  - id: actionParametersParams
    intent: List parameters for creating a custom action
    question: What parameters does a custom action need?
  - id: actionDetailsList
    intent: List custom actions by ID
    question: Can I look up several custom actions by their IDs at once?
  - id: createActionParams
    intent: Create a custom action
    question: How do I create a custom action for a file or URL?
  - id: customActionKeywordParams
    intent: Generate a detection keyword for a custom action
    question: Can I generate the detection keyword for a custom action from a file hash?
  - id: actionDetails
    intent: Get a custom action's details
    question: What does one custom action include, like its description and affected OS?
  - id: filesListParams
    intent: List threat library files
    question: Which files are stored in the threat library?
  - id: fileUploadParams
    intent: Upload a file for custom actions
    question: How do I upload a file to use in custom actions?
  - id: processListParams
    intent: List custom processes
    question: What custom processes have I defined?
  phrasing_ops: 19
  slug: picus-security-threats-api
- baseURL: https://api.picussecurity.com/
  baseurl_source: declared
  description: The Users API from Picus Security — 5 operation(s) for users.
  name: Picus Security Users API
  phrasing_intents:
  - id: usersFilterParams
    intent: List users
    question: Which users are in our Picus tenant?
  - id: InviteUserParams
    intent: Invite a user
    question: How do I invite a new user to our Picus tenant?
  - id: RolesFilterParams
    intent: List user roles
    question: What roles can users be assigned?
  - id: deleteUserFilterParams
    intent: Delete a user
    question: How do I remove a user from our tenant?
  - id: assignRoleParams
    intent: Assign a role to a user
    question: How do I change a user's role?
  phrasing_ops: 5
  slug: picus-security-users-api
artifact_total: 42
collections:
- collection_type: open
  name: Picus Customer Activity Logs API
  slug: open-picus-security-activity-logs-api
- collection_type: open
  name: Picus Customer Agents API
  slug: open-picus-security-agents-api
- collection_type: open
  name: Picus Customer Authentication API
  slug: open-picus-security-authentication-api
- collection_type: open
  name: Picus Customer Instances API
  slug: open-picus-security-instances-api
- collection_type: open
  name: Picus Customer Integrations API
  slug: open-picus-security-integrations-api
- collection_type: open
  name: Picus Customer Mitigation API
  slug: open-picus-security-mitigation-api
- collection_type: open
  name: Picus Customer Simulation Latest Result API
  slug: open-picus-security-simulation-latest-result-api
- collection_type: open
  name: Picus Customer Simulation Result API
  slug: open-picus-security-simulation-result-api
- collection_type: open
  name: Picus Customer Simulation Result Reports API
  slug: open-picus-security-simulation-result-reports-api
- collection_type: open
  name: Picus Customer Simulations API
  slug: open-picus-security-simulations-api
- collection_type: open
  name: Picus Customer Summary API
  slug: open-picus-security-summary-api
- collection_type: open
  name: Picus Customer Templates API
  slug: open-picus-security-templates-api
- collection_type: open
  name: Picus Customer Threats API
  slug: open-picus-security-threats-api
- collection_type: open
  name: Picus Customer Users API
  slug: open-picus-security-users-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.picussecurity.com/resource/tag/article
- group: company
  title: ''
  type: BlogRSS
  url: https://www.picussecurity.com/resource/rss.xml
- group: other
  href: https://artifacts.apis.io/picus-security/capabilities/picus-security-capability-edges.yml
  title: Picus Security Business Capability Map
  type: CapabilityMap
  url: capabilities/picus-security-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/picus-security/mcp/picus-security-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/picus-security-mcp.yml
- group: other
  href: https://artifacts.apis.io/picus-security/overlays/picus-security-activity-logs-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/picus-security-activity-logs-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/picus-security/agentic-access/picus-security-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/picus-security-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/picus-security/security/picus-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/picus-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/picus-security/security/picus-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picus-security-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/picus-security/authentication/picus-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/picus-security-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.picussecurity.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.picussecurity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.picussecurity.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.picussecurity.com/reference/intro-to-the-picus-customer-api
- group: start
  title: ''
  type: GettingStarted
  url: https://apidocs.picussecurity.com/docs/scope-of-the-picus-api
- group: operate
  title: ''
  type: Support
  url: https://support.picussecurity.com/
- group: company
  title: ''
  type: Blog
  url: https://www.picussecurity.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://discover.picussecurity.com/start-your-free-trial
- group: start
  title: ''
  type: Login
  url: https://app.picussecurity.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.picussecurity.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.picussecurity.com/trust-center/privacy-security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.picussecurity.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://apidocs.picussecurity.com/changelog
- group: auth
  title: ''
  type: Compliance
  url: https://www.picussecurity.com/trust-center
- group: auth
  title: ''
  type: Security
  url: https://www.picussecurity.com/trust-center
- group: agent
  title: ''
  type: LLMsTxt
  url: https://apidocs.picussecurity.com/llms.txt
- group: design
  href: https://artifacts.apis.io/picus-security/lifecycle/picus-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/picus-security-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://apidocs.picussecurity.com/docs/versioning
- group: operate
  href: https://artifacts.apis.io/picus-security/changelog/picus-security-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/picus-security-changelog.yml
- group: design
  href: https://artifacts.apis.io/picus-security/conventions/picus-security-conventions.yml
  title: ''
  type: Conventions
  url: conventions/picus-security-conventions.yml
- group: operate
  href: https://artifacts.apis.io/picus-security/rate-limits/picus-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/picus-security-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/picus-security/errors/picus-security-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/picus-security-problem-types.yml
- group: design
  href: https://artifacts.apis.io/picus-security/conformance/picus-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/picus-security-conformance.yml
- group: design
  href: https://artifacts.apis.io/picus-security/data-model/picus-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/picus-security-data-model.yml
- group: build
  href: https://artifacts.apis.io/picus-security/packages/picus-security-packages.yml
  title: ''
  type: Packages
  url: packages/picus-security-packages.yml
- group: auth
  href: https://artifacts.apis.io/picus-security/security/picus-security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/picus-security-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/picus-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/picus-security/llms/picus-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/picus-security-llms.txt
- group: commercial
  href: https://artifacts.apis.io/picus-security/terms/picus-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/picus-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/picus-security/privacy/picus-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/picus-security-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/picus-security/deprecation/picus-security-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/picus-security-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/picus-security/compliance/picus-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/picus-security-compliance.yml
- group: other
  href: https://artifacts.apis.io/picus-security/eligibility/picus-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/picus-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/picus-security/ai-preferences/picus-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/picus-security-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/picus-security/data-license/picus-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/picus-security-data-license.yml
created: '2026-08-02'
description: Picus Security is a cybersecurity company that pioneered Breach and Attack Simulation (BAS) in 2013 and now ships the Picus Security Validation Platform for Adversarial Exposure Validation (AEV) and Continuous Threat Exposure Management (CTEM). The platform continuously simulates real-world adversary techniques against network, endpoint, email and cloud controls, scores prevention and detection effectiveness, maps results to MITRE ATT&CK and the Unified Kill Chain, and returns vendor-specific mitigation signatures and validated detection rules from the Picus Mitigation Library. The Picus Customer API is a public REST API documented at apidocs.picussecurity.com and served from api.picussecurity.com, exposing simulations, simulation run results, the threat library, threat templates, agents, integrations, mitigation and detection content, exposure instance scores, users and roles, and activity logs, authorized with OAuth2-issued refresh and access tokens.
image: https://www.picussecurity.com/hubfs/Picus_February2020/images/favicon.ico
layout: provider
modified: '2026-10-06'
name: Picus Security
nav: Providers
network: true
overview: 'Picus Security publishes 15 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Activity Logs API, Agents API, Authentication API, and 11 more. Tagged areas include Cybersecurity, Security Validation, Breach and Attack Simulation, Adversarial Exposure Validation, and Continuous Threat Exposure Management.


  The Picus Security catalog on APIs.io includes 1 Spectral governance ruleset.


  Picus Security''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, support, signup flow, and 37 more developer resources.'
random_paper: 1
rate_limits:
- limit_count: 2
  name: Picus Security Rate Limits
  slug: picus-security-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Picus Security API Rules
  rule_count: 51
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 12
  slug: picus-security-rules
score:
  band: strong
  composite: 59.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.13
  coverage:
    artifact_dirs: 37
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 61.2
    developer_ergonomics: 52.9
    discoverability: 78.6
    operational_transparency: 54.8
  previous_composite: 59.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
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
    score: 0.0
screenshot: https://apis.io/screenshots/picus-security/picus-security-2026-08-17T081225.png
security:
- kind: authentication
  name: Picus Security Authentication
  slug: picus-security-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Picus Security Domain Security
  slug: picus-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Picus Security Vulnerability Disclosure
  slug: picus-security-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Picus Security Trust Center
  slug: picus-security-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 27701, ISO/IEC 22301, ISO/IEC 20000-1, SOC 2 Type 2, CSA STAR Level One
skill_count: 7
skills:
- name: Authenticate to the Picus Customer API
  slug: picus-security-authenticate
  url: https://artifacts.apis.io/picus-security/skills/picus-security-authenticate.md
- name: Author a custom threat in the Picus threat library
  slug: picus-security-author-a-custom-threat
  url: https://artifacts.apis.io/picus-security/skills/picus-security-author-a-custom-threat.md
- name: Author custom detection content for a SIEM or EDR
  slug: picus-security-author-detection-content
  url: https://artifacts.apis.io/picus-security/skills/picus-security-author-detection-content.md
- name: Close prevention gaps with vendor mitigation signatures
  slug: picus-security-close-mitigation-gaps
  url: https://artifacts.apis.io/picus-security/skills/picus-security-close-mitigation-gaps.md
- name: Generate and download a simulation result report
  slug: picus-security-generate-a-report
  url: https://artifacts.apis.io/picus-security/skills/picus-security-generate-a-report.md
- name: Read simulation results with ATT&CK and detection evidence
  slug: picus-security-read-simulation-results
  url: https://artifacts.apis.io/picus-security/skills/picus-security-read-simulation-results.md
- name: Create and run a security validation simulation
  slug: picus-security-run-a-simulation
  url: https://artifacts.apis.io/picus-security/skills/picus-security-run-a-simulation.md
slug: picus-security
tags:
- Cybersecurity
- Security Validation
- Breach and Attack Simulation
- Adversarial Exposure Validation
- Continuous Threat Exposure Management
- Penetration Testing
- Threat Intelligence
- Mitre Attack
- Detection Engineering
- Security Operations
website: https://www.picussecurity.com/
---

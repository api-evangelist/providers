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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Adaptive Security Agentic Access
  operation_count: 21
  slug: adaptive-security-agentic-access
  summary_line: 21 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.adaptivesecurity.com
  baseurl_source: declared
  description: '<span style="background-color: #ff9500; color: white; padding: 2px 6px; border-radius: 3px; font-size: 10px; font-weight: bold; text-transform: uppercase; margin-right: 8px;">BETA</span>Admin audit lo'
  name: Adaptive Security Audit Logs API
  phrasing_intents:
  - id: listAuditLogs
    intent: List admin audit log entries
    question: Who created or changed a training campaign in our tenant?
  - id: getAuditLog
    intent: Get an admin audit log entry
    question: What exactly happened in a specific audit log entry?
  phrasing_ops: 2
  slug: adaptive-security-audit-logs-api
- baseURL: https://api.adaptivesecurity.com
  baseurl_source: declared
  description: '<span style="background-color: #ff9500; color: white; padding: 2px 6px; border-radius: 3px; font-size: 10px; font-weight: bold; text-transform: uppercase; margin-right: 8px;">BETA</span>User group man'
  name: Adaptive Security Groups API
  phrasing_intents:
  - id: listGroups
    intent: List user groups
    question: Which user groups exist in Adaptive?
  - id: getGroup
    intent: Get a user group
    question: What are the details of a specific user group?
  - id: getGroupMembers
    intent: List users in a group
    question: Who are the users in a particular group?
  phrasing_ops: 3
  slug: adaptive-security-groups-api
- baseURL: https://api.adaptivesecurity.com
  baseurl_source: declared
  description: '<span style="background-color: #ff9500; color: white; padding: 2px 6px; border-radius: 3px; font-size: 10px; font-weight: bold; text-transform: uppercase; margin-right: 8px;">BETA</span>Phishing campa'
  name: Adaptive Security Phishing API
  phrasing_intents:
  - id: listPhishingCampaigns
    intent: List phishing campaigns
    question: What phishing campaigns have we run?
  - id: getPhishingEnrollments
    intent: Get phishing enrollment details
    question: Which users enrolled in a phishing campaign?
  - id: getPhishingCampaign
    intent: Get a phishing campaign's details
    question: What simulations were run in a phishing campaign?
  - id: listCampaignSimulations
    intent: List a phishing campaign's simulations
    question: Which simulation executions ran in a campaign?
  - id: getSimulation
    intent: Get a phishing simulation execution
    question: What happened in one phishing simulation execution?
  phrasing_ops: 5
  slug: adaptive-security-phishing-api
- baseURL: https://api.adaptivesecurity.com
  baseurl_source: declared
  description: '<span style="background-color: #ff9500; color: white; padding: 2px 6px; border-radius: 3px; font-size: 10px; font-weight: bold; text-transform: uppercase; margin-right: 8px;">BETA</span>Training campa'
  name: Adaptive Security Training API
  phrasing_intents:
  - id: listTrainingCampaigns
    intent: List training campaigns
    question: Which security awareness training campaigns are running?
  - id: getTrainingCampaignEnrollments
    intent: Get training campaign enrollments
    question: Who is enrolled in a particular training campaign?
  - id: getTrainingCampaign
    intent: Get a training campaign
    question: What are the details of one training campaign?
  phrasing_ops: 3
  slug: adaptive-security-training-api
- baseURL: https://api.adaptivesecurity.com
  baseurl_source: declared
  description: '<span style="background-color: #ff9500; color: white; padding: 2px 6px; border-radius: 3px; font-size: 10px; font-weight: bold; text-transform: uppercase; margin-right: 8px;">BETA</span>User managemen'
  name: Adaptive Security Users API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: Which users are in my Adaptive tenant?
  - id: getUser
    intent: Get a user's details
    question: What details are stored for one user?
  phrasing_ops: 2
  slug: adaptive-security-users-api
- baseURL: https://api.adaptivesecurity.com
  baseurl_source: declared
  description: Email Security detections and company-configured email security rules
  name: Adaptive Security Email Security API
  phrasing_intents:
  - id: getSecurityEvent
    intent: Get an email security event
    question: What happened in a particular email security event?
  - id: remediateSecurityEvent
    intent: Remediate an email security event
    question: How do I move a phishing email out of every recipient's inbox?
  - id: undoSecurityEventRemediation
    intent: Undo remediation of an email security event
    question: How do I restore a phishing email to recipients' inboxes after it was moved?
  - id: listRules
    intent: List email security sender rules
    question: Which sender rules are currently enabled?
  - id: createRule
    intent: Create an email security sender rule
    question: How do I block emails from a specific sender?
  - id: deleteRule
    intent: Delete an email security sender rule
    question: How do I remove a sender rule I no longer need?
  phrasing_ops: 6
  slug: adaptive-security-email-security-api
- baseURL: https://api.adaptivesecurity.com
  baseurl_source: declared
  description: Adaptive can push events to your systems as they happen — a user fails a phishing simulation, completes a training, falls overdue — so you can drive SIEM detections, SOAR playbooks, and downstream wor
  name: Adaptive Security Webhooks API
  slug: adaptive-security-webhooks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Adaptive Security Webhooks
  slug: adaptive-security-webhooks
collections:
- collection_type: open
  name: Adaptive Audit Logs API
  slug: open-adaptive-security-audit-logs-api
- collection_type: open
  name: Adaptive Audit Logs Groups API
  slug: open-adaptive-security-groups-api
- collection_type: open
  name: Adaptive Audit Logs Phishing API
  slug: open-adaptive-security-phishing-api
- collection_type: open
  name: Adaptive Audit Logs Training API
  slug: open-adaptive-security-training-api
- collection_type: open
  name: Adaptive Audit Logs Users API
  slug: open-adaptive-security-users-api
common:
- group: operate
  href: https://artifacts.apis.io/adaptive-security/rate-limits/adaptive-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adaptive-security-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/adaptive-security/capabilities/adaptive-security-capability-edges.yml
  title: Adaptive Security Business Capability Map
  type: CapabilityMap
  url: capabilities/adaptive-security-capability-edges.yml
- group: start
  title: ''
  type: Login
  url: https://admin.adaptivesecurity.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.adaptivesecurity.com/resources/product-updates
- group: commercial
  href: https://artifacts.apis.io/adaptive-security/plans/adaptive-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adaptive-security-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/adaptive-security/asyncapi/adaptive-security-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/adaptive-security-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/adaptive-security/terms/adaptive-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adaptive-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adaptive-security/privacy/adaptive-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adaptive-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adaptive-security/eligibility/adaptive-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adaptive-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/adaptive-security/ai-preferences/adaptive-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/adaptive-security-ai-preferences.yml
- group: company
  title: ''
  type: Website
  url: https://www.adaptivesecurity.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.adaptivesecurity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.adaptivesecurity.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.adaptivesecurity.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.adaptivesecurity.com/
- group: company
  title: ''
  type: Blog
  url: https://www.adaptivesecurity.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.adaptivesecurity.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.adaptivesecurity.com/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.adaptivesecurity.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://admin.adaptivesecurity.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adaptivesecurity.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adaptivesecurity.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adaptivesecurity.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adaptivesecurity
- group: build
  title: ''
  type: Integrations
  url: https://www.adaptivesecurity.com/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adaptivesecurity
- group: auth
  href: https://artifacts.apis.io/adaptive-security/security/adaptive-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/adaptive-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/adaptive-security/security/adaptive-security-trust-center.yml
  title: ''
  type: Compliance
  url: security/adaptive-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/adaptive-security/security/adaptive-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adaptive-security-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/adaptive-security/authentication/adaptive-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adaptive-security-authentication.yml
- group: design
  href: https://artifacts.apis.io/adaptive-security/errors/adaptive-security-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adaptive-security-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/adaptive-security/rate-limits/adaptive-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adaptive-security-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/adaptive-security/mcp/adaptive-security-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/adaptive-security-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adaptive-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/adaptive-security/agentic-access/adaptive-security-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adaptive-security-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/adaptive-security/conventions/adaptive-security-conventions.yml
  title: ''
  type: Conventions
  url: conventions/adaptive-security-conventions.yml
- group: design
  href: https://artifacts.apis.io/adaptive-security/data-model/adaptive-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adaptive-security-data-model.yml
- group: design
  href: https://artifacts.apis.io/adaptive-security/lifecycle/adaptive-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/adaptive-security-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/adaptive-security/conformance/adaptive-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adaptive-security-conformance.yml
- group: other
  href: https://artifacts.apis.io/adaptive-security/overlays/adaptive-security-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/adaptive-security-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/adaptive-security/llms/adaptive-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/adaptive-security-llms.txt
created: '2026-07-17'
description: Adaptive Security is the human security platform for the AI era, defending organizations against AI-powered social engineering — deepfakes, voice cloning, phishing, smishing and vishing — through interactive security awareness training, hyperrealistic multi-channel attack simulations, cloud email security, and AI governance. Founded by Brian Long and Andrew Jones and backed by Andreessen Horowitz (a16z) and the OpenAI Startup Fund, Adaptive protects 1,000+ enterprise customers including PayPal, Figma, Ramp, Plaid and the NHL. The Adaptive API is a read-only REST reporting interface (v2) that gives programmatic access to users, groups, training campaigns, phishing campaigns and simulations, and audit logs for compliance reporting, progress monitoring, and BI/HRIS/SIEM data integration.
finops:
- has_sources: true
  method: derived
  name: Adaptive Security Finops
  primary_unit: ''
  service_category: ''
  slug: adaptive-security-finops
  template: true
image: https://www.adaptivesecurity.com/og-image.jpg
layout: provider
modified: '2026-07-17'
name: Adaptive Security
nav: Providers
network: true
overview: 'Adaptive Security publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Audit Logs API, Groups API, Phishing API, and 4 more. Tagged areas include Company, Security, Cybersecurity, Security Awareness Training, and Phishing Simulation.


  The Adaptive Security catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Adaptive Security''s developer surface includes changelog, documentation, API reference, getting-started guide, engineering blog, support, pricing, and 34 more developer resources.'
plans:
- name: Adaptive Security Plans Pricing
  plan_count: 2
  slug: adaptive-security-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Adaptive Security Rate Limits
  slug: adaptive-security-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Adaptive Security API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 9
  slug: adaptive-security-rules
score:
  band: developing
  composite: 49.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.05
  coverage:
    artifact_dirs: 36
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 67.4
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 49.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 85.7
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/adaptive-security/adaptive-security-2026-07-25T181557.png
security:
- kind: authentication
  name: Adaptive Security Authentication
  slug: adaptive-security-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Adaptive Security Domain Security
  slug: adaptive-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Adaptive Security Trust Center
  slug: adaptive-security-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP, GDPR
skill_count: 3
skills:
- name: Export audit logs
  slug: adaptive-security-audit-log-export
  url: https://artifacts.apis.io/adaptive-security/skills/adaptive-security-audit-log-export.md
- name: Report phishing-simulation results
  slug: adaptive-security-phishing-simulation-report
  url: https://artifacts.apis.io/adaptive-security/skills/adaptive-security-phishing-simulation-report.md
- name: Report training-campaign compliance
  slug: adaptive-security-training-compliance-report
  url: https://artifacts.apis.io/adaptive-security/skills/adaptive-security-training-compliance-report.md
slug: adaptive-security
tags:
- Company
- Security
- Cybersecurity
- Security Awareness Training
- Phishing Simulation
- Deepfake Defense
- AI Governance
- Social-Engineering
- Reporting
- Compliance
website: https://www.adaptivesecurity.com/
---

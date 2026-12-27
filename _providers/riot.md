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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: paginated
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
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Riot Agentic Access
  operation_count: 80
  slug: riot-agentic-access
  summary_line: 80 operations · 18 acting
api_count: 1
apis:
- baseURL: https://public-api.tryriot.com/v1
  baseurl_source: declared
  description: Provides data about courses, their settings within the workspace and employees' learning progress.
  name: Riot Awareness API
  phrasing_intents:
  - id: courses_get_paginated_DJESCNQ
    intent: List awareness courses
    question: Which awareness courses are active in my workspace?
  - id: courses_get_employees_progress_DJESCNQ
    intent: List every employee's course progress
    question: How far along are all employees in the awareness program?
  - id: courses_get_statistics_DJESCNQ
    intent: Get awareness program statistics
    question: What are the overall awareness program statistics for my workspace?
  - id: courses_get_course_statuses_of_employees_DJESCNQ
    intent: List employees' status on a course
    question: Which employees are enrolled in a particular awareness course?
  phrasing_ops: 4
  slug: riot-awareness-api
- baseURL: https://public-api.tryriot.com/v1
  baseurl_source: declared
  description: The Breaches API from Riot — 3 operation(s) for breaches.
  name: Riot Breaches API
  phrasing_intents:
  - id: breaches_get_paginated_FAUE35Y
    intent: List password breaches for a workspace
    question: Which password breaches have been detected in my workspace?
  - id: breaches_get_statistics_FAUE35Y
    intent: Get breach statistics for a workspace
    question: How many employees were impacted by breaches in my workspace?
  - id: breaches_get_breach_compromised_employees_FAUE35Y
    intent: List employees compromised by a breach
    question: Which employees were affected by a specific breach?
  phrasing_ops: 3
  slug: riot-breaches-api
- baseURL: https://public-api.tryriot.com/v1
  baseurl_source: declared
  description: Provides an overview of the organization and employees' data.
  name: Riot General API
  phrasing_intents:
  - id: domains_get_paginated_domains_OOWLIAA
    intent: List domains
    question: Which domains exist in my workspace?
  - id: employees_get_paginated_LRY7OLI
    intent: List employees
    question: Who are the employees in my workspace?
  - id: employees_get_statistics_LRY7OLI
    intent: Get employee statistics
    question: How many employees are active, inactive or pending?
  - id: employees_get_LRY7OLI
    intent: Get an employee
    question: What are the details of one employee?
  - id: organizations_get_XEBQFJQ
    intent: Get my organization
    question: Which workspaces does my organization have?
  phrasing_ops: 5
  slug: riot-general-api
- baseURL: https://public-api.tryriot.com/v1
  baseurl_source: declared
  description: The Groups API from Riot — 2 operation(s) for groups.
  name: Riot Groups API
  phrasing_intents:
  - id: groups_get_paginated_BOILCUA
    intent: List groups in a workspace
    question: Which groups exist in my workspace?
  - id: groups_get_group_employees_BOILCUA
    intent: List employees in a group
    question: Who works in a particular group?
  phrasing_ops: 2
  slug: riot-groups-api
- baseURL: https://public-api.tryriot.com/v1
  baseurl_source: declared
  description: The Inbox API from Riot — 3 operation(s) for inbox.
  name: Riot Inbox API
  phrasing_intents:
  - id: reports_report_attack_from_message_id_DO4XYPA
    intent: Report a phishing simulation by Message-ID
    question: How do I mark a phishing simulation as reported using its Message-ID?
  - id: inbox_tickets_list_employees_with_email_reports_QHKH7RI
    intent: List employees who reported phishing emails
    question: Which employees in my workspace reported phishing emails?
  - id: inbox_tickets_get_inbox_statistics_QHKH7RI
    intent: Get inbox report statistics for a workspace
    question: What are the total counts of phishing reports and tickets in my workspace?
  phrasing_ops: 3
  slug: riot-inbox-api
- baseURL: https://public-api.tryriot.com/v1
  baseurl_source: declared
  description: The SCIM API from Riot — 9 operation(s) for scim.
  name: Riot SCIM API
  phrasing_intents:
  - id: groups_list_groups_ZC2NT5A
    intent: List SCIM groups
    question: Which groups exist in my workspace?
  - id: groups_create_group_ZC2NT5A
    intent: Create a SCIM group
    question: How do I create a new group for provisioning?
  - id: groups_delete_group_ZC2NT5A
    intent: Delete a SCIM group
    question: How do I delete a SCIM group?
  - id: groups_get_group_ZC2NT5A
    intent: Get a SCIM group
    question: What members are in a SCIM group?
  - id: groups_patch_group_ZC2NT5A
    intent: Partially update a SCIM group
    question: How do I add a single member to a SCIM group?
  - id: groups_update_group_ZC2NT5A
    intent: Replace a SCIM group
    question: How do I overwrite a SCIM group's name and members?
  - id: resource_types_list_resource_types_KKPMSEY
    intent: List SCIM resource types
    question: What SCIM resource types does the service support?
  - id: resource_types_get_resource_type_KKPMSEY
    intent: Get a SCIM resource type
    question: What attributes does a given SCIM resource type have?
  phrasing_ops: 17
  slug: riot-scim-api
- baseURL: https://public-api.tryriot.com/v1
  baseurl_source: declared
  description: Provides data about phishing campaigns, corresponding attacks and related events.
  name: Riot Simulation API
  phrasing_intents:
  - id: attack_login_domains_get_attack_login_domain_paginated_XU5W4YI
    intent: List attack login domains
    question: Which login domains are assigned to my workspace for phishing attacks?
  - id: campaigns_get_paginated_CWCTX3I
    intent: List phishing campaigns
    question: What phishing campaigns are running in my workspace?
  - id: campaigns_get_statistics_CWCTX3I
    intent: Get phishing campaign statistics
    question: How many phishing attacks have been sent in my workspace?
  - id: attacks_get_paginated_KCLEOEQ
    intent: List attacks in a campaign
    question: Which emails were actually tricked in a campaign?
  phrasing_ops: 4
  slug: riot-simulation-api
- baseURL: https://public-api.tryriot.com/v1
  baseurl_source: declared
  description: The Slash API from Riot — 2 operation(s) for slash.
  name: Riot Slash API
  phrasing_intents:
  - id: inbound_protections_list_employees_with_alerts_stats_YGL572Y
    intent: List employees with inbound email alerts
    question: Which employees received the most inbound email alerts in my workspace?
  - id: inbound_protections_list_employees_with_impersonation_stats_YGL572Y
    intent: List employees targeted by email impersonation
    question: Who in my workspace has been impersonated in email attacks?
  phrasing_ops: 2
  slug: riot-slash-api
- baseURL: https://public-api.tryriot.com/v1
  baseurl_source: declared
  description: The Sonar API from Riot — 0 operation(s) for sonar.
  name: Riot Sonar API
  slug: riot-sonar-api
artifact_total: 39
asyncapis:
- description: ''
  name: Riot Webhooks
  slug: riot-webhooks
collections:
- collection_type: open
  name: Riot Awareness API
  slug: open-riot-awareness-api
- collection_type: open
  name: Riot Breaches API
  slug: open-riot-breaches-api
- collection_type: open
  name: Riot General API
  slug: open-riot-general-api
- collection_type: open
  name: Riot Groups API
  slug: open-riot-groups-api
- collection_type: open
  name: Riot Inbox API
  slug: open-riot-inbox-api
- collection_type: open
  name: Riot SCIM API
  slug: open-riot-scim-api
- collection_type: open
  name: Riot Simulation API
  slug: open-riot-simulation-api
- collection_type: open
  name: Riot Slash API
  slug: open-riot-slash-api
- collection_type: open
  name: Riot Sonar API
  slug: open-riot-sonar-api
- collection_type: open
  name: Riot Team awareness API
  slug: open-riot-team-awareness-api
- collection_type: open
  name: Riot Team inbox API
  slug: open-riot-team-inbox-api
- collection_type: open
  name: Riot Team platform API
  slug: open-riot-team-platform-api
- collection_type: open
  name: Riot Team simulation API
  slug: open-riot-team-simulation-api
- collection_type: open
  name: Riot Webhook Events API
  slug: open-riot-webhook-events-api
common:
- group: commercial
  href: https://artifacts.apis.io/riot/plans/riot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/riot-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/riot/capabilities/riot-capability-edges.yml
  title: Riot Business Capability Map
  type: CapabilityMap
  url: capabilities/riot-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/riot/mcp/riot-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/riot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/riot/agentic-access/riot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/riot-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://tryriot.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tryriot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tryriot.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tryriot.com/
- group: company
  title: ''
  type: Blog
  url: https://tryriot.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://tryriot.com/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tryriot
- group: commercial
  title: ''
  type: Pricing
  url: https://tryriot.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.tryriot.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryriot.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryriot.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tryriot.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://tryriot.com/changelog/
- group: operate
  href: https://artifacts.apis.io/riot/changelog/riot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/riot-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://tryriot.com/security/
- group: auth
  href: https://artifacts.apis.io/riot/security/riot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/riot-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tryriot.com/
- group: auth
  href: https://artifacts.apis.io/riot/security/riot-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/riot-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/riot/security/riot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riot-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/riot/well-known/riot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/riot-security.txt
- group: agent
  href: https://artifacts.apis.io/riot/well-known/riot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/riot-well-known.yml
- group: auth
  href: https://artifacts.apis.io/riot/authentication/riot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/riot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/riot/scopes/riot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/riot-scopes.yml
- group: design
  href: https://artifacts.apis.io/riot/conventions/riot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/riot-conventions.yml
- group: design
  href: https://artifacts.apis.io/riot/conventions/riot-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/riot-conventions.yml
- group: operate
  href: https://artifacts.apis.io/riot/rate-limits/riot-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/riot-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/riot/errors/riot-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/riot-error-codes.yml
- group: design
  href: https://artifacts.apis.io/riot/lifecycle/riot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/riot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/riot/conformance/riot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/riot-conformance.yml
- group: design
  href: https://artifacts.apis.io/riot/data-model/riot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/riot-data-model.yml
- group: design
  href: https://artifacts.apis.io/riot/asyncapi/riot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/riot-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/riot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/riot/llms/riot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riot-llms.txt
- group: other
  href: https://artifacts.apis.io/riot/overlays/riot-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/riot-public-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/riot/terms/riot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/riot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/riot/privacy/riot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/riot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/riot/compliance/riot-compliance.yml
  title: ''
  type: Attestations
  url: compliance/riot-compliance.yml
- group: other
  href: https://artifacts.apis.io/riot/eligibility/riot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/riot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/riot/ai-preferences/riot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/riot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/riot/data-license/riot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/riot-data-license.yml
created: '2026-08-05'
description: Riot is a Paris-based employee security posture management (human risk management) platform that helps companies reduce the human attack surface. The product suite spans phishing and smishing simulation, security awareness training courses, credential breach monitoring, employee-reported email triage (Inbox), inbound email protection (Slash), and third-party SaaS/drive exposure monitoring (Sonar), fronted by a chat assistant that runs in Slack, Microsoft Teams and the web portal. Riot publishes a public REST API (OpenAPI 3.1.1, x-api-key authentication, cursor pagination, scoped keys) that exposes organization, employee, group, course, campaign, attack, breach and inbox data, a SCIM 2.0 provisioning surface for user and group lifecycle, and Standard-Webhooks server-to-server events whose payloads follow the OCSF Detection Finding schema so they can be ingested by a SIEM or SOAR without custom mapping.
finops:
- has_sources: true
  method: derived
  name: Riot Finops
  primary_unit: employee
  service_category: ''
  slug: riot-finops
  template: false
image: https://cms-content.tryriot.com/riot_preview_305b31b839.png
layout: provider
modified: '2026-08-05'
name: Riot
nav: Providers
network: true
overview: 'Riot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Awareness API, Breaches API, General API, and 6 more. Tagged areas include Cybersecurity, Security Awareness, Human Risk Management, Phishing Simulation, and Employee Security.


  The Riot catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Riot''s developer surface includes documentation, API reference, engineering blog, support, pricing, changelog, authentication, and 37 more developer resources.'
plans:
- name: Riot Plans Pricing
  plan_count: 2
  slug: riot-plans-pricing
- name: Riot Price Estimates
  plan_count: 0
  slug: riot-price-estimates
random_paper: 6
rate_limits:
- limit_count: 0
  name: Riot Rate Limits
  slug: riot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Riot API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 8
  slug: riot-rules
scopes:
- name: Riot Scopes
  scope_count: 4
  slug: riot-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.75
  coverage:
    artifact_dirs: 40
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 67.1
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 62.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/riot/riot-2026-08-17T081610.png
security:
- kind: authentication
  name: Riot Authentication
  slug: riot-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Riot Domain Security
  slug: riot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Riot Vulnerability Disclosure
  slug: riot-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Riot Trust Center
  slug: riot-trust-center
  summary_line: AICPA SOC 2 Type II, GDPR
skill_count: 4
skills:
- name: Report Riot awareness training compliance
  slug: riot-awareness-training-compliance
  url: https://artifacts.apis.io/riot/skills/riot-awareness-training-compliance.md
- name: Triage Riot credential breach exposure
  slug: riot-breach-exposure-triage
  url: https://artifacts.apis.io/riot/skills/riot-breach-exposure-triage.md
- name: Consume Riot webhook events
  slug: riot-inbox-webhook-consumer
  url: https://artifacts.apis.io/riot/skills/riot-inbox-webhook-consumer.md
- name: Review a Riot phishing simulation campaign
  slug: riot-phishing-simulation-review
  url: https://artifacts.apis.io/riot/skills/riot-phishing-simulation-review.md
slug: riot
tags:
- Cybersecurity
- Security Awareness
- Human Risk Management
- Phishing Simulation
- Employee Security
- Security Posture Management
- Breach Detection
- Email Security
- SaaS Security
- SCIM
- Webhook
- OCSF
- France
website: https://tryriot.com/
---

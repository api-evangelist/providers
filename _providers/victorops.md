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
    agent_card: conformant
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
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 6
  name: Splunk On-Call (VictorOps) Agentic Access
  operation_count: 109
  slug: victorops-agentic-access
  summary_line: 109 operations · 58 acting · 6 human-in-the-loop
api_count: 2
apis:
- description: Inbound REST endpoint for creating incidents from any monitoring system via HTTPS POST with a JSON payload and a routing-key segment in the URL.
  name: Splunk On-Call REST Endpoint
  slug: rest-endpoint
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Alert Rules API from Splunk On-Call (VictorOps) — 2 operation(s) for alert rules.
  name: Splunk On-Call (VictorOps) Alert Rules API
  slug: victorops-alert-rules-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Alerts API from Splunk On-Call (VictorOps) — 1 operation(s) for alerts.
  name: Splunk On-Call (VictorOps) Alerts API
  slug: victorops-alerts-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Chat API from Splunk On-Call (VictorOps) — 1 operation(s) for chat.
  name: Splunk On-Call (VictorOps) Chat API
  slug: victorops-chat-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Escalation Policies API from Splunk On-Call (VictorOps) — 3 operation(s) for escalation policies.
  name: Splunk On-Call (VictorOps) Escalation Policies API
  slug: victorops-escalation-policies-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Incidents API from Splunk On-Call (VictorOps) — 9 operation(s) for incidents.
  name: Splunk On-Call (VictorOps) Incidents API
  slug: victorops-incidents-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Maintenance Mode API from Splunk On-Call (VictorOps) — 3 operation(s) for maintenance mode.
  name: Splunk On-Call (VictorOps) Maintenance Mode API
  slug: victorops-maintenance-mode-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Notes API from Splunk On-Call (VictorOps) — 2 operation(s) for notes.
  name: Splunk On-Call (VictorOps) Notes API
  slug: victorops-notes-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The On-call API from Splunk On-Call (VictorOps) — 7 operation(s) for on-call.
  name: Splunk On-Call (VictorOps) On Call API
  slug: victorops-on-call-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Personal Paging Policies API from Splunk On-Call (VictorOps) — 4 operation(s) for personal paging policies.
  name: Splunk On-Call (VictorOps) Personal Paging Policies API
  slug: victorops-personal-paging-policies-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Personal Paging Policy Values API from Splunk On-Call (VictorOps) — 3 operation(s) for personal paging policy values.
  name: Splunk On-Call (VictorOps) Personal Paging Policy Values API
  slug: victorops-personal-paging-policy-values-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Reporting API from Splunk On-Call (VictorOps) — 2 operation(s) for reporting.
  name: Splunk On-Call (VictorOps) Reporting API
  slug: victorops-reporting-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Rotations API from Splunk On-Call (VictorOps) — 6 operation(s) for rotations.
  name: Splunk On-Call (VictorOps) Rotations API
  slug: victorops-rotations-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Routing Keys API from Splunk On-Call (VictorOps) — 2 operation(s) for routing keys.
  name: Splunk On-Call (VictorOps) Routing Keys API
  slug: victorops-routing-keys-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Scheduled Overrides API from Splunk On-Call (VictorOps) — 4 operation(s) for scheduled overrides.
  name: Splunk On-Call (VictorOps) Scheduled Overrides API
  slug: victorops-scheduled-overrides-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Stakeholders API from Splunk On-Call (VictorOps) — 1 operation(s) for stakeholders.
  name: Splunk On-Call (VictorOps) Stakeholders API
  slug: victorops-stakeholders-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Teams API from Splunk On-Call (VictorOps) — 6 operation(s) for teams.
  name: Splunk On-Call (VictorOps) Teams API
  slug: victorops-teams-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The User Contact Methods API from Splunk On-Call (VictorOps) — 7 operation(s) for user contact methods.
  name: Splunk On-Call (VictorOps) User Contact Methods API
  slug: victorops-user-contact-methods-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The User Paging Policies API from Splunk On-Call (VictorOps) — 1 operation(s) for user paging policies.
  name: Splunk On-Call (VictorOps) User Paging Policies API
  slug: victorops-user-paging-policies-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Users API from Splunk On-Call (VictorOps) — 5 operation(s) for users.
  name: Splunk On-Call (VictorOps) Users API
  slug: victorops-users-api
- baseURL: https://api.victorops.com/
  baseurl_source: declared
  description: The Webhooks API from Splunk On-Call (VictorOps) — 1 operation(s) for webhooks.
  name: Splunk On-Call (VictorOps) Webhooks API
  slug: victorops-webhooks-api
artifact_total: 38
common:
- group: start
  title: ''
  type: SignUp
  url: https://www.splunk.com/en_us/form/sign-up.html?module=nav
- group: agent
  href: https://artifacts.apis.io/victorops/agentic-access/victorops-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/victorops-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/victorops/rate-limits/victorops-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/victorops-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/victorops/rules/victorops-rules.yml
  title: ''
  type: Spectral
  url: rules/victorops-rules.yml
- group: design
  href: https://artifacts.apis.io/victorops/json-ld/victorops-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/victorops-context.jsonld
- group: agent
  href: https://artifacts.apis.io/victorops/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/victorops/conventions/victorops-conventions.yml
  title: ''
  type: Conventions
  url: conventions/victorops-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://customertrust.splunk.com/
- group: auth
  title: ''
  type: Security
  url: https://advisory.splunk.com/report
- group: design
  href: https://artifacts.apis.io/victorops/errors/victorops-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/victorops-problem-types.yml
- group: design
  href: https://artifacts.apis.io/victorops/conformance/victorops-conformance.yml
  title: ''
  type: Conformance
  url: conformance/victorops-conformance.yml
- group: agent
  href: https://artifacts.apis.io/victorops/llms/victorops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/victorops-llms.txt
- group: other
  href: https://artifacts.apis.io/victorops/a2a/victorops-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/victorops-a2a.yml
- group: auth
  href: https://artifacts.apis.io/victorops/well-known/victorops-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/victorops-security.txt
- group: auth
  href: https://artifacts.apis.io/victorops/well-known/victorops-advisory-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/victorops-advisory-security.txt
- group: agent
  href: https://artifacts.apis.io/victorops/well-known/victorops-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/victorops-well-known.yml
- group: other
  href: https://artifacts.apis.io/victorops/hosts/victorops-hosts.yml
  title: ''
  type: Hosts
  url: hosts/victorops-hosts.yml
- group: build
  href: https://artifacts.apis.io/victorops/integrations/victorops-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/victorops-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/victorops/vendors/victorops-vendors.yml
  title: ''
  type: Vendors
  url: vendors/victorops-vendors.yml
- group: build
  href: https://artifacts.apis.io/victorops/packages/victorops-packages.yml
  title: ''
  type: SDKs
  url: packages/victorops-packages.yml
- group: build
  href: https://artifacts.apis.io/victorops/packages/victorops-packages.yml
  title: ''
  type: Packages
  url: packages/victorops-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.splunk.com/en_us/legal/terms/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.splunk.com/en_us/legal/privacy/privacy-policy.html
- group: start
  title: ''
  type: GettingStarted
  url: https://help.splunk.com/en/appdynamics-saas/get-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.splunk.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://agent-observability-docs.splunk.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://www.splunk.com/en_us/blog
- group: docs
  title: ''
  type: APIReference
  url: https://dev.splunk.com/observability/reference/
- group: auth
  href: https://artifacts.apis.io/victorops/authentication/victorops-authentication.yml
  title: ''
  type: Authentication
  url: authentication/victorops-authentication.yml
- group: other
  title: Splunk
  type: ParentCompany
  url: https://apis.io/providers/splunk/
- group: auth
  href: https://artifacts.apis.io/victorops/security/victorops-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/victorops-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/victorops/security/victorops-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/victorops-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/victorops/security/victorops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/victorops-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/victorops
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/victorops-inc-
- group: company
  title: ''
  type: Website
  url: https://www.splunk.com/en_us/products/on-call.html
- group: docs
  title: ''
  type: Documentation
  url: https://help.victorops.com/
- group: docs
  title: ''
  type: API Documentation
  url: https://help.victorops.com/knowledge-base/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.splunk.com/en_us/products/on-call.html
- group: start
  title: ''
  type: Signup
  url: https://portal.victorops.com/membership/#/
- group: operate
  title: ''
  type: Support
  url: https://www.splunk.com/en_us/support-and-services.html
created: '2026-05-11'
description: Splunk On-Call, formerly known as VictorOps, is an incident management and on-call alerting platform that helps DevOps and SRE teams reduce mean time to resolution by routing alerts, managing on-call schedules, and orchestrating incident response. The platform integrates with monitoring and observability tools to deliver context-rich alerts and supports collaborative chat-based remediation workflows. The VictorOps REST API enables programmatic management of users, teams, schedules, escalation policies, incidents, and integrations using API ID and API Key authentication headers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/victorops.png
json_schemas:
- name: CreateEscalationPolicy
  property_count: 4
  slug: victorops-create-escalation-policy
- name: DeleteUserPayload
  property_count: 2
  slug: victorops-delete-user-payload
- name: EscalationPolicy
  property_count: 4
  slug: victorops-escalation-policy
- name: GetAlertResponse
  property_count: 10
  slug: victorops-get-alert-response
- name: IncidentInfo
  property_count: 16
  slug: victorops-incident-info
- name: RotationShiftResource
  property_count: 18
  slug: victorops-rotation-shift-resource
jsonld:
- class_count: 120
  name: Victorops Context
  property_count: 204
  slug: victorops-context
layout: provider
modified: '2026-08-19'
name: Splunk On-Call (VictorOps)
nav: Providers
network: true
overview: 'Splunk On-Call (VictorOps) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Alert Rules API, Alerts API, Chat API, and 18 more. Tagged areas include Incident Management, On-Call, Alerting, DevOps, and SRE.


  The Splunk On-Call (VictorOps) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Splunk On-Call (VictorOps)''s developer surface includes signup flow, getting-started guide, changelog, engineering blog, API reference, authentication, documentation, and 34 more developer resources.'
plans:
- name: Splunk On-Call (VictorOps) Plans Pricing
  plan_count: 0
  slug: victorops-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 102
  name: Splunk On-Call (VictorOps) Rate Limits
  slug: victorops-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Splunk On-Call (VictorOps) API Rules
  rule_count: 52
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 14
  slug: victorops-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.37
  coverage:
    artifact_dirs: 28
    catalog_earned: 73.5
    catalog_earned_first_party: 12.0
    catalog_gap: 41.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 32.6
    developer_ergonomics: 55.2
    discoverability: 83.9
    operational_transparency: 57.1
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 20
      marker_coverage: 100.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/victorops/victorops-2026-06-20T201030.png
security:
- kind: authentication
  name: Splunk On-Call (VictorOps) Authentication
  slug: victorops-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Splunk On-Call (VictorOps) Domain Security
  slug: victorops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Splunk On-Call (VictorOps) Vulnerability Disclosure
  slug: victorops-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Splunk On-Call (VictorOps) Trust Center
  slug: victorops-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 2
skills:
- name: victorops-incident-triage
  slug: victorops-incident-triage
  url: https://artifacts.apis.io/victorops/skills/victorops-incident-triage.md
- name: victorops-on-call-override
  slug: victorops-on-call-override
  url: https://artifacts.apis.io/victorops/skills/victorops-on-call-override.md
slug: victorops
tags:
- Incident Management
- On-Call
- Alerting
- DevOps
- SRE
- Incident Response
- Observability
website: https://www.splunk.com/en_us/products/on-call.html
---

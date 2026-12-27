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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: partial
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
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 2
  name: Blumira Agentic Access
  operation_count: 59
  slug: blumira-agentic-access
  summary_line: 59 operations · 18 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.blumira.com
  baseurl_source: declared
  description: The Health API from Blumira — 1 operation(s) for health.
  name: Blumira Health API
  phrasing_intents:
  - id: api.controller.health.search
    intent: Check the API health endpoint
    question: Is the Blumira API up and responding?
  phrasing_ops: 1
  slug: blumira-health-api
- baseURL: https://api.blumira.com
  baseurl_source: declared
  description: The Msp API from Blumira — 26 operation(s) for msp.
  name: Blumira Msp API
  phrasing_intents:
  - id: api.controller.msp.get_accounts
    intent: List my MSP sub-accounts
    question: Which sub-accounts belong to my MSP?
  - id: api.controller.msp.get_accounts_findings
    intent: List findings across all sub-accounts
    question: What findings exist across all my managed accounts?
  - id: api.controller.msp.get
    intent: Get one MSP sub-account
    question: What details are stored for a single managed account?
  - id: api.controller.msp.get_account_agent_action
    intent: Check a dispatched agent command
    question: Has the agent responded to a command I dispatched?
  - id: api.controller.msp.get_account_agents_devices
    intent: List agents and devices for a sub-account
    question: Which endpoints are agents reporting for one managed account?
  - id: api.controller.msp.get_agents_device
    intent: Get one agent device
    question: What is the status of a specific agent device?
  - id: api.controller.msp.dispatch_account_agent_action
    intent: Send a command to an agent device
    question: How do I isolate a device that might be compromised?
  - id: api.controller.msp.get_account_agents_keys
    intent: List agent keys for a sub-account
    question: What agent keys are registered for a managed account?
  phrasing_ops: 30
  slug: blumira-msp-api
- baseURL: https://api.blumira.com
  baseurl_source: declared
  description: The Org API from Blumira — 23 operation(s) for org.
  name: Blumira Org API
  phrasing_intents:
  - id: api.controller.direct_org.get_action_catalog
    intent: List response actions available to agents
    question: Which response actions can I dispatch to agents in my organization?
  - id: api.controller.direct_org.get_action_status
    intent: Check the status of a dispatched agent action
    question: Has the action I dispatched to an agent finished yet?
  - id: api.controller.direct_org.get_agents_devices
    intent: List or search agent devices
    question: Which endpoints are my agents running on?
  - id: api.controller.direct_org.get_agents_device
    intent: Get an agent device by ID
    question: What is the status of one specific agent device?
  - id: api.controller.direct_org.dispatch_action_endpoint
    intent: Dispatch a response action to an agent
    question: How do I isolate an endpoint that is compromised?
  - id: api.controller.direct_org.get_agents_keys
    intent: List or search agent keys
    question: What agent keys have been issued to endpoints in my organization?
  - id: api.controller.direct_org.get_agents_key
    intent: Get an agent key by ID
    question: What is the status of one specific agent key?
  - id: api.controller.direct_org.get_detection_rules_by_org
    intent: List detection rules for the organization
    question: Which detection rules are configured for my organization?
  phrasing_ops: 27
  slug: blumira-org-api
- baseURL: https://api.blumira.com
  baseurl_source: declared
  description: The Resolutions API from Blumira — 1 operation(s) for resolutions.
  name: Blumira Resolutions API
  phrasing_intents:
  - id: api.controller.resolutions.get_resolutions
    intent: List resolution options for findings
    question: What resolution options exist for a finding?
  phrasing_ops: 1
  slug: blumira-resolutions-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/blumira/capabilities/blumira-capability-edges.yml
  title: Blumira Business Capability Map
  type: CapabilityMap
  url: capabilities/blumira-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blumira/agentic-access/blumira-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blumira-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/blumira/plans/blumira-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blumira-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/blumira/rules/blumira-rules.yml
  title: ''
  type: Spectral
  url: rules/blumira-rules.yml
- group: design
  href: https://artifacts.apis.io/blumira/json-ld/blumira-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blumira-context.jsonld
- group: design
  href: https://artifacts.apis.io/blumira/vocabulary/blumira-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blumira-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/blumira/data-model/blumira-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blumira-data-model.yml
- group: operate
  href: https://artifacts.apis.io/blumira/changelog/blumira-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blumira-changelog.yml
- group: design
  href: https://artifacts.apis.io/blumira/conventions/blumira-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/blumira-conventions.yml
- group: design
  href: https://artifacts.apis.io/blumira/conventions/blumira-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blumira-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://app.drata.com/trust/dec6cfdb-01d8-48e0-9aea-d34a48e20589
- group: design
  href: https://artifacts.apis.io/blumira/errors/blumira-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blumira-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blumira/conformance/blumira-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blumira-conformance.yml
- group: auth
  href: https://artifacts.apis.io/blumira/well-known/blumira-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blumira-app-security.txt
- group: agent
  href: https://artifacts.apis.io/blumira/well-known/blumira-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blumira-well-known.yml
- group: other
  href: https://artifacts.apis.io/blumira/hosts/blumira-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blumira-hosts.yml
- group: other
  href: https://artifacts.apis.io/blumira/vendors/blumira-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blumira-vendors.yml
- group: build
  href: https://artifacts.apis.io/blumira/packages/blumira-packages.yml
  title: ''
  type: SDKs
  url: packages/blumira-packages.yml
- group: build
  href: https://artifacts.apis.io/blumira/packages/blumira-packages.yml
  title: ''
  type: Packages
  url: packages/blumira-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blumira.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.blumira.com/
- group: auth
  title: ''
  type: Security
  url: https://www.blumira.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blumira.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.blumira.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.blumira.com/blog/detect-and-respond-to-azure-threats-with-blumira-easy-cloud-siem-setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Blumira
- group: auth
  href: https://artifacts.apis.io/blumira/authentication/blumira-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blumira-authentication.yml
- group: auth
  href: https://artifacts.apis.io/blumira/security/blumira-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blumira-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blumira/security/blumira-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blumira-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blumira.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.blumira.com/docs
- group: operate
  title: ''
  type: Support
  url: https://support.blumira.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.blumira.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.blumira.com/pricing
- group: commercial
  href: https://artifacts.apis.io/blumira/terms/blumira-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blumira-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/blumira/privacy/blumira-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/blumira-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/blumira/eligibility/blumira-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/blumira-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/blumira/data-license/blumira-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blumira-data-license.yml
created: '2026-09-29'
description: Blumira provides a security operations platform that helps IT teams detect, investigate, and respond to threats across cloud, on‑premise, and hybrid environments. It offers features such as automated alerting, evidence‑rich case management, integrations with major cloud providers, and a developer‑friendly API for ingesting logs, managing detections, and automating response actions. The platform aims to simplify security operations while delivering comprehensive visibility and compliance reporting.
finops:
- has_sources: true
  method: derived
  name: Blumira Finops
  primary_unit: seat
  service_category: ''
  slug: blumira-finops
  template: false
image: https://www.blumira.com/hubfs/Comprehensive%20Cybersecurity.png
json_schemas:
- name: action_catalog
  property_count: 1
  slug: blumira-action-catalog
- name: request_action_dispatch
  property_count: 4
  slug: blumira-request-action-dispatch
- name: response_command_record
  property_count: 8
  slug: blumira-response-command-record
- name: response_finding_evidence
  property_count: 5
  slug: blumira-response-finding-evidence
- name: response_health
  property_count: 2
  slug: blumira-response-health
- name: response_resolutions
  property_count: 0
  slug: blumira-response-resolutions
- name: webhook_endpoint_create_record
  property_count: 8
  slug: blumira-webhook-endpoint-create-record
- name: webhook_endpoint_update_record
  property_count: 9
  slug: blumira-webhook-endpoint-update-record
jsonld:
- class_count: 56
  name: Blumira Context
  property_count: 176
  slug: blumira-context
layout: provider
modified: '2026-09-29'
name: Blumira
nav: Providers
network: true
overview: 'Blumira publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Health API, Msp API, Org API, and 1 more. Tagged areas include Company, Security, Software-as-a-Service, Cloud, and IT.


  The Blumira catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Blumira''s developer surface includes changelog, getting-started guide, authentication, documentation, support, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Blumira Plans Pricing
  plan_count: 3
  slug: blumira-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Blumira API Rules
  rule_count: 9
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 2
  slug: blumira-rules
score:
  band: strong
  composite: 61.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.8
  coverage:
    artifact_dirs: 34
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 46.5
    discoverability: 78.6
    operational_transparency: 42.9
  previous_composite: 61.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Blumira Authentication
  slug: blumira-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Blumira Domain Security
  slug: blumira-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Blumira Trust Center
  slug: blumira-trust-center
  summary_line: SOC 2, ISO 27001
slug: blumira
tags:
- Company
- Security
- Software-as-a-Service
- Cloud
- IT
website: https://www.blumira.com
---

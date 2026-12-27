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
  - security
  - sandbox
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: FraudLabs Pro Agentic Access
  operation_count: 5
  slug: fraudlabs-pro-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 10
apis:
- description: Reports payment outcome feedback for a screened transaction (POST /v2/payment/feedback).
  name: FraudLabs Pro Feedback Payment API
  slug: feedback-payment
- description: Screens user events such as logins and registrations for fraud and account-takeover risk (POST /v2/user/screen).
  name: FraudLabs Pro Screen User API
  slug: screen-user
- description: Retrieves the screening result of a previous user event (GET /v2/user/result).
  name: FraudLabs Pro Get User Result API
  slug: get-user-result
- description: Updates a screened user event with merchant review feedback (POST /v2/user/feedback).
  name: FraudLabs Pro Feedback User API
  slug: feedback-user
- description: Webhook notification FraudLabs Pro sends to a merchant URL when an order status changes after review.
  name: FraudLabs Pro Order Status Changed Webhook
  slug: order-status-changed-webhook
- description: Hosted Model Context Protocol server (streamable HTTP, X-API-Key) and local stdio package exposing order and user screening tools to AI agents.
  name: FraudLabs Pro MCP Server
  slug: mcp-server
- baseURL: https://api.fraudlabspro.com
  baseurl_source: declared
  description: The Order API from FraudLabs Pro, for order.
  name: FraudLabs Pro Order API
  slug: fraudlabs-pro-order-api
- baseURL: https://api.fraudlabspro.com
  baseurl_source: declared
  description: The Verification API from FraudLabs Pro, for verification.
  name: FraudLabs Pro Verification API
  slug: fraudlabs-pro-verification-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/fraudlabs-pro/capabilities/fraudlabs-pro-capability-edges.yml
  title: FraudLabs Pro Business Capability Map
  type: CapabilityMap
  url: capabilities/fraudlabs-pro-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.fraudlabspro.com/resources/categories/getting-started/
- group: agent
  href: https://artifacts.apis.io/fraudlabs-pro/agentic-access/fraudlabs-pro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fraudlabs-pro-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fraudlabs-pro/plans/fraudlabs-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fraudlabs-pro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fraudlabs-pro/rules/fraudlabs-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/fraudlabs-pro-rules.yml
- group: agent
  href: https://artifacts.apis.io/fraudlabs-pro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fraudlabs-pro/conventions/fraudlabs-pro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fraudlabs-pro-conventions.yml
- group: start
  href: https://artifacts.apis.io/fraudlabs-pro/sandbox/fraudlabs-pro-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fraudlabs-pro-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fraudlabs-pro/authentication/fraudlabs-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fraudlabs-pro-authentication.yml
- group: design
  href: https://artifacts.apis.io/fraudlabs-pro/lifecycle/fraudlabs-pro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fraudlabs-pro-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fraudlabs-pro/conformance/fraudlabs-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fraudlabs-pro-conformance.yml
- group: other
  href: https://artifacts.apis.io/fraudlabs-pro/overlays/fraudlabs-pro-feedback-order-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fraudlabs-pro-feedback-order-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fraudlabs-pro/llms/fraudlabs-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fraudlabs-pro-llms.txt
- group: build
  href: https://artifacts.apis.io/fraudlabs-pro/mcp/fraudlabs-pro-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fraudlabs-pro-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fraudlabs-pro/mcp/fraudlabs-pro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fraudlabs-pro-mcp.yml
- group: other
  href: https://artifacts.apis.io/fraudlabs-pro/hosts/fraudlabs-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fraudlabs-pro-hosts.yml
- group: build
  href: https://artifacts.apis.io/fraudlabs-pro/integrations/fraudlabs-pro-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/fraudlabs-pro-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fraudlabs-pro/vendors/fraudlabs-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fraudlabs-pro-vendors.yml
- group: build
  href: https://artifacts.apis.io/fraudlabs-pro/packages/fraudlabs-pro-packages.yml
  title: ''
  type: SDKs
  url: packages/fraudlabs-pro-packages.yml
- group: build
  href: https://artifacts.apis.io/fraudlabs-pro/packages/fraudlabs-pro-packages.yml
  title: ''
  type: Packages
  url: packages/fraudlabs-pro-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.fraudlabspro.com/developer/webhook
- group: company
  title: ''
  type: Website
  url: https://www.fraudlabspro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fraudlabspro.com/developer/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.fraudlabspro.com/developer/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fraudlabspro/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fraudlabspro.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fraudlabspro.com/
- group: operate
  title: ''
  type: SLA
  url: https://www.fraudlabspro.com/sla
- group: other
  title: ''
  type: AIInformation
  url: https://www.fraudlabspro.com/ai-information
- group: start
  title: ''
  type: Login
  url: https://www.fraudlabspro.com/merchant/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://www.fraudlabspro.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fraudlabspro.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fraudlabspro.com/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.fraudlabspro.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/fraudlabs-pro/security/fraudlabs-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fraudlabs-pro-domain-security.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: FraudLabs Pro, operated by Hexasoft Development Sdn. Bhd., offers a comprehensive suite of fraud detection and prevention services for online merchants. Through its RESTful APIs, developers can screen e‑commerce transactions, user sign‑ups, logins and other events against a risk‑scoring engine that incorporates validation rules, blacklists, velocity checks and custom rules. The platform returns detailed scoring, validation results and recommended actions, and supports merchant feedback to improve future decisions. Additional features include payment outcome reporting, SMS one‑time‑passcode verification, webhook notifications for order status changes, and a Managed Cloud Platform (MCP) server that exposes screening capabilities to AI agents. The service aims to reduce chargebacks, fraudulent activity, and operational risk for businesses of all sizes.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fraudlabs-pro.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fraudlabspro.com over HTTP requiring an API key; 6 tools listed.
  name: FraudLabs Pro MCP Server
  slug: fraudlabs-pro
modified: '2026-12-02'
name: FraudLabs Pro
nav: Providers
network: true
overview: 'FraudLabs Pro publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Order API, Verification API, and 6 more. Tagged areas include Security, Fraud Prevention, E-Commerce, Payments, and Risk Scoring.


  The FraudLabs Pro catalog on APIs.io includes 1 Spectral governance ruleset.


  FraudLabs Pro''s developer surface includes getting-started guide, sandbox, authentication, documentation, API reference, pricing, signup flow, and 29 more developer resources.'
plans:
- name: FraudLabs Pro Plans Pricing
  plan_count: 6
  slug: fraudlabs-pro-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: FraudLabs Pro Rate Limits
  slug: fraudlabs-pro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: FraudLabs Pro API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: fraudlabs-pro-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.89
  coverage:
    artifact_dirs: 25
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 50.0
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 11.9
  previous_composite: 47.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fraudlabs-pro/fraudlabs-pro-2026-06-20T181511.png
security:
- kind: authentication
  name: FraudLabs Pro Authentication
  slug: fraudlabs-pro-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FraudLabs Pro Domain Security
  slug: fraudlabs-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: fraudlabs-pro-main
  slug: fraudlabs-pro-main
  url: https://artifacts.apis.io/fraudlabs-pro/skills/fraudlabs-pro-main.md
- name: screen-and-review-order
  slug: fraudlabs-pro-screen-and-review-order
  url: https://artifacts.apis.io/fraudlabs-pro/skills/fraudlabs-pro-screen-and-review-order.md
- name: sms-otp-verification
  slug: fraudlabs-pro-sms-otp-verification
  url: https://artifacts.apis.io/fraudlabs-pro/skills/fraudlabs-pro-sms-otp-verification.md
slug: fraudlabs-pro
tags:
- Security
- Fraud Prevention
- E-Commerce
- Payments
- Risk Scoring
- SMS Verification
- Public APIs
website: https://www.fraudlabspro.com/
---

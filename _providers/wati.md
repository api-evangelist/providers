---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: WATI Agentic Access
  operation_count: 4
  slug: wati-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- description: 'Tenant-scoped REST API for sending WhatsApp template and session messages, managing contacts, assigning operators, and orchestrating chatbot flows. Uses Bearer token authentication with per-workspace '
  name: WATI WhatsApp Business API
  slug: whatsapp-api
- baseURL: https://live-mt-server.wati.io
  baseurl_source: declared
  description: Manage WhatsApp contacts in the WATI workspace.
  name: WATI Contacts API
  slug: wati-contacts-api
- baseURL: https://live-mt-server.wati.io
  baseurl_source: declared
  description: Retrieve and send WhatsApp messages.
  name: WATI Messages API
  slug: wati-messages-api
- baseURL: https://live-mt-server.wati.io
  baseurl_source: declared
  description: Send WhatsApp template messages.
  name: WATI Templates API
  slug: wati-templates-api
artifact_total: 15
collections:
- collection_type: open
  name: WATI WhatsApp Business Contacts API
  slug: open-wati-contacts-api
- collection_type: open
  name: WATI WhatsApp Business Contacts Messages API
  slug: open-wati-messages-api
- collection_type: open
  name: WATI WhatsApp Business Contacts Templates API
  slug: open-wati-templates-api
- collection_type: open
  name: WATI WhatsApp Business API
  slug: open-wati
common:
- group: other
  href: https://artifacts.apis.io/wati/capabilities/wati-capability-edges.yml
  title: WATI Business Capability Map
  type: CapabilityMap
  url: capabilities/wati-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wati/agentic-access/wati-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wati-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wati/security/wati-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wati-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/wati/security/wati-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wati-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wati/authentication/wati-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wati-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/watiglobal
- group: company
  title: ''
  type: Website
  url: https://www.wati.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wati.io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wati.io/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.wati.io/register
- group: operate
  title: ''
  type: Support
  url: https://support.wati.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wati-io
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/wati-io/wati-mcp-server
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.wati.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.wati.io/feed/
- group: other
  href: https://artifacts.apis.io/wati/compliance/wati-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wati-compliance.yml
created: '2026-05-11'
description: WATI is an official WhatsApp Business Platform that provides a shared team inbox, no-code chatbot builder, broadcast campaigns, and CRM integrations for businesses communicating with customers over WhatsApp. The platform offers a tenant-scoped REST API for sending template and session messages, managing contacts, and integrating with external systems. WATI APIs use Bearer token authentication tied to each customer's WATI workspace.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wati.png
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at mcp.wati.io over HTTP.
  name: WATI MCP Server
  slug: wati
modified: '2026-05-19'
name: WATI
nav: Providers
network: true
overview: 'WATI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Contacts API, Messages API, Templates API, and 1 more. Tagged areas include WhatsApp, Messaging, Customer Engagement, Chatbots, and Business Communication.


  The WATI catalog on APIs.io includes 1 Spectral governance ruleset.


  WATI''s developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, and 10 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: WATI API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: wati-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 17.9
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.76
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 55.3
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wati/wati-2026-06-20T201254.png
security:
- kind: authentication
  name: WATI Authentication
  slug: wati-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: WATI Domain Security
  slug: wati-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: WATI Trust Center
  slug: wati-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: wati
tags:
- WhatsApp
- Messaging
- Customer Engagement
- Chatbots
- Business Communication
- CRM
website: https://www.wati.io
---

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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 2
  name: Mektup Agentic Access
  operation_count: 47
  slug: usemektup-com-agentic-access
  summary_line: 47 operations · 27 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.usemektup.com
  baseurl_source: declared
  description: The Account API from Mektup, for account.
  name: Mektup Account API
  slug: usemektup-com-account-api
- baseURL: https://api.usemektup.com
  baseurl_source: declared
  description: The Billing API from Mektup, for billing.
  name: Mektup Billing API
  slug: usemektup-com-billing-api
- baseURL: https://api.usemektup.com
  baseurl_source: declared
  description: The Contacts API from Mektup, for contacts.
  name: Mektup Contacts API
  slug: usemektup-com-contacts-api
- baseURL: https://api.usemektup.com
  baseurl_source: declared
  description: The Domains API from Mektup, for domains.
  name: Mektup Domains API
  slug: usemektup-com-domains-api
- baseURL: https://api.usemektup.com
  baseurl_source: declared
  description: The Drafts API from Mektup, for drafts.
  name: Mektup Drafts API
  slug: usemektup-com-drafts-api
- baseURL: https://api.usemektup.com
  baseurl_source: declared
  description: The Folders API from Mektup, for folders.
  name: Mektup Folders API
  slug: usemektup-com-folders-api
- baseURL: https://api.usemektup.com
  baseurl_source: declared
  description: The Forwarding API from Mektup, for forwarding.
  name: Mektup Forwarding API
  slug: usemektup-com-forwarding-api
- baseURL: https://api.usemektup.com
  baseurl_source: declared
  description: The Identity API from Mektup, for identity.
  name: Mektup Identity API
  slug: usemektup-com-identity-api
- baseURL: https://api.usemektup.com
  baseurl_source: declared
  description: The Mailboxes API from Mektup, for mailboxes.
  name: Mektup Mailboxes API
  slug: usemektup-com-mailboxes-api
- baseURL: https://api.usemektup.com
  baseurl_source: declared
  description: The Messages API from Mektup, for messages.
  name: Mektup Messages API
  slug: usemektup-com-messages-api
- baseURL: https://api.usemektup.com
  baseurl_source: declared
  description: The Sending API from Mektup, for sending.
  name: Mektup Sending API
  slug: usemektup-com-sending-api
- baseURL: https://api.usemektup.com
  baseurl_source: declared
  description: The Vacation API from Mektup, for vacation.
  name: Mektup Vacation API
  slug: usemektup-com-vacation-api
- baseURL: https://api.usemektup.com
  baseurl_source: declared
  description: The Webhooks API from Mektup, for webhooks.
  name: Mektup Webhooks API
  slug: usemektup-com-webhooks-api
- baseURL: https://api.usemektup.com
  baseurl_source: declared
  description: The API Keys API from Mektup, for api keys.
  name: Mektup API Keys API
  slug: usemektup-com-api-keys-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/usemektup-com/capabilities/usemektup-com-capability-edges.yml
  title: Mektup Business Capability Map
  type: CapabilityMap
  url: capabilities/usemektup-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/usemektup-com/vendors/usemektup-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usemektup-com-vendors.yml
- group: agent
  href: https://artifacts.apis.io/usemektup-com/agentic-access/usemektup-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/usemektup-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/usemektup-com/plans/usemektup-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usemektup-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usemektup-com/rules/usemektup-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usemektup-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usemektup-com/json-ld/usemektup-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usemektup-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usemektup-com/vocabulary/usemektup-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usemektup-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/usemektup-com/data-model/usemektup-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usemektup-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/usemektup-com/errors/usemektup-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/usemektup-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/usemektup-com/conformance/usemektup-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usemektup-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usemektup-com/llms/usemektup-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usemektup-com-llms.txt
- group: build
  href: https://artifacts.apis.io/usemektup-com/mcp/usemektup-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/usemektup-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/usemektup-com/mcp/usemektup-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/usemektup-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/usemektup-com/well-known/usemektup-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usemektup-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usemektup-com/hosts/usemektup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usemektup-com-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://usemektup.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://usemektup.com/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.usemektup.com`
- group: docs
  title: ''
  type: APIReference
  url: https://usemektup.com/docs/api.md
- group: auth
  href: https://artifacts.apis.io/usemektup-com/authentication/usemektup-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usemektup-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/usemektup-com/security/usemektup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usemektup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usemektup.com/
created: '2026-11-27'
description: Mektup provides programmable email infrastructure for people, AI agents, and SaaS applications. It offers a REST API and MCP server to send and receive real email on custom domains, supporting features like shared inboxes, form-to-email, and AI agent mailboxes. Pricing starts at $20 per month for 25 domains and unlimited mailboxes, with additional enterprise options.
image: https://usemektup.com/og.png
json_schemas:
- name: CreateDomainResult
  property_count: 4
  slug: usemektup-com-create-domain-result
- name: CreateMailboxResult
  property_count: 6
  slug: usemektup-com-create-mailbox-result
- name: MessageBase
  property_count: 14
  slug: usemektup-com-message-base
- name: MessageDetail
  property_count: 18
  slug: usemektup-com-message-detail
- name: Recommendation
  property_count: 4
  slug: usemektup-com-recommendation
- name: Usage
  property_count: 6
  slug: usemektup-com-usage
jsonld:
- class_count: 18
  name: Usemektup Com Context
  property_count: 55
  slug: usemektup-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.usemektup.com.
  name: Mektup MCP Server
  slug: usemektup-com-mcp-yml
modified: '2026-11-27'
name: Mektup
nav: Providers
network: true
overview: 'Mektup publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Billing API, Contacts API, and 11 more. Tagged areas include Email, AI Agents, Software-as-a-Service, and Programmable.


  The Mektup catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Mektup''s developer surface includes pricing, documentation, API reference, authentication, and 18 more developer resources.'
plans:
- name: Mektup Plans Pricing
  plan_count: 3
  slug: usemektup-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Mektup API Rules
  rule_count: 53
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 3
  slug: usemektup-com-rules
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.93
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 73.0
    developer_ergonomics: 32.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mektup Authentication
  slug: usemektup-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mektup Domain Security
  slug: usemektup-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: usemektup-com
tags:
- Email
- AI Agents
- Software-as-a-Service
- Programmable
website: https://usemektup.com/
---

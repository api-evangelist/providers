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
    agent_card: conformant
    agent_skills: partial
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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 80
  human_in_the_loop: 0
  name: Blue Reacher Agentic Access
  operation_count: 134
  slug: bluereacher-com-agentic-access
  summary_line: 134 operations · 80 acting
api_count: 2
apis:
- baseURL: https://api.bluereacher.com
  baseurl_source: declared
  description: REST API for sending iMessage/RCS/SMS messages and managing contacts, conversations, calls, lines, workspaces, workflows and AI agents, authenticated with OAuth 2.0 access tokens.
  name: Blue Reacher API
  slug: blue-reacher-api
- baseURL: https://api.bluereacher.com/v1
  baseurl_source: declared
  description: The v1 API-key surface described alongside the remote MCP server, covering sends, status, conversations, contacts, devices and lines.
  name: Blue Reacher Agent API (MCP surface)
  slug: blue-reacher-agent-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/bluereacher-com/capabilities/bluereacher-com-capability-edges.yml
  title: Blue Reacher Business Capability Map
  type: CapabilityMap
  url: capabilities/bluereacher-com-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/bluereacher-com/integrations/bluereacher-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bluereacher-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/bluereacher-com/agentic-access/bluereacher-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bluereacher-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bluereacher-com/rate-limits/bluereacher-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bluereacher-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bluereacher-com/plans/bluereacher-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bluereacher-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bluereacher-com/rules/bluereacher-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bluereacher-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bluereacher-com/json-ld/bluereacher-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bluereacher-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/bluereacher-com/vocabulary/bluereacher-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bluereacher-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bluereacher-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bluereacher-com/data-model/bluereacher-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bluereacher-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/bluereacher-com/conventions/bluereacher-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bluereacher-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://bluereacher.com/trust
- group: design
  href: https://artifacts.apis.io/bluereacher-com/errors/bluereacher-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bluereacher-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bluereacher-com/conformance/bluereacher-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bluereacher-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bluereacher-com/llms/bluereacher-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bluereacher-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bluereacher-com/a2a/bluereacher-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bluereacher-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/bluereacher-com/mcp/bluereacher-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bluereacher-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/bluereacher-com/well-known/bluereacher-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bluereacher-com-security.txt
- group: auth
  href: https://artifacts.apis.io/bluereacher-com/well-known/bluereacher-com-billing-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bluereacher-com-billing-security.txt
- group: agent
  href: https://artifacts.apis.io/bluereacher-com/well-known/bluereacher-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bluereacher-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bluereacher-com/hosts/bluereacher-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluereacher-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bluereacher-com/vendors/bluereacher-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bluereacher-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://bluereacher.com/security
- group: auth
  href: https://artifacts.apis.io/bluereacher-com/authentication/bluereacher-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bluereacher-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://bluereacher.com
- group: auth
  href: https://artifacts.apis.io/bluereacher-com/security/bluereacher-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bluereacher-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bluereacher-com/security/bluereacher-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bluereacher-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bluereacher-com/security/bluereacher-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluereacher-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bluereacher.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bluereacher.com/docs/api-reference/overview
- group: company
  title: ''
  type: Blog
  url: https://bluereacher.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bluereacher.com/docs/guides/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://bluereacher.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bluereacher.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bluereacher.com/terms
- group: design
  title: ''
  type: Webhooks
  url: https://bluereacher.com/features/webhooks-and-api
- group: start
  title: ''
  type: SignUp
  url: https://app.bluereacher.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Blue-Reacher
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bluereacher.com/.well-known/agent-skills/index.json
created: '2026-11-27'
description: 'Blue Reacher is a B2B iMessage platform for sales teams: dedicated iMessage lines with RCS/SMS fallback, FaceTime calling, sequences, scheduled and group messaging, CRM integrations, and a REST API plus a remote MCP server for sending messages, managing contacts, conversations, lines, calls, workspaces and AI agents.'
image: https://bluereacher.com/opengraph-image?03af5767afa05a4d
json_schemas:
- name: Message
  property_count: 8
  slug: bluereacher-com-message
jsonld:
- class_count: 2
  name: Bluereacher Com Context
  property_count: 9
  slug: bluereacher-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.bluereacher.com requiring an API key; 8 tools listed.
  name: Blue Reacher MCP server
  slug: blue-reacher-mcp-server
modified: '2026-11-27'
name: Blue Reacher
nav: Providers
network: true
overview: 'Blue Reacher publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network, including Agent API (MCP surface), and 1 more. Tagged areas include Company, Messaging, I Message, SMS, and Sales.


  The Blue Reacher catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Blue Reacher''s developer surface includes authentication, documentation, API reference, engineering blog, getting-started guide, pricing, signup flow, and 32 more developer resources.'
plans:
- name: Blue Reacher Plans Pricing
  plan_count: 5
  slug: bluereacher-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: Blue Reacher Rate Limits
  slug: bluereacher-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Blue Reacher API Rules
  rule_count: 63
  severity_counts:
    error: 49
    hint: 0
    info: 6
    warn: 8
  slug: bluereacher-com-rules
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 20.4
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 55.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.21
  coverage:
    artifact_dirs: 26
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 67.1
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Blue Reacher Authentication
  slug: bluereacher-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Blue Reacher Domain Security
  slug: bluereacher-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Blue Reacher Vulnerability Disclosure
  slug: bluereacher-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Blue Reacher Trust Center
  slug: bluereacher-com-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA, GDPR
skill_count: 2
skills:
- name: bluereacher-manage-contacts
  slug: bluereacher-com-manage-contacts
  url: https://artifacts.apis.io/bluereacher-com/skills/bluereacher-com-manage-contacts.md
- name: bluereacher-send-message
  slug: bluereacher-com-send-message
  url: https://artifacts.apis.io/bluereacher-com/skills/bluereacher-com-send-message.md
slug: bluereacher-com
tags:
- Company
- Messaging
- I Message
- SMS
- Sales
- CRM
- MCP
website: https://bluereacher.com
---

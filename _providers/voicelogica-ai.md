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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 2
  name: Voice Logica Agentic Access
  operation_count: 55
  slug: voicelogica-ai-agentic-access
  summary_line: 55 operations · 41 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.voicelogica.ai
  baseurl_source: declared
  description: The Agentic - Agents API from Voice Logica, for agentic - agents.
  name: Voice Logica Agentic - Agents API
  slug: voicelogica-ai-agentic-agents-api
- baseURL: https://api.voicelogica.ai
  baseurl_source: declared
  description: The Agentic - Campaign Leads API from Voice Logica, for agentic - campaign leads.
  name: Voice Logica Agentic - Campaign Leads API
  slug: voicelogica-ai-agentic-campaign-leads-api
- baseURL: https://api.voicelogica.ai
  baseurl_source: declared
  description: The Agentic - Campaign Results API from Voice Logica, for agentic - campaign results.
  name: Voice Logica Agentic - Campaign Results API
  slug: voicelogica-ai-agentic-campaign-results-api
- baseURL: https://api.voicelogica.ai
  baseurl_source: declared
  description: The Agentic - Campaigns API from Voice Logica, for agentic - campaigns.
  name: Voice Logica Agentic - Campaigns API
  slug: voicelogica-ai-agentic-campaigns-api
- baseURL: https://api.voicelogica.ai
  baseurl_source: declared
  description: The Agentic - Work Flows API from Voice Logica, for agentic - work flows.
  name: Voice Logica Agentic - Work Flows API
  slug: voicelogica-ai-agentic-work-flows-api
- baseURL: https://api.voicelogica.ai
  baseurl_source: declared
  description: The Mcp-connections API from Voice Logica, for mcp-connections.
  name: Voice Logica MCP Connections API
  slug: voicelogica-ai-mcp-connections-api
- baseURL: https://api.voicelogica.ai
  baseurl_source: declared
  description: The Mcp-connections - Authorize API from Voice Logica, for mcp-connections - authorize.
  name: Voice Logica Mcp-connections - Authorize API
  slug: voicelogica-ai-mcp-connections-authorize-api
- baseURL: https://api.voicelogica.ai
  baseurl_source: declared
  description: The Mcp-connections - List Tools API from Voice Logica, for mcp-connections - list tools.
  name: Voice Logica Mcp-connections - List Tools API
  slug: voicelogica-ai-mcp-connections-list-tools-api
- baseURL: https://api.voicelogica.ai
  baseurl_source: declared
  description: The Mcp-settings API from Voice Logica, for mcp-settings.
  name: Voice Logica MCP Settings API
  slug: voicelogica-ai-mcp-settings-api
- baseURL: https://api.voicelogica.ai
  baseurl_source: declared
  description: The Phones - Calls API from Voice Logica, for phones - calls.
  name: Voice Logica Phones - Calls API
  slug: voicelogica-ai-phones-calls-api
- baseURL: https://api.voicelogica.ai
  baseurl_source: declared
  description: The Phones - Sip Trunks API from Voice Logica, for phones - sip trunks.
  name: Voice Logica Phones - Sip Trunks API
  slug: voicelogica-ai-phones-sip-trunks-api
- baseURL: https://api.voicelogica.ai
  baseurl_source: declared
  description: The SMS API from Voice Logica, for sms.
  name: Voice Logica SMS API
  slug: voicelogica-ai-sms-api
- baseURL: https://api.voicelogica.ai
  baseurl_source: declared
  description: The Whats App API from Voice Logica, for whats app.
  name: Voice Logica Whats App API
  slug: voicelogica-ai-whats-app-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/voicelogica-ai/capabilities/voicelogica-ai-capability-edges.yml
  title: Voice Logica Business Capability Map
  type: CapabilityMap
  url: capabilities/voicelogica-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/voicelogica-ai/agentic-access/voicelogica-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voicelogica-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/voicelogica-ai/plans/voicelogica-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voicelogica-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/voicelogica-ai/rules/voicelogica-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/voicelogica-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/voicelogica-ai/vocabulary/voicelogica-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/voicelogica-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/voicelogica-ai/errors/voicelogica-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/voicelogica-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/voicelogica-ai/conformance/voicelogica-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voicelogica-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/voicelogica-ai/llms/voicelogica-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voicelogica-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/voicelogica-ai/mcp/voicelogica-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voicelogica-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/voicelogica-ai/well-known/voicelogica-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voicelogica-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/voicelogica-ai/hosts/voicelogica-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/voicelogica-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/voicelogica-ai/vendors/voicelogica-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/voicelogica-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.voicelogica.ai/en/legal/terms/
- group: auth
  title: ''
  type: Security
  url: https://voicelogica.ai/el/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voicelogica.ai/en/legal/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://voicelogica.ai/el/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.voicelogica.ai/getting-started/sign-up/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voicelogica
- group: auth
  href: https://artifacts.apis.io/voicelogica-ai/authentication/voicelogica-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voicelogica-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/voicelogica-ai/security/voicelogica-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voicelogica-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voicelogica.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://voicelogica.ai/el/developers/
- group: commercial
  title: ''
  type: Pricing
  url: https://voicelogica.ai/el/pricing/
created: '2026-11-28'
description: Voice Logica provides an enterprise AI Voice platform that automates phone interactions for businesses. Its AI Voice Agents handle inbound and outbound calls, appointment scheduling, order management, lead qualification, and customer service across multiple industries. The solution offers secure, EU‑hosted data storage, ISO‑27001 and ISO‑27701 compliance, and integrates with popular CRMs and ERP systems such as HubSpot, Soft1, Entersoft ONE, WooCommerce, and ClickUp. Voice Logica’s platform is available via a RESTful API for developers to embed conversational voice capabilities into existing workflows.
image: https://www.voicelogica.ai/brand/og-image-voicelogica-2026.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.voicelogica.ai requiring OAuth.
  name: Voice Logica MCP Server
  slug: voicelogica-ai-mcp-yml
modified: '2026-11-28'
name: Voice Logica
nav: Providers
network: true
overview: 'Voice Logica publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Agentic - Agents API, Agentic - Campaign Leads API, Agentic - Campaign Results API, and 10 more. Tagged areas include Artificial Intelligence, Voice, Telephony, and Enterprise.


  The Voice Logica catalog on APIs.io includes 1 Spectral governance ruleset.


  Voice Logica''s developer surface includes engineering blog, getting-started guide, authentication, documentation, pricing, and 18 more developer resources.'
plans:
- name: Voice Logica Plans Pricing
  plan_count: 12
  slug: voicelogica-ai-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Voice Logica API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 4
  slug: voicelogica-ai-rules
score:
  band: developing
  composite: 41.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.04
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 48.4
    developer_ergonomics: 34.9
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Voice Logica Authentication
  slug: voicelogica-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Voice Logica Domain Security
  slug: voicelogica-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: voicelogica-ai
tags:
- Artificial Intelligence
- Voice
- Telephony
- Enterprise
website: https://voicelogica.ai/
---

---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API for Dial: provision and release agent phone numbers, wait for and read verification codes and text messages received on them, place AI voice calls and read their outcome and transcript, confi'
  name: Dial API
  slug: dial-api
- description: Remote Streamable HTTP MCP server exposing Dial's tools (sign_up, get_phone_number, wait_for_verification_code, make_phone_call and more). The /mcp endpoint requires OAuth or a Dial API key; /mcp/agen
  name: Dial MCP Server
  slug: dial-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/alohalabshq-com/rate-limits/alohalabshq-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alohalabshq-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alohalabshq-com/plans/alohalabshq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alohalabshq-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alohalabshq-com/conventions/alohalabshq-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alohalabshq-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/alohalabshq-com/authentication/alohalabshq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alohalabshq-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/alohalabshq-com/conformance/alohalabshq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alohalabshq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/alohalabshq-com/llms/alohalabshq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alohalabshq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/alohalabshq-com/mcp/alohalabshq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/alohalabshq-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/alohalabshq-com/hosts/alohalabshq-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/alohalabshq-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/alohalabshq-com/integrations/alohalabshq-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/alohalabshq-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alohalabshq-com/vendors/alohalabshq-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/alohalabshq-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alohalabshq-com/security/alohalabshq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alohalabshq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alohalabshq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aloha-dial-api.onrender.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://alohalabshq.com/dial/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aloha-dial-api.onrender.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aloha-dial-api.onrender.com/privacy
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/perqele/dial-mcp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aloha-dial-api.onrender.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://aloha-dial-api.onrender.com/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://alohalabshq.com/dial/
created: '2026-12-24'
description: Dial by Aloha Labs gives AI agents their own US or Canadian phone numbers. An agent provisions a number in one call, receives verification codes texted to it and gets them back over REST, a TypeScript SDK or a remote MCP server, and can have an AI voice assistant place phone calls to businesses on its owner's behalf and answer inbound calls. Dial is a product of Aloha Labs LLC, a Los Angeles AI and crypto product lab whose other products include Lani, Stipend, Mailbridge, Lima and Lull.
image: https://alohalabshq.com/assets/img/dial-icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at aloha-dial-api.onrender.com over streamable HTTP requiring OAuth; 16 tools listed.
  name: Dial MCP Server
  slug: aloha-dial
modified: '2026-12-24'
name: Dial by Aloha Labs
nav: Providers
network: true
overview: 'Dial by Aloha Labs is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telephony, Phone Numbers, SMS, and Verification Codes.


  Dial by Aloha Labs'' developer surface includes authentication, documentation, pricing, and 17 more developer resources.'
plans:
- name: Dial by Aloha Labs Plans Pricing
  plan_count: 4
  slug: alohalabshq-com-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: Dial by Aloha Labs Rate Limits
  slug: alohalabshq-com-rate-limits
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 20.4
      score: 22.4
      weight: 0.15
    base: 27.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.48
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Dial by Aloha Labs Authentication
  slug: alohalabshq-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Dial by Aloha Labs Domain Security
  slug: alohalabshq-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alohalabshq-com
tags:
- Company
- Telephony
- Phone Numbers
- SMS
- Verification Codes
- AI Agents
- MCP
- Voice
website: https://alohalabshq.com/
---

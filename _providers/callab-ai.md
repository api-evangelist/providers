---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Callab AI's REST API, documented at docs.callab.ai/api-reference, is organized around REST principles with predictable resource-oriented URLs, standard HTTP verbs, and standard HTTP response codes for
  name: Callab AI API
  slug: api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://callab.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.callab.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.callab.ai/api-reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.callab.ai/api-reference/introduction
- group: company
  title: ''
  type: Blog
  url: https://callab.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://callab.ai/terms-of-service/non-eaa
- group: start
  title: ''
  type: SignUp
  url: https://app.callab.ai
- group: start
  title: ''
  type: Login
  url: https://app.callab.ai
- group: operate
  title: ''
  type: Support
  url: https://callab.ai/book-meeting
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/callabai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/callab_ai
- group: design
  href: https://artifacts.apis.io/callab-ai/conformance/callab-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/callab-ai-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://callab.ai
- group: auth
  href: https://artifacts.apis.io/callab-ai/security/callab-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/callab-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/callab-ai/well-known/callab-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/callab-ai-well-known.yml
- group: agent
  title: Callab AI Docs MCP Server
  type: MCPServer
  url: https://docs.callab.ai/mcp
- group: agent
  href: https://artifacts.apis.io/callab-ai/llms/callab-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/callab-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/callab-ai/compliance/callab-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/callab-ai-compliance.yml
created: '2026-07-17'
description: Callab AI, built by Clusterlabs, is a cloud-based voice AI platform that connects directly to legacy on-premises PBX/SBC telephony (Cisco UCM, Mitel, FreeSWITCH) via SIP trunk integration, routing calls to AI voice agents with no rip-and-replace migration. The platform automates up to 70% of inbound and outbound call volume across support, sales, and scheduling, with no-code agent building, live human supervision and takeover, semantic knowledge bases, post-call transcription and sentiment analysis, CRM data extraction, and batch outbound campaigns. Callab AI exposes a REST API at docs.callab.ai for programmatic control of agents and calls. A Y Combinator Spring 2026 company founded in 2024, it serves hospitality, logistics, retail, and property management across three continents.
image: https://framerusercontent.com/images/FI3habKVoti5uJ32Q7ktHORE8U.png
layout: provider
mcp_servers:
- description: Hosted, OAuth-protected docs-search MCP server (scope mcp:search).
  name: Callab AI Docs MCP Server
  slug: callab-ai-docs-mcp-server
modified: '2026-07-18'
name: Callab AI
nav: Providers
network: true
overview: 'Callab AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Voice AI, Conversational AI, Telephony, Contact Center, and SIP.


  Callab AI''s developer surface includes documentation, API reference, engineering blog, signup flow, support, and 13 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 17.9
      score: 17.0
      weight: 0.15
    base: 12.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/callab-ai/callab-ai-2026-07-25T204336.png
security:
- kind: domain-security
  name: Callab AI Domain Security
  slug: callab-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: callab-ai
tags:
- Voice AI
- Conversational AI
- Telephony
- Contact Center
- SIP
- Voice Agents
- Call Automation
- PBX
- Customer Service
- AI Agents
website: https://callab.ai
---

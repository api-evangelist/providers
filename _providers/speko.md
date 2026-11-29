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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: Speko Agentic Access
  operation_count: 40
  slug: speko-agentic-access
  summary_line: 40 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.speko.dev
  baseurl_source: declared
  description: The Agents API from Speko — 2 operation(s) for agents.
  name: Speko Agents API
  slug: speko-agents-api
- baseURL: https://api.speko.dev
  baseurl_source: declared
  description: The Providers API from Speko — 1 operation(s) for providers.
  name: Speko Providers API
  slug: speko-providers-api
- baseURL: https://api.speko.dev
  baseurl_source: declared
  description: The Telephony API from Speko — 22 operation(s) for telephony.
  name: Speko Telephony API
  slug: speko-telephony-api
- baseURL: https://api.speko.dev
  baseurl_source: declared
  description: The Voice API from Speko — 8 operation(s) for voice.
  name: Speko Voice API
  slug: speko-voice-api
artifact_total: 19
asyncapis:
- description: ''
  name: Speko Webhooks
  slug: speko-webhooks
collections:
- collection_type: open
  name: Speko Agents API
  slug: open-speko-agents-api
- collection_type: open
  name: Speko Agents Providers API
  slug: open-speko-providers-api
- collection_type: open
  name: Speko Agents Telephony API
  slug: open-speko-telephony-api
- collection_type: open
  name: Speko Agents Voice API
  slug: open-speko-voice-api
common:
- group: commercial
  href: https://artifacts.apis.io/speko/plans/speko-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/speko-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://speko.dev
- group: other
  href: https://artifacts.apis.io/speko/overlays/speko-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/speko-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.speko.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.speko.dev
- group: docs
  title: ''
  type: APIReference
  url: https://docs.speko.dev/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.speko.dev/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://speko.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://platform.speko.dev/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://speko.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://speko.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://speko.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpekoAI
- group: operate
  title: ''
  type: StatusPage
  url: https://status.speko.ai
- group: operate
  title: ''
  type: Support
  url: mailto:founders@speko.ai
- group: agent
  href: https://artifacts.apis.io/speko/mcp/speko-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/speko-mcp.yml
- group: build
  href: https://artifacts.apis.io/speko/packages/speko-packages.yml
  title: ''
  type: Packages
  url: packages/speko-packages.yml
- group: build
  href: https://artifacts.apis.io/speko/packages/speko-packages.yml
  title: ''
  type: SDKs
  url: packages/speko-packages.yml
- group: agent
  href: https://artifacts.apis.io/speko/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/speko/lifecycle/speko-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/speko-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/speko/conformance/speko-conformance.yml
  title: ''
  type: Conformance
  url: conformance/speko-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://speko.ai/
- group: auth
  href: https://artifacts.apis.io/speko/authentication/speko-authentication.yml
  title: ''
  type: Authentication
  url: authentication/speko-authentication.yml
- group: agent
  href: https://artifacts.apis.io/speko/agentic-access/speko-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/speko-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/speko/security/speko-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speko-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/speko/terms/speko-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/speko-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/speko/privacy/speko-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/speko-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/speko/eligibility/speko-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/speko-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/speko/data-license/speko-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/speko-data-license.yml
created: '2026-07-17'
description: Speko is a voice-AI gateway - "one API for the whole voice stack." It continuously benchmarks speech-to-text, LLM, and text-to-speech providers and routes every call to the best provider for your language, latency, and cost intent, with transparent server-side failover. Developers ship voice agents in minutes over one REST API (no provider keys required, or bring your own), deploying to phone numbers, web widgets, or one-shot transcribe/synthesize/ complete calls. Speko is a Y Combinator (S26) company based in San Francisco, founded by Beknazar Abdikamalov. The platform advertises SOC 2 Type II, HIPAA, and GDPR posture and ships TypeScript and Python SDKs, a browser SDK, a LiveKit adapter, and a hosted MCP server.
finops:
- has_sources: true
  method: derived
  name: Speko Finops
  primary_unit: cent on provider rate
  service_category: ''
  slug: speko-finops
  template: false
image: https://speko.ai/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.speko.ai over HTTP.
  name: Speko MCP Server
  slug: speko
modified: '2026-09-16'
name: Speko
nav: Providers
network: true
overview: 'Speko publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agents API, Providers API, Telephony API, and 1 more. Tagged areas include Voice, Voice AI, Speech-to-Text, Text-to-Speech, and LLM.


  The Speko catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Speko''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, support, and 22 more developer resources.'
plans:
- name: Speko Plans Pricing
  plan_count: 4
  slug: speko-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Speko API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 10
  slug: speko-rules
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 17.9
      score: 21.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.02
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 65.0
    developer_ergonomics: 66.1
    discoverability: 75.0
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 60.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/speko/speko-2026-08-17T082025.png
security:
- kind: authentication
  name: Speko Authentication
  slug: speko-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Speko Domain Security
  slug: speko-domain-security
  summary_line: TLSv1.3
skill_count: 3
skills:
- name: Create a voice agent and start a browser session
  slug: speko-create-agent-and-session
- name: Transcribe, complete, and synthesize with automatic provider routing
  slug: speko-one-shot-voice
- name: Place an outbound phone call and pull the call report
  slug: speko-outbound-phone-call
slug: speko
tags:
- Voice
- Voice AI
- Speech-to-Text
- Text-to-Speech
- LLM
- Telephony
- API Gateway
- Conversational AI
- Developer Tools
- AI Infrastructure
website: https://speko.dev
---

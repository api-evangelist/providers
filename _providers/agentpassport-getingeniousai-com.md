---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Agent Passport (Ingenious AI) Agentic Access
  operation_count: 5
  slug: agentpassport-getingeniousai-com-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://agentpassport.getingeniousai.com
  baseurl_source: declared
  description: The Lookup API from Agent Passport (Ingenious AI), part of the Know-Your-Agent registry contract published at agentpassport.getingeniousai.com/openapi.json, covering lookup for registered AI agent pas
  name: Agent Passport (Ingenious AI) Lookup API
  slug: agentpassport-getingeniousai-com-lookup-api
- baseURL: https://agentpassport.getingeniousai.com
  baseurl_source: declared
  description: The Passports API from Agent Passport (Ingenious AI), part of the Know-Your-Agent registry contract published at agentpassport.getingeniousai.com/openapi.json, covering passports for registered AI age
  name: Agent Passport (Ingenious AI) Passports API
  slug: agentpassport-getingeniousai-com-passports-api
- baseURL: https://agentpassport.getingeniousai.com
  baseurl_source: declared
  description: The Reports API from Agent Passport (Ingenious AI), part of the Know-Your-Agent registry contract published at agentpassport.getingeniousai.com/openapi.json, covering reports for registered AI agent p
  name: Agent Passport (Ingenious AI) Reports API
  slug: agentpassport-getingeniousai-com-reports-api
- baseURL: https://agentpassport.getingeniousai.com
  baseurl_source: declared
  description: The Usage API from Agent Passport (Ingenious AI), part of the Know-Your-Agent registry contract published at agentpassport.getingeniousai.com/openapi.json, covering usage for registered AI agent passp
  name: Agent Passport (Ingenious AI) Usage API
  slug: agentpassport-getingeniousai-com-usage-api
- baseURL: https://agentpassport.getingeniousai.com
  baseurl_source: declared
  description: The Verify API from Agent Passport (Ingenious AI), part of the Know-Your-Agent registry contract published at agentpassport.getingeniousai.com/openapi.json, covering verify for registered AI agent pas
  name: Agent Passport (Ingenious AI) Verify API
  slug: agentpassport-getingeniousai-com-verify-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/capabilities/agentpassport-getingeniousai-com-capability-edges.yml
  title: Agent Passport (Ingenious AI) Business Capability Map
  type: CapabilityMap
  url: capabilities/agentpassport-getingeniousai-com-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/authentication/agentpassport-getingeniousai-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentpassport-getingeniousai-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/agentic-access/agentpassport-getingeniousai-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentpassport-getingeniousai-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/plans/agentpassport-getingeniousai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentpassport-getingeniousai-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/rules/agentpassport-getingeniousai-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agentpassport-getingeniousai-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/json-ld/agentpassport-getingeniousai-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentpassport-getingeniousai-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/vocabulary/agentpassport-getingeniousai-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentpassport-getingeniousai-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/data-model/agentpassport-getingeniousai-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentpassport-getingeniousai-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/errors/agentpassport-getingeniousai-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentpassport-getingeniousai-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/conformance/agentpassport-getingeniousai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentpassport-getingeniousai-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/llms/agentpassport-getingeniousai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentpassport-getingeniousai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/well-known/agentpassport-getingeniousai-com-breachhunter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentpassport-getingeniousai-com-breachhunter-security.txt
- group: auth
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/well-known/agentpassport-getingeniousai-com-authgateway-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentpassport-getingeniousai-com-authgateway-security.txt
- group: agent
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/well-known/agentpassport-getingeniousai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentpassport-getingeniousai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/hosts/agentpassport-getingeniousai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentpassport-getingeniousai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/vendors/agentpassport-getingeniousai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentpassport-getingeniousai-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://agentpassport.getingeniousai.com/security
- group: start
  title: ''
  type: Login
  url: https://agentpassport.getingeniousai.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://agentpassport.getingeniousai.com/guides/identity-for-onboarding-and-kyc-agents
- group: auth
  href: https://artifacts.apis.io/agentpassport-getingeniousai-com/security/agentpassport-getingeniousai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentpassport-getingeniousai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentpassport.getingeniousai.com
- group: docs
  title: ''
  type: Documentation
  url: https://agentpassport.getingeniousai.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://agentpassport.getingeniousai.com/guides/identity-for-onboarding-and-kyc-agents
- group: operate
  title: ''
  type: Support
  url: https://agentpassport.getingeniousai.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://agentpassport.getingeniousai.com/signup
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/ingeniousai/workspace/agent-passport
- group: commercial
  title: ''
  type: Pricing
  url: https://agentpassport.getingeniousai.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentpassport.getingeniousai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentpassport.getingeniousai.com/privacy
created: '2026-11-17'
description: Agent Passport (Ingenious AI) provides a Know‑Your‑Agent registry for AI agents, allowing operators to register agents, prove domain control, and receive Ed25519‑signed passports. Verifiers can query the public API to validate an agent’s identity and status. The service offers free basic passports and paid plans for multiple agents, higher quota, and support. It aims to standardize agent identity verification for merchants, gateways, and platforms.
image: https://agentpassport.getingeniousai.com/static/hub-master.jpg
jsonld:
- class_count: 4
  name: Agentpassport Getingeniousai Com Context
  property_count: 10
  slug: agentpassport-getingeniousai-com-context
layout: provider
modified: '2026-12-04'
name: Agent Passport (Ingenious AI)
nav: Providers
network: true
overview: 'Agent Passport (Ingenious AI) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Lookup API, Passports API, Reports API, and 2 more. Tagged areas include Company, Artificial Intelligence, Identity, Registry, and Verification.


  The Agent Passport (Ingenious AI) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agent Passport (Ingenious AI)''s developer surface includes authentication, getting-started guide, documentation, support, signup flow, pricing, and 23 more developer resources.'
plans:
- name: Agent Passport (Ingenious AI) Plans Pricing
  plan_count: 3
  slug: agentpassport-getingeniousai-com-plans-pricing
- name: Agent Passport (Ingenious AI) Plans
  plan_count: 4
  slug: agentpassport-getingeniousai-com-plans
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Agent Passport (Ingenious AI) API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: agentpassport-getingeniousai-com-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.27
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.5
    developer_ergonomics: 39.5
    discoverability: 91.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentpassport-getingeniousai-com/agentpassport-getingeniousai-com-2026-12-08T091755.png
security:
- kind: authentication
  name: Agent Passport (Ingenious AI) Authentication
  slug: agentpassport-getingeniousai-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Agent Passport (Ingenious AI) Domain Security
  slug: agentpassport-getingeniousai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agentpassport-getingeniousai-com
tags:
- Company
- Artificial Intelligence
- Identity
- Registry
- Verification
website: https://agentpassport.getingeniousai.com
---

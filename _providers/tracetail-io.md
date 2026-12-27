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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: tracetail-io Agentic Access
  operation_count: 8
  slug: tracetail-io-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://tracetail.io
  baseurl_source: declared
  description: What the browser SDK calls.
  name: tracetail-io Identification API
  phrasing_intents:
  - id: identify
    intent: Register a visitor identification
    question: How do I send a visitor fingerprint to TraceTail for identification?
  - id: identifyDetailed
    intent: Register an identification with risk assessment
    question: Can I send a visitor ID along with the risk assessment?
  phrasing_ops: 2
  slug: tracetail-io-identification-api
- baseURL: https://tracetail.io
  baseurl_source: declared
  description: What a customer's backend calls to verify identifications, with a secret server key.
  name: tracetail-io Server API
  phrasing_intents:
  - id: getIdentification
    intent: Look up a visitor identification request
    question: How do I verify a visitor ID a browser sent me?
  - id: getVisitor
    intent: Look up a visitor
    question: When did my account first and last see a visitor?
  phrasing_ops: 2
  slug: tracetail-io-server-api-api
- baseURL: https://tracetail.io
  baseurl_source: declared
  conformant_ops: 2
  description: Health and first-party proxy checks.
  name: tracetail-io Service API
  phrasing_intents:
  - id: getProxyStatus
    intent: Check whether a first-party proxy is accepted
    question: Is my first-party proxy secret accepted by TraceTail?
  - id: getHealth
    intent: Check the API health
    question: Is the TraceTail API up?
  phrasing_ops: 2
  slug: tracetail-io-service-api
- baseURL: https://tracetail.io
  baseurl_source: declared
  description: 'How an AI agent gets API keys for the person it works for: a link they open to sign in and add a card or continue without a card.'
  name: tracetail-io Setup links API
  phrasing_intents:
  - id: createSetupLink
    intent: Create a setup link for a person
    question: How do I give someone a link to set up API keys for my domains?
  - id: checkSetupLink
    intent: Check a setup link
    question: Has the person finished setting up their API keys?
  phrasing_ops: 2
  slug: tracetail-io-setup-links-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/tracetail-io/agentic-access/tracetail-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tracetail-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tracetail-io/rate-limits/tracetail-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tracetail-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tracetail-io/plans/tracetail-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tracetail-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tracetail-io/rules/tracetail-io-rules.yml
  title: ''
  type: Spectral
  url: rules/tracetail-io-rules.yml
- group: design
  href: https://artifacts.apis.io/tracetail-io/json-ld/tracetail-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tracetail-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/tracetail-io/vocabulary/tracetail-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tracetail-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tracetail-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tracetail-io/data-model/tracetail-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tracetail-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/tracetail-io/conventions/tracetail-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tracetail-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/tracetail-io/conventions/tracetail-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tracetail-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tracetail-io/security/tracetail-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tracetail-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tracetail-io/authentication/tracetail-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tracetail-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/tracetail-io/errors/tracetail-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tracetail-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tracetail-io/conformance/tracetail-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tracetail-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tracetail-io/llms/tracetail-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tracetail-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/tracetail-io/mcp/tracetail-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tracetail-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tracetail-io/well-known/tracetail-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tracetail-io-security.txt
- group: agent
  href: https://artifacts.apis.io/tracetail-io/well-known/tracetail-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tracetail-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/tracetail-io/hosts/tracetail-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tracetail-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tracetail-io/vendors/tracetail-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tracetail-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/tracetail-io/packages/tracetail-io-packages.yml
  title: ''
  type: SDKs
  url: packages/tracetail-io-packages.yml
- group: build
  href: https://artifacts.apis.io/tracetail-io/packages/tracetail-io-packages.yml
  title: ''
  type: Packages
  url: packages/tracetail-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://tracetail.io/status
- group: auth
  href: https://artifacts.apis.io/tracetail-io/security/tracetail-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tracetail-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tracetail-io/security/tracetail-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tracetail-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tracetail.io/
- group: docs
  title: ''
  type: Documentation
  url: https://tracetail.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://tracetail.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://tracetail.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tracetail.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tracetail.io/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://tracetail.io/auth
- group: commercial
  href: https://artifacts.apis.io/tracetail-io/terms/tracetail-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tracetail-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tracetail-io/privacy/tracetail-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tracetail-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tracetail-io/eligibility/tracetail-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tracetail-io-eligibility.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://tracetail.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://tracetail.io/.well-known/skills/index.json
created: '2026-10-31'
description: TraceTail provides a browser fingerprinting API that identifies returning visitors without cookies or local storage. It turns over 40 browser signals into a stable visitor ID that remains consistent across normal and incognito windows. The service offers 1,000 free requests each month, enabling developers to recognize users reliably while respecting privacy.
finops:
- has_sources: true
  method: derived
  name: tracetail-io Finops
  primary_unit: ''
  service_category: ''
  slug: tracetail-io-finops
  template: true
image: https://tracetail.io/favicon.svg
json_schemas:
- name: DetailedIdentification
  property_count: 8
  slug: tracetail-io-detailed-identification
- name: Health
  property_count: 4
  slug: tracetail-io-health
- name: IdentificationRequest
  property_count: 4
  slug: tracetail-io-identification-request
- name: Identification
  property_count: 6
  slug: tracetail-io-identification
- name: ProxyStatus
  property_count: 0
  slug: tracetail-io-proxy-status
- name: ServerIdentification
  property_count: 14
  slug: tracetail-io-server-identification
- name: SetupLink
  property_count: 9
  slug: tracetail-io-setup-link
- name: Visitor
  property_count: 9
  slug: tracetail-io-visitor
jsonld:
- class_count: 8
  name: Tracetail Io Context
  property_count: 35
  slug: tracetail-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at tracetail.io.
  name: tracetail-io MCP Server
  slug: tracetail-io-mcp-yml
modified: '2026-10-31'
name: tracetail-io
nav: Providers
network: true
overview: 'tracetail-io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Identification API, Server API, Service API, and 1 more. Tagged areas include Browser Fingerprinting, Privacy, Analytics, and Device Identification.


  The tracetail-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  tracetail-io''s developer surface includes authentication, documentation, pricing, engineering blog, signup flow, and 32 more developer resources.'
plans:
- name: tracetail-io Plans Pricing
  plan_count: 2
  slug: tracetail-io-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: tracetail-io Rate Limits
  slug: tracetail-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: tracetail-io API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 3
    warn: 1
  slug: tracetail-io-rules
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.18
  coverage:
    artifact_dirs: 41
    catalog_earned: 73.8
    catalog_earned_first_party: 16.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 36.5
    discoverability: 76.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tracetail-io/tracetail-io-2026-11-03T144943.png
security:
- kind: authentication
  name: tracetail-io Authentication
  slug: tracetail-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: tracetail-io Domain Security
  slug: tracetail-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: tracetail-io Vulnerability Disclosure
  slug: tracetail-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: tracetail-io-identify
  slug: tracetail-io-identify-skill
  url: https://artifacts.apis.io/tracetail-io/skills/tracetail-io-identify-skill.md
slug: tracetail-io
tags:
- Browser Fingerprinting
- Privacy
- Analytics
- Device Identification
website: https://tracetail.io/
---

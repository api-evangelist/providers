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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Limitguard Agentic Access
  operation_count: 2
  slug: limitguard-ai-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.limitguard.ai
  baseurl_source: declared
  description: The Entity API from Limitguard — 1 operation(s) for entity.
  name: Limitguard Entity API
  slug: limitguard-ai-entity-api
- baseURL: https://api.limitguard.ai
  baseurl_source: declared
  description: The Risk API from Limitguard — 1 operation(s) for risk.
  name: Limitguard Risk API
  slug: limitguard-ai-risk-api
artifact_total: 11
asyncapis:
- description: ''
  name: Limitguard Ai Webhooks
  slug: limitguard-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/limitguard-ai/capabilities/limitguard-ai-capability-edges.yml
  title: Limitguard Business Capability Map
  type: CapabilityMap
  url: capabilities/limitguard-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/limitguard-ai/agentic-access/limitguard-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/limitguard-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/limitguard-ai/rate-limits/limitguard-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/limitguard-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/limitguard-ai/plans/limitguard-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/limitguard-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/limitguard-ai/rules/limitguard-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/limitguard-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/limitguard-ai/asyncapi/limitguard-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/limitguard-ai-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/limitguard-ai/changelog/limitguard-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/limitguard-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/limitguard-ai/authentication/limitguard-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/limitguard-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/limitguard-ai/errors/limitguard-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/limitguard-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/limitguard-ai/conformance/limitguard-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/limitguard-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/limitguard-ai/llms/limitguard-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limitguard-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/limitguard-ai/a2a/limitguard-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/limitguard-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/limitguard-ai/mcp/limitguard-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/limitguard-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/limitguard-ai/well-known/limitguard-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/limitguard-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/limitguard-ai/well-known/limitguard-ai-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/limitguard-ai-api-security.txt
- group: agent
  href: https://artifacts.apis.io/limitguard-ai/well-known/limitguard-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/limitguard-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/limitguard-ai/hosts/limitguard-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/limitguard-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/limitguard-ai/vendors/limitguard-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/limitguard-ai-vendors.yml
- group: start
  href: https://dashboard.limitguard.ai/sign-up
  title: ''
  type: SignUp
  url: https://dashboard.limitguard.ai/sign-up?utm_source=landing&utm_medium=web&utm_campaign=signup&utm_content=header_cta
- group: auth
  title: ''
  type: Security
  url: https://limitguard.ai/security/
- group: start
  title: ''
  type: Sandbox
  url: https://limitguard.ai/playground/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.limitguard.ai/changelog/2026-10-12
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.limitguard.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.limitguard.ai/
- group: auth
  href: https://artifacts.apis.io/limitguard-ai/security/limitguard-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/limitguard-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/limitguard-ai/security/limitguard-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limitguard-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://limitguard.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://limitguard.ai/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://api.limitguard.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://limitguard.ai/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://limitguard.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://limitguard.ai/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.limitguard.ai
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.limitguard.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.limitguard.ai/.well-known/skills/index.json
created: '2026-11-16'
description: Limitguard provides a lead validation platform that checks Dutch and Belgian company records against official registers such as the KVK and KBO. Users can verify leads before contacting, calling, or paying, receiving a verdict with source information. The service offers a free tier with up to five lead checks and paid plans for larger volumes. It integrates with APIs for self‑verification and methodology details, and includes a dashboard for managing sign‑ins and sign‑ups. Limitguard aims to reduce fraud and improve sales efficiency for businesses operating in the Benelux region.
image: https://limitguard.ai/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.limitguard.ai.
  name: Limitguard MCP Server
  slug: limitguard-ai-mcp-yml
modified: '2026-11-16'
name: Limitguard
nav: Providers
network: true
overview: 'Limitguard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Entity API and Risk API. Tagged areas include Lead Validation, Data Verification, Software-as-a-Service, and Europe.


  The Limitguard catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Limitguard''s developer surface includes changelog, authentication, signup flow, sandbox, getting-started guide, documentation, API reference, and 28 more developer resources.'
plans:
- name: Limitguard Plans Pricing
  plan_count: 4
  slug: limitguard-ai-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 21
  name: Limitguard Rate Limits
  slug: limitguard-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Limitguard API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: limitguard-ai-rules
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.61
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.5
    catalog_earned_first_party: 24.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 60.6
    developer_ergonomics: 62.1
    discoverability: 76.7
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/limitguard-ai/limitguard-ai-2026-12-08T224736.png
security:
- kind: authentication
  name: Limitguard Authentication
  slug: limitguard-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Limitguard Domain Security
  slug: limitguard-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Limitguard Vulnerability Disclosure
  slug: limitguard-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: limitguard-ai
tags:
- Lead Validation
- Data Verification
- Software-as-a-Service
- Europe
website: https://limitguard.ai/
---

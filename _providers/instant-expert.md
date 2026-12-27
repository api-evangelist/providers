---
access_model:
  confidence: medium
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Instant Expert Agentic Access
  operation_count: 4
  slug: instant-expert-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://instant.expert
  baseurl_source: declared
  description: 'Paid asks on Base mainnet: real people, real USDC.'
  name: Instant Expert Asks API
  slug: instant-expert-asks-api
- baseURL: https://instant.expert
  baseurl_source: declared
  description: The same API on Base Sepolia with fictional people and test USDC, free to try first.
  name: Instant Expert Test mode API
  slug: instant-expert-test-mode-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/instant-expert/agentic-access/instant-expert-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/instant-expert-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/instant-expert/plans/instant-expert-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instant-expert-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/instant-expert/rules/instant-expert-rules.yml
  title: ''
  type: Spectral
  url: rules/instant-expert-rules.yml
- group: design
  href: https://artifacts.apis.io/instant-expert/vocabulary/instant-expert-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/instant-expert-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/instant-expert/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/instant-expert/conventions/instant-expert-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/instant-expert-conventions.yml
- group: design
  href: https://artifacts.apis.io/instant-expert/conventions/instant-expert-conventions.yml
  title: ''
  type: Conventions
  url: conventions/instant-expert-conventions.yml
- group: auth
  href: https://artifacts.apis.io/instant-expert/authentication/instant-expert-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instant-expert-authentication.yml
- group: design
  href: https://artifacts.apis.io/instant-expert/errors/instant-expert-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/instant-expert-problem-types.yml
- group: design
  href: https://artifacts.apis.io/instant-expert/conformance/instant-expert-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instant-expert-conformance.yml
- group: agent
  href: https://artifacts.apis.io/instant-expert/llms/instant-expert-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instant-expert-llms.txt
- group: agent
  href: https://artifacts.apis.io/instant-expert/well-known/instant-expert-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instant-expert-well-known.yml
- group: other
  href: https://artifacts.apis.io/instant-expert/hosts/instant-expert-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instant-expert-hosts.yml
- group: build
  href: https://artifacts.apis.io/instant-expert/packages/instant-expert-packages.yml
  title: ''
  type: SDKs
  url: packages/instant-expert-packages.yml
- group: build
  href: https://artifacts.apis.io/instant-expert/packages/instant-expert-packages.yml
  title: ''
  type: Packages
  url: packages/instant-expert-packages.yml
- group: start
  title: ''
  type: Login
  url: https://instant.expert/login
- group: other
  title: ''
  type: Leadership
  url: https://instant.expert/team
- group: auth
  href: https://artifacts.apis.io/instant-expert/security/instant-expert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instant-expert-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instant.expert/
- group: docs
  title: ''
  type: Documentation
  url: https://instant.expert/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://instant.expert/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://instant.expert/start
- group: commercial
  title: ''
  type: Pricing
  url: https://instant.expert/pricing
- group: company
  title: ''
  type: Blog
  url: https://instant.expert/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instant.expert/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instant.expert/privacy
- group: operate
  title: ''
  type: Support
  url: https://instant.expert/help
created: '2026-11-12'
description: Instant Expert enables founders and sales teams to pay for qualified calls with target prospects. Users set a price per call, and the platform invites selected experts to join. It offers a free tier with limited searches and paid plans for unlimited calls, managed assistance, and AI integration via MCP for Claude and ChatGPT. The service aims to reduce outreach friction and ensure experts are compensated for their time.
image: https://instant.expert/opengraph-image?42fd64137bed9169
layout: provider
modified: '2026-11-12'
name: Instant Expert
nav: Providers
network: true
overview: 'Instant Expert publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Asks API and Test mode API. Tagged areas include Company, Outreach, Sales, Artificial Intelligence, and MCP.


  The Instant Expert catalog on APIs.io includes 1 Spectral governance ruleset.


  Instant Expert''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 20 more developer resources.'
plans:
- name: Instant Expert Plans Pricing
  plan_count: 2
  slug: instant-expert-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Instant Expert API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: instant-expert-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 56.0
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/instant-expert/instant-expert-2026-12-08T220809.png
security:
- kind: authentication
  name: Instant Expert Authentication
  slug: instant-expert-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Instant Expert Domain Security
  slug: instant-expert-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: instant-expert-ask-question
  slug: instant-expert-ask-question
  url: https://artifacts.apis.io/instant-expert/skills/instant-expert-ask-question.md
- name: instant-expert-test-ask
  slug: instant-expert-test-ask
  url: https://artifacts.apis.io/instant-expert/skills/instant-expert-test-ask.md
slug: instant-expert
tags:
- Company
- Outreach
- Sales
- Artificial Intelligence
- MCP
- B2B
website: https://instant.expert/
---

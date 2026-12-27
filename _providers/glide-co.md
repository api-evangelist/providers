---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Glide Agentic Access
  operation_count: 3
  slug: glide-co-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- description: MCP API providing read, write, and treasury tier tools via JSON-RPC.
  name: Glide MCP API
  slug: glide-mcp-api
artifact_total: 7
asyncapis:
- description: ''
  name: Glide Co Webhooks
  slug: glide-co-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/glide-co/agentic-access/glide-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/glide-co-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/glide-co/rules/glide-co-rules.yml
  title: ''
  type: Spectral
  url: rules/glide-co-rules.yml
- group: design
  href: https://artifacts.apis.io/glide-co/vocabulary/glide-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/glide-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/glide-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/glide-co/asyncapi/glide-co-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/glide-co-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/glide-co/changelog/glide-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/glide-co-changelog.yml
- group: design
  href: https://artifacts.apis.io/glide-co/conventions/glide-co-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/glide-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/glide-co/conventions/glide-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/glide-co-conventions.yml
- group: auth
  href: https://artifacts.apis.io/glide-co/authentication/glide-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glide-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/glide-co/errors/glide-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/glide-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/glide-co/conformance/glide-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glide-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glide-co/llms/glide-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glide-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/glide-co/well-known/glide-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glide-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/glide-co/hosts/glide-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glide-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/glide-co/vendors/glide-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glide-co-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://glide.co/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glide.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glide.co/privacy
- group: start
  title: ''
  type: Login
  url: https://glide.co/login
- group: docs
  title: ''
  type: Documentation
  url: https://glide.co/equity/guides
- group: company
  title: ''
  type: Blog
  url: https://glide.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://glide.co/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://glide.co/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/glide-co/security/glide-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glide-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glide.co/
created: '2026-11-10'
description: Glide provides a global USD account that lets users hold USD, receive and send Euros, and make local‑style payments in over 100 countries. The platform offers a mobile app and web dashboard, supports multi‑currency transfers, and integrates with banking APIs to enable seamless cross‑border transactions for individuals and businesses.
image: https://glide.co/opengraph-image?f2a81a0e0239dcfe
layout: provider
modified: '2026-11-10'
name: Glide
nav: Providers
network: true
overview: 'Glide is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Banking, Payments, and Global.


  The Glide catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Glide''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, getting-started guide, and 19 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Glide API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: glide-co-rules
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 20.4
      score: 18.9
      weight: 0.15
    base: 37.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.22
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 39.0
    developer_ergonomics: 36.6
    discoverability: 64.3
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glide-co/glide-co-2026-12-08T212455.png
security:
- kind: authentication
  name: Glide Authentication
  slug: glide-co-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Glide Domain Security
  slug: glide-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: glide-co-mcp-read-write
  slug: glide-co-mcp-read-write
  url: https://artifacts.apis.io/glide-co/skills/glide-co-mcp-read-write.md
slug: glide-co
tags:
- Fintech
- Banking
- Payments
- Global
website: https://glide.co/
---

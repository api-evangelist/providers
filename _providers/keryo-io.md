---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 29.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.keryo.io
  baseurl_source: declared
  description: 'Keryo API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: Keryo API
  slug: keryo-io-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/keryo-io/capabilities/keryo-io-capability-edges.yml
  title: Keryo Business Capability Map
  type: CapabilityMap
  url: capabilities/keryo-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/keryo-io/plans/keryo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keryo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/keryo-io/rules/keryo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/keryo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/keryo-io/vocabulary/keryo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keryo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/keryo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/keryo-io/authentication/keryo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keryo-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/keryo-io/conformance/keryo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keryo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keryo-io/llms/keryo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keryo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/keryo-io/well-known/keryo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keryo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/keryo-io/hosts/keryo-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keryo-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/keryo-io/vendors/keryo-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keryo-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://keryo.io/login
- group: company
  title: ''
  type: Blog
  url: https://keryo.io/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.keryo.io`
- group: auth
  href: https://artifacts.apis.io/keryo-io/security/keryo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keryo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keryo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.keryo.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.keryo.io/developers/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.keryo.io/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://keryo.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keryo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keryo.io/privacy
coverage:
  checked: '2026-11-13'
  detail: Provider only offers generated OpenAPI from docs; no published machine‑readable contract found.
  evidence:
  - status: 401
    url: https://api.keryo.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Keryo provides an AI-powered social media management platform designed for agencies and social media managers. It automates content creation across multiple networks, offering native post generation, brand‑voice consistency, scheduling, analytics, and secure OAuth integrations. The service includes tiered pricing plans for freelancers, studios, and agencies, with a free trial and features such as AI‑driven copywriting, multi‑client workspaces, and encrypted token storage.
image: https://keryo.io/_og/s/o_m7jljr.png
layout: provider
modified: '2026-11-13'
name: Keryo
nav: Providers
network: true
overview: 'Keryo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Social Media, Marketing, Software-as-a-Service, and Automation.


  The Keryo catalog on APIs.io includes 1 Spectral governance ruleset.


  Keryo''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, pricing, and 16 more developer resources.'
plans:
- name: Keryo Plans Pricing
  plan_count: 3
  slug: keryo-io-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Keryo API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: keryo-io-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 35.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.68
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keryo-io/keryo-io-2026-12-08T222640.png
security:
- kind: authentication
  name: Keryo Authentication
  slug: keryo-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Keryo Domain Security
  slug: keryo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: keryo-io-create-and-send-post
  slug: keryo-io-create-and-send-post
  url: https://artifacts.apis.io/keryo-io/skills/keryo-io-create-and-send-post.md
slug: keryo-io
tags:
- Artificial Intelligence
- Social Media
- Marketing
- Software-as-a-Service
- Automation
- Company
website: https://keryo.io/
---

---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Lumdeck Agentic Access
  operation_count: 14
  slug: lumdeck-com-agentic-access
  summary_line: 14 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://lumdeck.com/api/v1
  baseurl_source: declared
  description: The Guest API from Lumdeck — 2 operation(s) for guest.
  name: Lumdeck Guest API
  slug: lumdeck-com-guest-api
- baseURL: https://lumdeck.com/api/v1
  baseurl_source: declared
  description: The Presentations API from Lumdeck — 8 operation(s) for presentations.
  name: Lumdeck Presentations API
  slug: lumdeck-com-presentations-api
- baseURL: https://lumdeck.com/api/v1
  baseurl_source: declared
  description: The Shares API from Lumdeck — 1 operation(s) for shares.
  name: Lumdeck Shares API
  slug: lumdeck-com-shares-api
- baseURL: https://lumdeck.com/api/v1
  baseurl_source: declared
  description: The Workspace API from Lumdeck — 1 operation(s) for workspace.
  name: Lumdeck Workspace API
  slug: lumdeck-com-workspace-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/lumdeck-com/capabilities/lumdeck-com-capability-edges.yml
  title: Lumdeck Business Capability Map
  type: CapabilityMap
  url: capabilities/lumdeck-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lumdeck-com/agentic-access/lumdeck-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lumdeck-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lumdeck-com/plans/lumdeck-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lumdeck-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lumdeck-com/rules/lumdeck-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lumdeck-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lumdeck-com/json-ld/lumdeck-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lumdeck-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lumdeck-com/vocabulary/lumdeck-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumdeck-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lumdeck-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lumdeck-com/data-model/lumdeck-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lumdeck-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lumdeck-com/changelog/lumdeck-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lumdeck-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/lumdeck-com/errors/lumdeck-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumdeck-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lumdeck-com/conformance/lumdeck-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumdeck-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lumdeck-com/llms/lumdeck-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumdeck-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lumdeck-com/well-known/lumdeck-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lumdeck-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lumdeck-com/well-known/lumdeck-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumdeck-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumdeck-com/hosts/lumdeck-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumdeck-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumdeck-com/vendors/lumdeck-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumdeck-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumdeck.com/terms
- group: auth
  title: ''
  type: Security
  url: https://lumdeck.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumdeck.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://lumdeck.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://lumdeck.com/blog
- group: auth
  href: https://artifacts.apis.io/lumdeck-com/authentication/lumdeck-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumdeck-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lumdeck-com/security/lumdeck-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lumdeck-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lumdeck-com/security/lumdeck-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumdeck-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumdeck.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://lumdeck.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://lumdeck.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://lumdeck.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://lumdeck.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://lumdeck.com/pricing
- group: operate
  title: ''
  type: Help
  url: https://lumdeck.com/help
- group: start
  title: ''
  type: SignUp
  url: https://lumdeck.com/sign-up
- group: other
  title: ''
  type: SignIn
  url: https://lumdeck.com/sign-in
created: '2026-11-17'
description: Lumdeck is a web service that lets users upload interactive HTML presentations, generate a shareable link, and view decks without requiring an account. It leverages AI to create decks and provides a simple, link‑based sharing experience with free 30‑day trials and optional paid plans for extended features.
image: https://lumdeck.com/og/site.png
json_schemas:
- name: Presentation
  property_count: 10
  slug: lumdeck-com-presentation
- name: Share
  property_count: 9
  slug: lumdeck-com-share
- name: Version
  property_count: 12
  slug: lumdeck-com-version
jsonld:
- class_count: 3
  name: Lumdeck Com Context
  property_count: 26
  slug: lumdeck-com-context
layout: provider
modified: '2026-11-17'
name: Lumdeck
nav: Providers
network: true
overview: 'Lumdeck publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Guest API, Presentations API, Shares API, and 1 more. Tagged areas include Artificial Intelligence, Presentation, Sharing, Web Service, and Video.


  The Lumdeck catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lumdeck''s developer surface includes changelog, engineering blog, authentication, documentation, API reference, getting-started guide, pricing, and 26 more developer resources.'
plans:
- name: Lumdeck Plans Pricing
  plan_count: 3
  slug: lumdeck-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Lumdeck API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: lumdeck-com-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.22
  coverage:
    artifact_dirs: 27
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 63.9
    developer_ergonomics: 52.9
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lumdeck-com/lumdeck-com-2026-12-08T225525.png
security:
- kind: authentication
  name: Lumdeck Authentication
  slug: lumdeck-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lumdeck Domain Security
  slug: lumdeck-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Lumdeck Vulnerability Disclosure
  slug: lumdeck-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: lumdeck-com-publish-and-monitor-presentation
  slug: lumdeck-com-publish-and-monitor-presentation
  url: https://artifacts.apis.io/lumdeck-com/skills/lumdeck-com-publish-and-monitor-presentation.md
slug: lumdeck-com
tags:
- Artificial Intelligence
- Presentation
- Sharing
- Web Service
- Video
website: https://lumdeck.com/
---

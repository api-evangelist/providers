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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Quetzal Agentic Access
  operation_count: 6
  slug: quetzal-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.qtzl.ai
  baseurl_source: declared
  description: The Chat API from Quetzal, for chat.
  name: Quetzal Chat API
  slug: quetzal-chat-api
- baseURL: https://api.qtzl.ai
  baseurl_source: declared
  description: The Translate API from Quetzal, for translate.
  name: Quetzal Translate API
  slug: quetzal-translate-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/quetzal/agentic-access/quetzal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quetzal-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/quetzal/plans/quetzal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quetzal-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/quetzal/rules/quetzal-rules.yml
  title: ''
  type: Spectral
  url: rules/quetzal-rules.yml
- group: design
  href: https://artifacts.apis.io/quetzal/conventions/quetzal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quetzal-conventions.yml
- group: design
  href: https://artifacts.apis.io/quetzal/errors/quetzal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quetzal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quetzal/conformance/quetzal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quetzal-conformance.yml
- group: other
  href: https://artifacts.apis.io/quetzal/hosts/quetzal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quetzal-hosts.yml
- group: build
  href: https://artifacts.apis.io/quetzal/integrations/quetzal-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/quetzal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/quetzal/vendors/quetzal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quetzal-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quetzal/authentication/quetzal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quetzal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quetzal/security/quetzal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quetzal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getquetzal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://quetzal.mintlify.app/en-US/start/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://getquetzal.com/install
- group: commercial
  title: ''
  type: Pricing
  url: https://getquetzal.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://getquetzal.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://getquetzal.com/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getquetzal.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://getquetzal.com/contact
- group: company
  title: ''
  type: About
  url: https://getquetzal.com/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getquetzal.com/privacy
created: '2026-12-23'
description: Quetzal (Quetzal Labs, Inc., Oakland, Y Combinator-backed) is an AI internationalization platform that links to a GitHub repository, learns the codebase's localization patterns, and keeps static strings translated, wraps untranslated user-facing text, and publishes the changes back as ready-to-merge pull requests. For runtime and user-generated content it offers an API-key-authenticated HTTP API at api.qtzl.ai for translating text or HTML into a target locale and for multilingual chats whose participants each read messages in their own locale.
image: https://getquetzal.com/favicon.ico
layout: provider
modified: '2026-12-23'
name: Quetzal
nav: Providers
network: true
overview: 'Quetzal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Chat API and Translate API. Tagged areas include Company, Localization, Internationalization, Translation, and Artificial Intelligence.


  The Quetzal catalog on APIs.io includes 1 Spectral governance ruleset.


  Quetzal''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, support, and 15 more developer resources.'
plans:
- name: Quetzal Plans Pricing
  plan_count: 2
  slug: quetzal-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Quetzal Rate Limits
  slug: quetzal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Quetzal API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: quetzal-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.49
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 54.7
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Quetzal Authentication
  slug: quetzal-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Quetzal Domain Security
  slug: quetzal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: quetzal
tags:
- Company
- Localization
- Internationalization
- Translation
- Artificial Intelligence
- Developer Tools
- GitHub
website: https://getquetzal.com/
---

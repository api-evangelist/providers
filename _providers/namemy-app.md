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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Namemy Agentic Access
  operation_count: 23
  slug: namemy-app-agentic-access
  summary_line: 23 operations · 17 acting
api_count: 1
apis:
- baseURL: https://namemy.app/api/v1
  baseurl_source: declared
  description: The Brand Conflict API from Namemy — 1 operation(s) for brand conflict.
  name: Namemy Brand Conflict API
  slug: namemy-app-brand-conflict-api
- baseURL: https://namemy.app/api/v1
  baseurl_source: declared
  description: The Brand Kits API from Namemy — 3 operation(s) for brand kits.
  name: Namemy Brand Kits API
  slug: namemy-app-brand-kits-api
- baseURL: https://namemy.app/api/v1
  baseurl_source: declared
  description: The Domains API from Namemy — 6 operation(s) for domains.
  name: Namemy Domains API
  slug: namemy-app-domains-api
- baseURL: https://namemy.app/api/v1
  baseurl_source: declared
  description: The Keys API from Namemy — 1 operation(s) for keys.
  name: Namemy Keys API
  slug: namemy-app-keys-api
- baseURL: https://namemy.app/api/v1
  baseurl_source: declared
  description: The Landing Pages API from Namemy — 2 operation(s) for landing pages.
  name: Namemy Landing Pages API
  slug: namemy-app-landing-pages-api
- baseURL: https://namemy.app/api/v1
  baseurl_source: declared
  description: The Legal API from Namemy — 2 operation(s) for legal.
  name: Namemy Legal API
  slug: namemy-app-legal-api
- baseURL: https://namemy.app/api/v1
  baseurl_source: declared
  description: The Logos API from Namemy — 1 operation(s) for logos.
  name: Namemy Logos API
  slug: namemy-app-logos-api
- baseURL: https://namemy.app/api/v1
  baseurl_source: declared
  description: The Names API from Namemy — 1 operation(s) for names.
  name: Namemy Names API
  slug: namemy-app-names-api
- baseURL: https://namemy.app/api/v1
  baseurl_source: declared
  description: The Public API from Namemy — 1 operation(s) for public.
  name: Namemy Public API
  slug: namemy-app-public-api
artifact_total: 24
asyncapis:
- description: ''
  name: Namemy App Webhooks
  slug: namemy-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/namemy-app/capabilities/namemy-app-capability-edges.yml
  title: Namemy Business Capability Map
  type: CapabilityMap
  url: capabilities/namemy-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/namemy-app/agentic-access/namemy-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/namemy-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/namemy-app/plans/namemy-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/namemy-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/namemy-app/rules/namemy-app-rules.yml
  title: ''
  type: Spectral
  url: rules/namemy-app-rules.yml
- group: design
  href: https://artifacts.apis.io/namemy-app/json-ld/namemy-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/namemy-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/namemy-app/vocabulary/namemy-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/namemy-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/namemy-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/namemy-app/asyncapi/namemy-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/namemy-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/namemy-app/data-model/namemy-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/namemy-app-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://namemy.app/legal/privacy
- group: design
  href: https://artifacts.apis.io/namemy-app/errors/namemy-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/namemy-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/namemy-app/conformance/namemy-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/namemy-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/namemy-app/llms/namemy-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namemy-app-llms.txt
- group: other
  href: https://artifacts.apis.io/namemy-app/a2a/namemy-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/namemy-app-a2a.yml
- group: auth
  href: https://artifacts.apis.io/namemy-app/well-known/namemy-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/namemy-app-security.txt
- group: agent
  href: https://artifacts.apis.io/namemy-app/well-known/namemy-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/namemy-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/namemy-app/hosts/namemy-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/namemy-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/namemy-app/vendors/namemy-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/namemy-app-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://namemy.app/help
- group: start
  title: ''
  type: Login
  url: https://namemy.app/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://namemy.app/names/developer-portal
- group: auth
  href: https://artifacts.apis.io/namemy-app/authentication/namemy-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/namemy-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/namemy-app/security/namemy-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/namemy-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/namemy-app/security/namemy-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namemy-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://namemy.app/
- group: docs
  title: ''
  type: Documentation
  url: https://namemy.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://namemy.app/docs/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://namemy.app/docs/cli
- group: company
  title: ''
  type: Blog
  url: https://namemy.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://namemy.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://namemy.app/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://namemy.app/legal/privacy
created: '2026-11-19'
description: Namemy provides an AI-powered business name generator and domain registration service for founders and entrepreneurs. The platform offers instant name suggestions, domain availability checks, and integrated registration with privacy protection. It aims to streamline the branding process, helping users quickly secure memorable, brand‑worthy domain names without the usual hassle of manual searches and multiple providers.
image: https://namemy.app/og-image.png
json_schemas:
- name: BrandKitExportResult
  property_count: 7
  slug: namemy-app-brand-kit-export-result
- name: BrandKitOutput
  property_count: 9
  slug: namemy-app-brand-kit-output
- name: DomainCheckResult
  property_count: 7
  slug: namemy-app-domain-check-result
- name: Domain
  property_count: 12
  slug: namemy-app-domain
- name: LandingPageOutput
  property_count: 8
  slug: namemy-app-landing-page-output
- name: LogoIdea
  property_count: 8
  slug: namemy-app-logo-idea
jsonld:
- class_count: 25
  name: Namemy App Context
  property_count: 122
  slug: namemy-app-context
layout: provider
modified: '2026-11-19'
name: Namemy
nav: Providers
network: true
overview: 'Namemy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Brand Conflict API, Brand Kits API, Domains API, and 6 more. Tagged areas include Company, Artificial Intelligence, Naming, Domain, and Software-as-a-Service.


  The Namemy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Namemy''s developer surface includes support, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: Namemy Plans Pricing
  plan_count: 4
  slug: namemy-app-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Namemy API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 6
  slug: namemy-app-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.28
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 56.3
    discoverability: 83.9
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Namemy Authentication
  slug: namemy-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Namemy Domain Security
  slug: namemy-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Namemy Vulnerability Disclosure
  slug: namemy-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: buy-domain
  slug: namemy-app-buy-domain-skill
  url: https://artifacts.apis.io/namemy-app/skills/namemy-app-buy-domain-skill.md
slug: namemy-app
tags:
- Company
- Artificial Intelligence
- Naming
- Domain
- Software-as-a-Service
website: https://namemy.app/
---

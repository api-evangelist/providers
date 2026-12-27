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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: genko.me Agentic Access
  operation_count: 4
  slug: genko-me-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://api.genko.me/v1
  baseurl_source: declared
  description: Retrieve content
  name: genko.me Contents API
  slug: genko-me-contents-api
- baseURL: https://api.genko.me/v1
  baseurl_source: declared
  description: Retrieve API definitions (for CLI type generation)
  name: genko.me Schema API
  slug: genko-me-schema-api
artifact_total: 13
asyncapis:
- description: ''
  name: Genko Me Webhooks
  slug: genko-me-webhooks
common:
- group: other
  href: https://artifacts.apis.io/genko-me/capabilities/genko-me-capability-edges.yml
  title: genko.me Business Capability Map
  type: CapabilityMap
  url: capabilities/genko-me-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/genko-me/agentic-access/genko-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/genko-me-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/genko-me/plans/genko-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genko-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/genko-me/rules/genko-me-rules.yml
  title: ''
  type: Spectral
  url: rules/genko-me-rules.yml
- group: design
  href: https://artifacts.apis.io/genko-me/json-ld/genko-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/genko-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/genko-me/vocabulary/genko-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genko-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/genko-me/asyncapi/genko-me-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/genko-me-webhooks.yml
- group: design
  href: https://artifacts.apis.io/genko-me/data-model/genko-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/genko-me-data-model.yml
- group: build
  href: https://artifacts.apis.io/genko-me/cli/genko-me-cli.yml
  title: ''
  type: CLI
  url: cli/genko-me-cli.yml
- group: design
  href: https://artifacts.apis.io/genko-me/conventions/genko-me-conventions.yml
  title: ''
  type: Conventions
  url: conventions/genko-me-conventions.yml
- group: auth
  href: https://artifacts.apis.io/genko-me/security/genko-me-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/genko-me-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/genko-me/authentication/genko-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genko-me-authentication.yml
- group: design
  href: https://artifacts.apis.io/genko-me/errors/genko-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/genko-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/genko-me/conformance/genko-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genko-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genko-me/llms/genko-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genko-me-llms.txt
- group: auth
  href: https://artifacts.apis.io/genko-me/well-known/genko-me-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/genko-me-security.txt
- group: auth
  href: https://artifacts.apis.io/genko-me/well-known/genko-me-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/genko-me-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/genko-me/well-known/genko-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genko-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/genko-me/hosts/genko-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genko-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/genko-me/vendors/genko-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genko-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.genko.me/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://genko.me/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.genko.me/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.genko.me/studio/plans
- group: company
  title: ''
  type: Blog
  url: https://blog.genko.me/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.genko.me/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.genko.me/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.genko.me/api-reference/openapi.md
- group: auth
  href: https://artifacts.apis.io/genko-me/security/genko-me-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/genko-me-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/genko-me/security/genko-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genko-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genko.me/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://genko.me/.well-known/agent-skills/index.json
created: '2026-11-09'
description: genko.me is a Japanese headless CMS platform that enables developers to focus on writing content while delivering it via REST and SDKs to web sites and applications. Built with Next.js, Nuxt, Astro integration, it offers free and paid plans, official TypeScript/JavaScript SDKs, and a public API for content management and delivery.
image: https://genko.me/brand/ogp.png?v=4eb9cb31
json_schemas:
- name: ContentEntry
  property_count: 5
  slug: genko-me-content-entry
- name: ContentList
  property_count: 4
  slug: genko-me-content-list
- name: SchemaResponse
  property_count: 2
  slug: genko-me-schema-response
jsonld:
- class_count: 6
  name: Genko Me Context
  property_count: 19
  slug: genko-me-context
layout: provider
modified: '2026-11-09'
name: genko.me
nav: Providers
network: true
overview: 'genko.me publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Contents API and Schema API. Tagged areas include Headless CMS, Content Management, Japanese, and Software-as-a-Service.


  The genko.me catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  genko.me''s developer surface includes CLI, authentication, signup flow, pricing, engineering blog, getting-started guide, documentation, and 25 more developer resources.'
plans:
- name: genko.me Plans Pricing
  plan_count: 5
  slug: genko-me-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: genko.me API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: genko-me-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 55.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.77
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.4
    developer_ergonomics: 57.4
    discoverability: 75.0
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.8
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/genko-me/genko-me-2026-12-08T211655.png
security:
- kind: authentication
  name: genko.me Authentication
  slug: genko-me-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: genko.me Domain Security
  slug: genko-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: genko.me Vulnerability Disclosure
  slug: genko-me-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: genko-me
tags:
- Headless CMS
- Content Management
- Japanese
- Software-as-a-Service
website: https://genko.me/
---

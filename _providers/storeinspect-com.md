---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: StoreInspect Agentic Access
  operation_count: 10
  slug: storeinspect-com-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- description: Database-backed Shopify store and contact intelligence API.
  name: StoreInspect API
  slug: storeinspect-api
- baseURL: https://storeinspect.com/api/v1
  baseurl_source: declared
  description: Read subscription state and create short-lived Stripe-hosted subscription or management links.
  name: StoreInspect Billing API
  slug: storeinspect-com-billing-api
- baseURL: https://storeinspect.com/api/v1
  baseurl_source: declared
  description: Contact preview search and credit-based contact reveal workflows.
  name: StoreInspect Contacts API
  slug: storeinspect-com-contacts-api
- baseURL: https://storeinspect.com/api/v1
  baseurl_source: declared
  description: Store lookup, store search, and batch domain enrichment for Shopify accounts.
  name: StoreInspect Stores API
  slug: storeinspect-com-stores-api
- baseURL: https://storeinspect.com/api/v1
  baseurl_source: declared
  description: Filter values, labels, and metadata used by store and contact search requests.
  name: StoreInspect Taxonomy API
  slug: storeinspect-com-taxonomy-api
- baseURL: https://storeinspect.com/api/v1
  baseurl_source: declared
  description: API access state, request quotas, search-row quota, and shared contact-credit usage.
  name: StoreInspect Usage API
  slug: storeinspect-com-usage-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/storeinspect-com/capabilities/storeinspect-com-capability-edges.yml
  title: StoreInspect Business Capability Map
  type: CapabilityMap
  url: capabilities/storeinspect-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/storeinspect-com/agentic-access/storeinspect-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/storeinspect-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/storeinspect-com/rate-limits/storeinspect-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/storeinspect-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/storeinspect-com/plans/storeinspect-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/storeinspect-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/storeinspect-com/rules/storeinspect-com-rules.yml
  title: ''
  type: Spectral
  url: rules/storeinspect-com-rules.yml
- group: design
  href: https://artifacts.apis.io/storeinspect-com/json-ld/storeinspect-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/storeinspect-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/storeinspect-com/vocabulary/storeinspect-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/storeinspect-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/storeinspect-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/storeinspect-com/data-model/storeinspect-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/storeinspect-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/storeinspect-com/changelog/storeinspect-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/storeinspect-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/storeinspect-com/conventions/storeinspect-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/storeinspect-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/storeinspect-com/conventions/storeinspect-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/storeinspect-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/storeinspect-com/authentication/storeinspect-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/storeinspect-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/storeinspect-com/errors/storeinspect-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/storeinspect-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/storeinspect-com/conformance/storeinspect-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/storeinspect-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/storeinspect-com/llms/storeinspect-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storeinspect-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/storeinspect-com/well-known/storeinspect-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/storeinspect-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/storeinspect-com/hosts/storeinspect-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/storeinspect-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/storeinspect-com/vendors/storeinspect-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/storeinspect-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://storeinspect.com/apps/category/support
- group: start
  title: ''
  type: Login
  url: https://storeinspect.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://storeinspect.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://storeinspect.com/docs/help/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StoreInspect
- group: auth
  href: https://artifacts.apis.io/storeinspect-com/security/storeinspect-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storeinspect-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://storeinspect.com/
- group: docs
  title: ''
  type: Documentation
  url: https://storeinspect.com/docs/help/overview
- group: docs
  title: ''
  type: APIReference
  url: https://storeinspect.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://storeinspect.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://storeinspect.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://storeinspect.com/privacy
created: '2026-11-26'
description: StoreInspect provides B2B Shopify store intelligence, offering agencies, e‑commerce operators, and researchers detailed insights into Shopify stores. It surfaces data on store traffic, installed apps, themes, and verified contacts, enabling prospecting, market analysis, and strategic decision‑making.
image: https://storeinspect.com/brand/og-image.webp
jsonld:
- class_count: 24
  name: Storeinspect Com Context
  property_count: 104
  slug: storeinspect-com-context
layout: provider
modified: '2026-11-26'
name: StoreInspect
nav: Providers
network: true
overview: 'StoreInspect publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Billing API, Contacts API, Stores API, and 3 more. Tagged areas include Company, B2B, Shopify, Store Intelligence, and Data Analytics.


  The StoreInspect catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StoreInspect''s developer surface includes changelog, authentication, support, engineering blog, getting-started guide, documentation, API reference, and 24 more developer resources.'
plans:
- name: StoreInspect Plans Pricing
  plan_count: 4
  slug: storeinspect-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: StoreInspect Rate Limits
  slug: storeinspect-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: StoreInspect API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 3
  slug: storeinspect-com-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.44
  coverage:
    artifact_dirs: 27
    catalog_earned: 77.8
    catalog_earned_first_party: 24.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StoreInspect Authentication
  slug: storeinspect-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: StoreInspect Domain Security
  slug: storeinspect-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: storeinspect-com-contacts-search-and-reveal
  slug: storeinspect-com-contacts-search-and-reveal
  url: https://artifacts.apis.io/storeinspect-com/skills/storeinspect-com-contacts-search-and-reveal.md
- name: storeinspect-com-find-and-enrich-store
  slug: storeinspect-com-find-and-enrich-store
  url: https://artifacts.apis.io/storeinspect-com/skills/storeinspect-com-find-and-enrich-store.md
slug: storeinspect-com
tags:
- Company
- B2B
- Shopify
- Store Intelligence
- Data Analytics
website: https://storeinspect.com/
---

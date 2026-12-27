---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 2
  name: Marea Alcalina Agentic Access
  operation_count: 21
  slug: mareaalcalina-com-agentic-access
  summary_line: 21 operations · 13 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.mareaalcalina.com
  baseurl_source: declared
  description: The Me API from Marea Alcalina — 1 operation(s) for me.
  name: Marea Alcalina Me API
  slug: mareaalcalina-com-me-api
- baseURL: https://api.mareaalcalina.com
  baseurl_source: declared
  description: The Storefronts API from Marea Alcalina — 5 operation(s) for storefronts.
  name: Marea Alcalina Storefronts API
  slug: mareaalcalina-com-storefronts-api
- baseURL: https://api.mareaalcalina.com
  baseurl_source: declared
  description: The Users API from Marea Alcalina — 5 operation(s) for users.
  name: Marea Alcalina Users API
  slug: mareaalcalina-com-users-api
- baseURL: https://api.mareaalcalina.com
  baseurl_source: declared
  description: The Webhook Endpoints API from Marea Alcalina — 3 operation(s) for webhook endpoints.
  name: Marea Alcalina Webhook Endpoints API
  slug: mareaalcalina-com-webhook-endpoints-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/mareaalcalina-com/capabilities/mareaalcalina-com-capability-edges.yml
  title: Marea Alcalina Business Capability Map
  type: CapabilityMap
  url: capabilities/mareaalcalina-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mareaalcalina-com/agentic-access/mareaalcalina-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mareaalcalina-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mareaalcalina-com/rate-limits/mareaalcalina-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mareaalcalina-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mareaalcalina-com/rules/mareaalcalina-com-rules.yml
  title: ''
  type: Spectral
  url: rules/mareaalcalina-com-rules.yml
- group: design
  href: https://artifacts.apis.io/mareaalcalina-com/json-ld/mareaalcalina-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mareaalcalina-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/mareaalcalina-com/vocabulary/mareaalcalina-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mareaalcalina-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/mareaalcalina-com/data-model/mareaalcalina-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mareaalcalina-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/mareaalcalina-com/conventions/mareaalcalina-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mareaalcalina-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/mareaalcalina-com/conventions/mareaalcalina-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mareaalcalina-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mareaalcalina-com/authentication/mareaalcalina-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mareaalcalina-com-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.mareaalcalina.com/concepts/versioning.md
- group: design
  href: https://artifacts.apis.io/mareaalcalina-com/lifecycle/mareaalcalina-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mareaalcalina-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mareaalcalina-com/errors/mareaalcalina-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mareaalcalina-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mareaalcalina-com/conformance/mareaalcalina-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mareaalcalina-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mareaalcalina-com/llms/mareaalcalina-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mareaalcalina-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mareaalcalina-com/a2a/mareaalcalina-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mareaalcalina-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mareaalcalina-com/well-known/mareaalcalina-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mareaalcalina-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mareaalcalina-com/hosts/mareaalcalina-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mareaalcalina-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mareaalcalina-com/vendors/mareaalcalina-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mareaalcalina-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mareaalcalina.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mareaalcalina.com/quickstart/products
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mareaalcalina.com\
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mareaalcalina.com/api/use-this-to-confirm-which-user-or-developer-the-calling-key-acts-as
- group: auth
  href: https://artifacts.apis.io/mareaalcalina-com/security/mareaalcalina-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mareaalcalina-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mareaalcalina.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mareaalcalina.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.mareaalcalina.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://mareaalcalina.com/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mareaalcalina.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mareaalcalina.com/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.mareaalcalina.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.mareaalcalina.com/.well-known/skills/index.json
created: '2026-11-17'
description: Marea Alcalina provides a digital catalog platform enabling businesses in Latin America to create online product catalogs and receive orders via WhatsApp. The service includes tools for menu creation, inventory management, payment integration with Stripe and PayPal, and analytics to help merchants grow. It targets small and medium enterprises seeking a simple, WhatsApp‑based e‑commerce solution.
image: https://marea-alcalina-resources.s3.amazonaws.com/marea_alcalina_logo.png
json_schemas:
- name: BootstrapInput
  property_count: 8
  slug: mareaalcalina-com-bootstrap-input
- name: MeResponse
  property_count: 12
  slug: mareaalcalina-com-me-response
- name: ProductManifestPatch
  property_count: 16
  slug: mareaalcalina-com-product-manifest-patch
- name: ProductManifest
  property_count: 16
  slug: mareaalcalina-com-product-manifest
- name: StorefrontManifestPatch
  property_count: 15
  slug: mareaalcalina-com-storefront-manifest-patch
- name: StorefrontManifest
  property_count: 15
  slug: mareaalcalina-com-storefront-manifest
jsonld:
- class_count: 39
  name: Mareaalcalina Com Context
  property_count: 118
  slug: mareaalcalina-com-context
layout: provider
modified: '2026-11-17'
name: Marea Alcalina
nav: Providers
network: true
overview: 'Marea Alcalina publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Me API, Storefronts API, Users API, and 1 more. Tagged areas include Company.


  The Marea Alcalina catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Marea Alcalina''s developer surface includes authentication, changelog, getting-started guide, API reference, documentation, engineering blog, pricing, and 25 more developer resources.'
random_paper: 23
rate_limits:
- limit_count: 4
  name: Marea Alcalina Rate Limits
  slug: mareaalcalina-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Marea Alcalina API Rules
  rule_count: 52
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 6
  slug: mareaalcalina-com-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 45.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.21
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 52.8
    discoverability: 64.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/mareaalcalina-com/mareaalcalina-com-2026-12-08T230102.png
security:
- kind: authentication
  name: Marea Alcalina Authentication
  slug: mareaalcalina-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Marea Alcalina Domain Security
  slug: mareaalcalina-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mareaalcalina-com
tags:
- Company
website: https://mareaalcalina.com/
---

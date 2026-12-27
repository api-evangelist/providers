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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Customily Agentic Access
  operation_count: 14
  slug: customily-agentic-access
  summary_line: 14 operations · 6 acting
api_count: 1
apis:
- baseURL: https://app.customily.com
  baseurl_source: declared
  description: '[Authentication guide](https://github.com/Customily/Documentation/blob/main/AUTHENTICATION.md) (see for additional methods)'
  name: Customily Authentication API
  slug: customily-authentication-api
- baseURL: https://app.customily.com
  baseurl_source: declared
  description: The Images API from Customily, for images.
  name: Customily Images API
  slug: customily-images-api
- baseURL: https://app.customily.com
  baseurl_source: declared
  description: Endpoints for managing team members, their permissions and access restrictions.
  name: Customily Team API
  slug: customily-team-api
- baseURL: https://app.customily.com
  baseurl_source: declared
  description: These endpoints are used to manage Templates. We used to call these entities Products and the controller name remained the same. sorry for the confusion 😅.
  name: Customily Templates API
  slug: customily-templates-api
- baseURL: https://app.customily.com
  baseurl_source: declared
  description: The Vector API from Customily, for vector.
  name: Customily Vector API
  slug: customily-vector-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/customily/agentic-access/customily-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/customily-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/customily/plans/customily-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/customily-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/customily/rules/customily-rules.yml
  title: ''
  type: Spectral
  url: rules/customily-rules.yml
- group: design
  href: https://artifacts.apis.io/customily/json-ld/customily-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/customily-context.jsonld
- group: design
  href: https://artifacts.apis.io/customily/vocabulary/customily-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/customily-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/customily/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/customily/data-model/customily-data-model.yml
  title: ''
  type: DataModel
  url: data-model/customily-data-model.yml
- group: design
  href: https://artifacts.apis.io/customily/components/customily-components.yml
  title: ''
  type: Components
  url: components/customily-components.yml
- group: operate
  href: https://artifacts.apis.io/customily/changelog/customily-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/customily-changelog.yml
- group: design
  href: https://artifacts.apis.io/customily/conventions/customily-conventions.yml
  title: ''
  type: Conventions
  url: conventions/customily-conventions.yml
- group: operate
  href: https://artifacts.apis.io/customily/lifecycle/customily-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/customily-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/customily/lifecycle/customily-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/customily-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/customily/errors/customily-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/customily-problem-types.yml
- group: design
  href: https://artifacts.apis.io/customily/conformance/customily-conformance.yml
  title: ''
  type: Conformance
  url: conformance/customily-conformance.yml
- group: other
  href: https://artifacts.apis.io/customily/overlays/customily-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/customily-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/customily/llms/customily-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/customily-llms.txt
- group: agent
  href: https://artifacts.apis.io/customily/well-known/customily-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/customily-well-known.yml
- group: other
  href: https://artifacts.apis.io/customily/hosts/customily-hosts.yml
  title: ''
  type: Hosts
  url: hosts/customily-hosts.yml
- group: build
  href: https://artifacts.apis.io/customily/integrations/customily-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/customily-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/customily/vendors/customily-vendors.yml
  title: ''
  type: Vendors
  url: vendors/customily-vendors.yml
- group: build
  href: https://artifacts.apis.io/customily/packages/customily-packages.yml
  title: ''
  type: SDKs
  url: packages/customily-packages.yml
- group: build
  href: https://artifacts.apis.io/customily/packages/customily-packages.yml
  title: ''
  type: Packages
  url: packages/customily-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.customily.com/articles/8710037056-print-file-setup
- group: auth
  href: https://artifacts.apis.io/customily/authentication/customily-authentication.yml
  title: ''
  type: Authentication
  url: authentication/customily-authentication.yml
- group: auth
  href: https://artifacts.apis.io/customily/security/customily-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/customily-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.customily.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Customily/Documentation
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Customily
- group: company
  title: ''
  type: Blog
  url: https://www.customily.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.customily.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.customily.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.customily.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.customily.com/start-trial
- group: other
  title: ''
  type: Feedback
  url: https://customily.userjot.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.customily.com/policy/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.customily.com/policy/privacy
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://www.customily.com/policy/dpa
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/customily/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@CustomilyProductPersonalizer
- group: docs
  title: ''
  type: APIReference
  url: https://app.customily.com/swagger/index.html?url=/swagger/v1/swagger.json
- group: company
  title: ''
  type: About
  url: https://www.customily.com/about-us
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/makeitcustomily
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/makeitcustomily
created: '2026-12-15'
description: Customily (Y Combinator S21) is a product personalization platform for e-commerce merchants. It lets shoppers customize products in real time, adding text, fonts, colors, images and vectors with a live canvas preview, and produces print-ready files for every order. It integrates with Shopify, WooCommerce, Etsy, Amazon, Shoplazza and standalone storefronts via an iframe, and supports print-on-demand fulfillment. Developer integration guides and API references are published on GitHub.
image: https://cdn.prod.website-files.com/66390127dd5c1d2a514a9948/67e19fc35941129935bc9040_customily-best-product-personalization-app.webp
json_schemas:
- name: AssignTagsDTO
  property_count: 3
  slug: customily-assign-tags-dto
- name: ProductJsonDTO
  property_count: 1
  slug: customily-product-json-dto
- name: TeamMemberAddDTO
  property_count: 4
  slug: customily-team-member-add-dto
jsonld:
- class_count: 120
  name: Customily Context
  property_count: 291
  slug: customily-context
layout: provider
modified: '2026-12-17'
name: Customily
nav: Providers
network: true
overview: 'Customily publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Images API, Team API, and 2 more. Tagged areas include Company, E-Commerce, Product Personalization, Print on Demand, and Shopify.


  The Customily catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Customily''s developer surface includes changelog, getting-started guide, authentication, documentation, engineering blog, pricing, support, and 36 more developer resources.'
plans:
- name: Customily Plans Pricing
  plan_count: 2
  slug: customily-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Customily Rate Limits
  slug: customily-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Customily API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 4
  slug: customily-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.24
  coverage:
    artifact_dirs: 29
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.3
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.9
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
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Customily Authentication
  slug: customily-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Customily Domain Security
  slug: customily-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: customily-create-a-personalizable-product
  slug: customily-create-a-personalizable-product
  url: https://artifacts.apis.io/customily/skills/customily-create-a-personalizable-product.md
- name: customily-manage-product-templates
  slug: customily-manage-product-templates
  url: https://artifacts.apis.io/customily/skills/customily-manage-product-templates.md
- name: customily-upload-and-validate-a-vector
  slug: customily-upload-and-validate-a-vector
  url: https://artifacts.apis.io/customily/skills/customily-upload-and-validate-a-vector.md
slug: customily
tags:
- Company
- E-Commerce
- Product Personalization
- Print on Demand
- Shopify
- Customization
- Product Customizer
- Canvas Rendering
website: https://www.customily.com/
---

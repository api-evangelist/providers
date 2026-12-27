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
    agent_skills: false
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Studio99 Agentic Access
  operation_count: 9
  slug: studio99-app-agentic-access
  summary_line: 9 operations · 2 acting
api_count: 1
apis:
- baseURL: https://studio99.app/api/v1
  baseurl_source: declared
  description: Discover the curated font slate.
  name: Studio99 Fonts API
  slug: studio99-app-fonts-api
- baseURL: https://studio99.app/api/v1
  baseurl_source: declared
  description: Styled calligraphy variants from a phrase.
  name: Studio99 Generate API
  slug: studio99-app-generate-api
- baseURL: https://studio99.app/api/v1
  baseurl_source: declared
  description: Inkora ready-made artworks.
  name: Studio99 Library API
  slug: studio99-app-library-api
- baseURL: https://studio99.app/api/v1
  baseurl_source: declared
  description: Health and capability discovery (no key needed).
  name: Studio99 Meta API
  slug: studio99-app-meta-api
- baseURL: https://studio99.app/api/v1
  baseurl_source: declared
  description: Exact rendering of a phrase in a chosen font.
  name: Studio99 Render API
  slug: studio99-app-render-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/studio99-app/agentic-access/studio99-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/studio99-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/studio99-app/plans/studio99-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/studio99-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/studio99-app/rules/studio99-app-rules.yml
  title: ''
  type: Spectral
  url: rules/studio99-app-rules.yml
- group: design
  href: https://artifacts.apis.io/studio99-app/json-ld/studio99-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/studio99-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/studio99-app/vocabulary/studio99-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/studio99-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/studio99-app/data-model/studio99-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/studio99-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/studio99-app/changelog/studio99-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/studio99-app-changelog.yml
- group: operate
  href: https://artifacts.apis.io/studio99-app/lifecycle/studio99-app-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/studio99-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/studio99-app/lifecycle/studio99-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/studio99-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/studio99-app/errors/studio99-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/studio99-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/studio99-app/conformance/studio99-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/studio99-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/studio99-app/llms/studio99-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/studio99-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/studio99-app/well-known/studio99-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/studio99-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/studio99-app/hosts/studio99-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/studio99-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/studio99-app/vendors/studio99-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/studio99-app-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://studio99.app/help
- group: start
  title: ''
  type: SignUp
  url: https://accounts.studio99.app/signup?redirect=%2Fdashboard%2Fproducts%2Fstudio99-api%3Ftab%3Dmanage
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/studio99-app
- group: docs
  title: ''
  type: APIReference
  url: https://studio99.app/developers/changelog
- group: auth
  href: https://artifacts.apis.io/studio99-app/authentication/studio99-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/studio99-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/studio99-app/security/studio99-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/studio99-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://studio99.app/
- group: company
  title: ''
  type: Blog
  url: https://studio99.app/blog
- group: docs
  title: ''
  type: Documentation
  url: https://studio99.app/developers/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://studio99.app/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://studio99.app/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://studio99.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://studio99.app/terms
created: '2026-11-25'
description: Studio99 provides a typography engine and design studio focused on Indian scripts such as Hindi, Marathi, and Gujarati. Their platform offers calligraphy generation, template libraries, and export tools for creating wedding cards, festival posts, business logos, and more. Built by the team behind IndiaFont, the service emphasizes script‑first design and supports both free and premium features for creators.
image: https://studio99.app/og-image.png
json_schemas:
- name: Capabilities
  property_count: 19
  slug: studio99-app-capabilities
- name: GenerateRequest
  property_count: 16
  slug: studio99-app-generate-request
- name: GenerateResponse
  property_count: 3
  slug: studio99-app-generate-response
- name: LibraryDownload
  property_count: 9
  slug: studio99-app-library-download
- name: RenderResponse
  property_count: 0
  slug: studio99-app-render-response
- name: Usage
  property_count: 6
  slug: studio99-app-usage
jsonld:
- class_count: 15
  name: Studio99 App Context
  property_count: 87
  slug: studio99-app-context
layout: provider
modified: '2026-11-25'
name: Studio99
nav: Providers
network: true
overview: 'Studio99 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Fonts API, Generate API, Library API, and 2 more. Tagged areas include Typography, Calligraphy, Design Editor, Indian Scripts, and Templates.


  The Studio99 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Studio99''s developer surface includes changelog, support, signup flow, API reference, authentication, engineering blog, documentation, and 21 more developer resources.'
plans:
- name: Studio99 Plans Pricing
  plan_count: 6
  slug: studio99-app-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Studio99 API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 5
    warn: 2
  slug: studio99-app-rules
score:
  band: developing
  composite: 53.2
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
    base: 53.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.21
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
    contract_quality: 74.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 53.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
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
  name: Studio99 Authentication
  slug: studio99-app-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Studio99 Domain Security
  slug: studio99-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: studio99-app
tags:
- Typography
- Calligraphy
- Design Editor
- Indian Scripts
- Templates
website: https://studio99.app/
---

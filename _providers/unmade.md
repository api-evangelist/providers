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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://partner-subdomain.embed.unmade.com
  baseurl_source: declared
  description: The Design API API from Unmade — 9 operation(s) for design api.
  name: Unmade Design API
  slug: unmade-design-api-api
- baseURL: https://partner-subdomain.embed.unmade.com
  baseurl_source: declared
  description: The Ecommerce Orders API API from Unmade — 12 operation(s) for ecommerce orders api.
  name: Unmade Ecommerce Orders API
  slug: unmade-ecommerce-orders-api-api
- baseURL: https://partner-subdomain.embed.unmade.com
  baseurl_source: declared
  description: The Factory API API from Unmade — 15 operation(s) for factory api.
  name: Unmade Factory API
  slug: unmade-factory-api-api
- baseURL: https://partner-subdomain.embed.unmade.com
  baseurl_source: declared
  description: The Outfit API API from Unmade — 5 operation(s) for outfit api.
  name: Unmade Outfit API
  slug: unmade-outfit-api-api
- baseURL: https://partner-subdomain.embed.unmade.com
  baseurl_source: declared
  description: The Transfer Preview API API from Unmade — 2 operation(s) for transfer preview api.
  name: Unmade Transfer Preview API
  slug: unmade-transfer-preview-api-api
- baseURL: https://partner-subdomain.embed.unmade.com
  baseurl_source: declared
  description: The Unmade Editor API from Unmade — 2 operation(s) for unmade editor.
  name: Unmade Editor API
  slug: unmade-unmade-editor-api
artifact_total: 18
collections:
- collection_type: open
  name: Unmade Integration Reference Design API API
  slug: open-unmade-design-api-api
- collection_type: open
  name: Unmade Integration Reference Design API Ecommerce Orders API API
  slug: open-unmade-ecommerce-orders-api-api
- collection_type: open
  name: Unmade Integration Reference Design API Factory API API
  slug: open-unmade-factory-api-api
- collection_type: open
  name: Unmade Integration Reference Design API Outfit API API
  slug: open-unmade-outfit-api-api
- collection_type: open
  name: Unmade Integration Reference Design API Unmade Editor API
  slug: open-unmade-unmade-editor-api
common:
- group: company
  title: ''
  type: Website
  url: https://unmade.com/
- group: docs
  title: ''
  type: Documentation
  url: https://engineering.unmade.com/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://engineering.unmade.com/api-docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://engineering.unmade.com/api-docs/#/group-integrating-with-unmade
- group: company
  title: ''
  type: Blog
  url: https://engineering.unmade.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/unmadeworks
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unmade.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/unmade/authentication/unmade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unmade-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unmade/security/unmade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unmade-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/unmade/llms/unmade-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unmade-llms.txt
- group: agent
  href: https://artifacts.apis.io/unmade/well-known/unmade-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unmade-well-known.yml
- group: agent
  href: https://artifacts.apis.io/unmade/mcp/unmade-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/unmade-mcp.yml
- group: design
  href: https://artifacts.apis.io/unmade/conformance/unmade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unmade-conformance.yml
- group: design
  href: https://artifacts.apis.io/unmade/errors/unmade-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unmade-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unmade/lifecycle/unmade-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unmade-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unmade/conventions/unmade-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unmade-conventions.yml
- group: design
  href: https://artifacts.apis.io/unmade/components/unmade-components.yml
  title: ''
  type: Components
  url: components/unmade-components.yml
- group: design
  href: https://artifacts.apis.io/unmade/data-model/unmade-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unmade-data-model.yml
- group: other
  href: https://artifacts.apis.io/unmade/overlays/unmade-embed-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unmade-embed-v2-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/unmade/rate-limits/unmade-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unmade-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/unmade/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/unmade/privacy/unmade-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unmade-privacy-policy.yml
created: '2026-07-17'
description: Unmade is a London fashion-tech company whose UnmadeOS platform lets apparel and sportswear brands such as New Balance and Rapha sell customised, on-demand products at scale. Its partner Integration API embeds the Unmade Editor in e-commerce product pages, captures saved designs, renders previews and 3D views, creates ecommerce orders from design IDs, and drives factory production workflows through to shipping. Founded in 2013 and Techstars-backed, Unmade was acquired by garment manufacturer Hi-Tech Apparel in July 2024.
image: https://github.com/unmadeworks.png
layout: provider
modified: '2026-09-16'
name: Unmade
nav: Providers
network: true
overview: 'Unmade publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Design API, Ecommerce Orders API, Factory API, and 3 more. Tagged areas include Fashion, Apparel, Manufacturing, Customization, and E-Commerce.


  The Unmade catalog on APIs.io includes 1 Spectral governance ruleset.


  Unmade''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, and 17 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 0
  name: Unmade Rate Limits
  slug: unmade-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Unmade API Rules
  rule_count: 49
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 4
  slug: unmade-rules
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.28
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 13.7
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 24.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 6
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/unmade/unmade-2026-09-02T164940.png
security:
- kind: authentication
  name: Unmade Authentication
  slug: unmade-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Unmade Domain Security
  slug: unmade-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Render design previews across products
  slug: unmade-design-previews
  url: https://artifacts.apis.io/unmade/skills/unmade-design-previews.md
- name: Embed the Unmade Editor and create an order from a saved design
  slug: unmade-embed-editor-and-create-order
  url: https://artifacts.apis.io/unmade/skills/unmade-embed-editor-and-create-order.md
- name: Fulfil production orders through the Factory API
  slug: unmade-factory-fulfillment
  url: https://artifacts.apis.io/unmade/skills/unmade-factory-fulfillment.md
slug: unmade
tags:
- Fashion
- Apparel
- Manufacturing
- Customization
- E-Commerce
- On-Demand Production
- Embedded Commerce
website: https://unmade.com/
---

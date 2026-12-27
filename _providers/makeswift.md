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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.makeswift.com
  baseurl_source: declared
  description: The locale API from Makeswift — 3 operation(s) for locale.
  name: Makeswift Locale API
  phrasing_intents:
  - id: locale_SiteLocaleController_createV2_v2
    intent: Create a locale for a site
    question: How do I add a new language to my site?
  - id: locale_SiteLocaleController_listV2_v2
    intent: List a site's locales
    question: Which locales are configured for my site?
  - id: locale_SiteLocaleController_getV2_v2
    intent: Get a site locale
    question: What are the details of one locale?
  - id: locale_SiteLocaleController_updateV2_v2
    intent: Update a site locale
    question: Can I change the domain of an existing locale?
  - id: locale_SiteLocaleController_deleteV2_v2
    intent: Delete a site locale
    question: How do I remove a language from my site?
  - id: locale_SiteLocaleController_restoreV2_v2
    intent: Restore a deleted locale
    question: Can I bring back a locale I deleted by mistake?
  phrasing_ops: 6
  slug: makeswift-locale-api
- baseURL: https://api.makeswift.com
  baseurl_source: declared
  description: The page API from Makeswift — 2 operation(s) for page.
  name: Makeswift Page API
  phrasing_intents:
  - id: page_PageController_createV6_v6
    intent: Create a page
    question: How do I add a new page to my site?
  - id: page_PageController_listV6_v6
    intent: List a site's pages
    question: What pages exist in my site?
  - id: page_PageController_getV6_v6
    intent: Get a page
    question: How do I fetch a single page by its ID or pathname?
  - id: page_PageController_updateV6_v6
    intent: Update a page
    question: How do I rename an existing page?
  - id: page_PageController_deleteV6_v6
    intent: Delete a page
    question: How do I remove a page from my site?
  phrasing_ops: 5
  slug: makeswift-page-api
- baseURL: https://api.makeswift.com
  baseurl_source: declared
  description: The site API from Makeswift — 3 operation(s) for site.
  name: Makeswift Site API
  phrasing_intents:
  - id: site_SiteController_createV2_v2
    intent: Create a site
    question: How do I create a new site in a workspace?
  - id: site_SiteController_listV2_v2
    intent: List sites in a workspace
    question: Which sites exist in my Makeswift workspace?
  - id: site_SiteController_getOneV2_v2
    intent: Get a site
    question: What is the host origin and default locale of one site?
  - id: site_SiteController_updateOneV2_v2
    intent: Update a site
    question: Can I change a site's host origin or default locale?
  - id: site_SiteController_deleteV2_v2
    intent: Delete a site
    question: How do I delete a site?
  - id: site_SiteController_duplicateV2_v2
    intent: Duplicate a site
    question: How do I copy a site with all its content?
  phrasing_ops: 6
  slug: makeswift-site-api
- baseURL: https://api.makeswift.com
  baseurl_source: declared
  description: The region API from Makeswift — 3 operation(s) for region.
  name: Makeswift Region API
  phrasing_intents:
  - id: region_RegionResourceApiController_createRegion_v1
    intent: Create a region
    question: How do I add a new region to a site locale?
  - id: region_RegionResourceApiController_listRegions_v1
    intent: List a site's regions
    question: Which regions exist in my site for a given locale?
  - id: region_RegionResourceApiController_createRegionsBatch_v1
    intent: Create many regions at once
    question: Can I create up to a thousand regions in one request?
  - id: region_RegionResourceApiController_getRegion_v1
    intent: Get a region
    question: How do I fetch one region's element tree?
  - id: region_RegionResourceApiController_updateRegion_v1
    intent: Replace a region's element tree
    question: How do I replace a region's elements?
  - id: region_RegionResourceApiController_deleteRegion_v1
    intent: Delete a region
    question: How do I delete a region without publishing?
  phrasing_ops: 6
  slug: makeswift-region-api
- baseURL: https://api.makeswift.com
  baseurl_source: declared
  description: The swatch API from Makeswift — 2 operation(s) for swatch.
  name: Makeswift Swatch API
  phrasing_intents:
  - id: swatch_SwatchResourceApiController_createSwatch_v4
    intent: Create a swatch
    question: How do I add a new swatch to my site?
  - id: swatch_SwatchResourceApiController_listSwatches_v4
    intent: List a site's swatches
    question: What color swatches are saved on my site?
  - id: swatch_SwatchResourceApiController_getSwatchById_v4
    intent: Get a swatch
    question: What hue, saturation and lightness does a swatch have?
  - id: swatch_SwatchResourceApiController_updateSwatch_v4
    intent: Update a swatch
    question: Can I change a swatch's hue or name?
  - id: swatch_SwatchResourceApiController_deleteSwatch_v4
    intent: Delete a swatch
    question: How do I remove a swatch from my site?
  phrasing_ops: 5
  slug: makeswift-swatch-api
- baseURL: https://api.makeswift.com
  baseurl_source: declared
  description: The typography API from Makeswift — 2 operation(s) for typography.
  name: Makeswift Typography API
  phrasing_intents:
  - id: typography_TypographyResourceApiController_createTypography_v4
    intent: Create a site typography style
    question: How do I define a new typography style for my site?
  - id: typography_TypographyResourceApiController_listTypographies_v4
    intent: List site typography styles
    question: What typography styles are defined for my site?
  - id: typography_TypographyResourceApiController_getTypographyById_v4
    intent: Get a site typography style
    question: How do I look up one typography style by ID?
  - id: typography_TypographyResourceApiController_updateTypography_v4
    intent: Update a site typography style
    question: Can I rename a typography style?
  - id: typography_TypographyResourceApiController_deleteTypography_v4
    intent: Delete a site typography
    question: How do I delete a custom font I uploaded to my site?
  phrasing_ops: 5
  slug: makeswift-typography-api
artifact_total: 19
collections:
- collection_type: open
  name: REST locale API
  slug: open-makeswift-locale-api
- collection_type: open
  name: REST locale page API
  slug: open-makeswift-page-api
- collection_type: open
  name: REST locale site API
  slug: open-makeswift-site-api
common:
- group: other
  href: https://artifacts.apis.io/makeswift/capabilities/makeswift-capability-edges.yml
  title: Makeswift Business Capability Map
  type: CapabilityMap
  url: capabilities/makeswift-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/makeswift/plans/makeswift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makeswift-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/makeswift/overlays/makeswift-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/makeswift-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://makeswift.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.makeswift.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://docs.makeswift.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.makeswift.com/developer/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.makeswift.com/developer/docs/get-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://makeswift.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://makeswift.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.makeswift.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.makeswift.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/makeswift
- group: operate
  title: ''
  type: StatusPage
  url: https://status.makeswift.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.makeswift.com/developer/changelog
- group: build
  href: https://artifacts.apis.io/makeswift/packages/makeswift-packages.yml
  title: ''
  type: Packages
  url: packages/makeswift-packages.yml
- group: build
  href: https://artifacts.apis.io/makeswift/packages/makeswift-packages.yml
  title: ''
  type: SDKs
  url: packages/makeswift-packages.yml
- group: build
  href: https://artifacts.apis.io/makeswift/cli/makeswift-cli.yml
  title: ''
  type: CLI
  url: cli/makeswift-cli.yml
- group: agent
  href: https://artifacts.apis.io/makeswift/mcp/makeswift-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/makeswift-mcp.yml
- group: agent
  href: https://artifacts.apis.io/makeswift/llms/makeswift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makeswift-llms.txt
- group: agent
  href: https://artifacts.apis.io/makeswift/well-known/makeswift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makeswift-well-known.yml
- group: design
  href: https://artifacts.apis.io/makeswift/lifecycle/makeswift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/makeswift-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/makeswift/security/makeswift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makeswift-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/makeswift/authentication/makeswift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/makeswift-authentication.yml
- group: agent
  href: https://artifacts.apis.io/makeswift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Makeswift is a composable visual page builder for marketing teams and developers, built for Next.js. It lets marketers visually design, edit, and publish modern web frontends while developers register their own React components and keep full control over hosting and code. Makeswift ships an official React runtime SDK (@makeswift/runtime), a CLI, and a REST API at api.makeswift.com for programmatically managing sites, pages, and locales, plus a hosted documentation MCP server for AI clients. Makeswift is backed by Techstars and partners closely with BigCommerce for composable commerce.
finops:
- has_sources: true
  method: derived
  name: Makeswift Finops
  primary_unit: subscription
  service_category: ''
  slug: makeswift-finops
  template: false
image: https://makeswift.com/
layout: provider
mcp_servers:
- description: ''
  name: Makeswift MCP Server
  slug: makeswift-mcp-yml
modified: '2026-07-20'
name: Makeswift
nav: Providers
network: true
overview: 'Makeswift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Locale API, Page API, Site API, and 3 more. Tagged areas include Company, Visual-Page-Builder, Website Builder, Next.js, and Headless CMS.


  The Makeswift catalog on APIs.io includes 1 Spectral governance ruleset.


  Makeswift''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, changelog, and 18 more developer resources.'
plans:
- name: Makeswift Plans Pricing
  plan_count: 7
  slug: makeswift-plans-pricing
- name: Makeswift Price Estimates
  plan_count: 0
  slug: makeswift-price-estimates
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Makeswift API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 3
  slug: makeswift-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.48
  coverage:
    artifact_dirs: 32
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 67.4
    developer_ergonomics: 69.2
    discoverability: 71.7
    operational_transparency: 33.3
  previous_composite: 53.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/makeswift/makeswift-2026-07-25T225954.png
security:
- kind: authentication
  name: Makeswift Authentication
  slug: makeswift-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Makeswift Domain Security
  slug: makeswift-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Configure Makeswift Localization
  slug: makeswift-configure-localization
  url: https://artifacts.apis.io/makeswift/skills/makeswift-configure-localization.md
- name: Manage Makeswift Pages
  slug: makeswift-manage-pages
  url: https://artifacts.apis.io/makeswift/skills/makeswift-manage-pages.md
- name: Manage Makeswift Sites
  slug: makeswift-manage-sites
  url: https://artifacts.apis.io/makeswift/skills/makeswift-manage-sites.md
slug: makeswift
tags:
- Company
- Visual-Page-Builder
- Website Builder
- Next.js
- Headless CMS
- Composable
- Content Management
- Web Development
- Developer Tools
website: https://makeswift.com/
---

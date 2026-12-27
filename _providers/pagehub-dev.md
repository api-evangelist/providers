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
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 110
  human_in_the_loop: 4
  name: PageHub Agentic Access
  operation_count: 182
  slug: pagehub-dev-agentic-access
  summary_line: 182 operations · 110 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: The block library and placing a block into a page.
  name: PageHub Blocks API
  slug: pagehub-dev-blocks-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: The site's chat bot.
  name: PageHub Chat API
  slug: pagehub-dev-chat-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: A site's collections and their rows. Reading them publicly is the content API.
  name: PageHub Collections API
  slug: pagehub-dev-collections-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: Reusable components (partials) of a site.
  name: PageHub Components API
  slug: pagehub-dev-components-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: The shared component library (blocks stored as Liquid).
  name: PageHub Components library API
  slug: pagehub-dev-components-library-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: The public headless content API.
  name: PageHub Content API
  slug: pagehub-dev-content-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: A site's custom domain.
  name: PageHub Domain API
  slug: pagehub-dev-domain-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: The emails a site sends, and the address they come from.
  name: PageHub Emails API
  slug: pagehub-dev-emails-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: A site's draft files (pages, partials, `theme.css`, `site.json`, ...).
  name: PageHub Files API
  slug: pagehub-dev-files-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: The HTML + Liquid authoring reference.
  name: PageHub Format API
  slug: pagehub-dev-format-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: A site's form submissions and the webhooks that deliver them.
  name: PageHub Forms API
  slug: pagehub-dev-forms-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: A site's revision timeline, what changed in each version, and restoring one to the draft.
  name: PageHub History API
  slug: pagehub-dev-history-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: A site's media library and direct uploads.
  name: PageHub Media API
  slug: pagehub-dev-media-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: 'The page records of a site: name, slug, URL pattern, SEO, access policy.'
  name: PageHub Pages API
  slug: pagehub-dev-pages-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: Curated theme bundles.
  name: PageHub Presets API
  slug: pagehub-dev-presets-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: Releases built by publishing.
  name: PageHub Releases API
  slug: pagehub-dev-releases-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: Client review comments pinned to a site's preview.
  name: PageHub Review API
  slug: pagehub-dev-review-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: Create, read, update, publish and delete sites.
  name: PageHub Sites API
  slug: pagehub-dev-sites-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: Public stock image and video search.
  name: PageHub Stock API
  slug: pagehub-dev-stock-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: Stripe catalog, checkout, orders and file downloads.
  name: PageHub Storefront API
  slug: pagehub-dev-storefront-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: Site members and invites.
  name: PageHub Team API
  slug: pagehub-dev-team-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: The template catalog.
  name: PageHub Templates API
  slug: pagehub-dev-templates-api
- baseURL: https://pagehub.dev
  baseurl_source: declared
  description: Called by PageHub on a white-label tenant's own server.
  name: PageHub Tenant webhooks API
  slug: pagehub-dev-tenant-webhooks-api
artifact_total: 41
asyncapis:
- description: ''
  name: Pagehub Dev Webhooks
  slug: pagehub-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pagehub-dev/capabilities/pagehub-dev-capability-edges.yml
  title: PageHub Business Capability Map
  type: CapabilityMap
  url: capabilities/pagehub-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pagehub-dev/agentic-access/pagehub-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pagehub-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pagehub-dev/plans/pagehub-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pagehub-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pagehub-dev/rules/pagehub-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/pagehub-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/pagehub-dev/json-ld/pagehub-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pagehub-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/pagehub-dev/vocabulary/pagehub-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pagehub-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pagehub-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pagehub-dev/asyncapi/pagehub-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pagehub-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pagehub-dev/data-model/pagehub-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pagehub-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/pagehub-dev/errors/pagehub-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pagehub-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pagehub-dev/conformance/pagehub-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pagehub-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pagehub-dev/llms/pagehub-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pagehub-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/pagehub-dev/well-known/pagehub-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pagehub-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/pagehub-dev/hosts/pagehub-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pagehub-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/pagehub-dev/vendors/pagehub-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pagehub-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/pagehub-dev/packages/pagehub-dev-packages.yml
  title: ''
  type: Packages
  url: packages/pagehub-dev-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@pagehub/sdk
- group: start
  title: ''
  type: Login
  url: https://pagehub.dev/signin
- group: other
  title: ''
  type: Leadership
  url: https://pagehub.dev/blocks/team
- group: start
  title: ''
  type: GettingStarted
  url: https://pagehub.dev/developers/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://pagehub.dev/developers/sdk
- group: auth
  href: https://artifacts.apis.io/pagehub-dev/authentication/pagehub-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pagehub-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pagehub-dev/security/pagehub-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pagehub-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pagehub.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://pagehub.dev/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pagehub.dev/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://pagehub.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pagehub.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pagehub.dev/terms
- group: operate
  title: ''
  type: Support
  url: https://pagehub.dev/contact
created: '2026-11-20'
description: PageHub is a free AI‑powered website builder that lets users create, edit, and publish sites using large language model agents such as Claude, ChatGPT, or custom agents. Founded by Will Bowman, the platform offers templates, white‑label options, and a MCP server for AI‑driven content generation. It includes a free tier with 1,000 AI credits and paid plans for higher usage. The service handles hosting, domain connections, and provides developer tools, SDKs, and API access for automation.
image: https://pagehub.dev/api/og?mode=marketing&page=home&title=Prompt+a+site.+Polish+it+visually.&description=Publish+it+to+your+own+domain.
json_schemas:
- name: DomainState
  property_count: 13
  slug: pagehub-dev-domain-state
- name: LibraryComponent
  property_count: 21
  slug: pagehub-dev-library-component
- name: SiteOrder
  property_count: 15
  slug: pagehub-dev-site-order
- name: Site
  property_count: 16
  slug: pagehub-dev-site
- name: SiteUpdated
  property_count: 17
  slug: pagehub-dev-site-updated
- name: StorefrontSettings
  property_count: 7
  slug: pagehub-dev-storefront-settings
jsonld:
- class_count: 51
  name: Pagehub Dev Context
  property_count: 215
  slug: pagehub-dev-context
layout: provider
modified: '2026-11-20'
name: PageHub
nav: Providers
network: true
overview: 'PageHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Blocks API, Chat API, Collections API, and 20 more. Tagged areas include Artificial Intelligence, Website Builder, No-Code, Low-Code, and Software-as-a-Service.


  The PageHub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PageHub''s developer surface includes getting-started guide, API reference, authentication, documentation, pricing, support, and 24 more developer resources.'
plans:
- name: PageHub Plans Pricing
  plan_count: 5
  slug: pagehub-dev-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: PageHub API Rules
  rule_count: 64
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 15
  slug: pagehub-dev-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 54.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.14
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: PageHub Authentication
  slug: pagehub-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: PageHub Domain Security
  slug: pagehub-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: pagehub-dev-create-collection-with-rows
  slug: pagehub-dev-create-collection-with-rows
  url: https://artifacts.apis.io/pagehub-dev/skills/pagehub-dev-create-collection-with-rows.md
- name: pagehub-dev-manage-checkout-config
  slug: pagehub-dev-manage-checkout-config
  url: https://artifacts.apis.io/pagehub-dev/skills/pagehub-dev-manage-checkout-config.md
- name: pagehub-dev-manage-page
  slug: pagehub-dev-manage-page
  url: https://artifacts.apis.io/pagehub-dev/skills/pagehub-dev-manage-page.md
- name: pagehub-dev-resend-form-submission-webhook
  slug: pagehub-dev-resend-form-submission-webhook
  url: https://artifacts.apis.io/pagehub-dev/skills/pagehub-dev-resend-form-submission-webhook.md
- name: pagehub-dev-search-and-upsert-stock-images
  slug: pagehub-dev-search-and-upsert-stock-images
  url: https://artifacts.apis.io/pagehub-dev/skills/pagehub-dev-search-and-upsert-stock-images.md
slug: pagehub-dev
tags:
- Artificial Intelligence
- Website Builder
- No-Code
- Low-Code
- Software-as-a-Service
- Free Tier
website: https://pagehub.dev/
---

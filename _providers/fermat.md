---
access_model:
  confidence: high
  label: Customer only
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.fermatcommerce.com/pricing (301 to root)
  - https://help.fermatcommerce.com/en/articles/14431099-fermat-mcp-connect-your-commerce-data-to-ai-tools
  - https://help.fermatcommerce.com/en/articles/14280269-fermat-pixel-v2-installation-guide-direct-script-google-tag-manager
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
  score: 46.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server exposing 64 read-only tools over FERMAT commerce data — product catalog, funnel analytics, ad performance, destination insights, experiments, session and behaviora
  name: FERMAT Platform MCP Server
  slug: fermat-platform-mcp-server
- baseURL: https://e.clairedefermat.com
  baseurl_source: declared
  description: First-party browser ES module (claire.mjs) a brand embeds to emit commerce telemetry to FERMAT. Exposes a window.fermat command queue with init, track and status methods, and six documented events — p
  name: FERMAT Pixel v2
  slug: fermat-pixel-v2
artifact_total: 13
asyncapis:
- description: 'Browser-to-FERMAT commerce telemetry. A brand installs the FERMAT Pixel v2 and calls window.fermat({ method: "track", eventName, properties }) for each of the six documented commerce events. Events ar'
  name: FERMAT Pixel v2 Event Ingest
  slug: fermat-pixel-asyncapi
common:
- group: company
  title: ''
  type: Website
  url: https://www.fermatcommerce.com/
- group: company
  title: ''
  type: About
  url: https://www.fermatcommerce.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.fermatcommerce.com/resources
- group: company
  title: ''
  type: Newsroom
  url: https://www.fermatcommerce.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://help.fermatcommerce.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.fermatcommerce.com/en/
- group: start
  title: ''
  type: Login
  url: https://app.fermatcommerce.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fermatcommerce.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fermatcommerce.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.fermatcommerce.com/en/articles/11588666-what-s-new-at-fermat-product-features-and-updates
- group: operate
  href: https://artifacts.apis.io/fermat/changelog/fermat-changelog.yml
  title: Fermat changelog (structured)
  type: ChangeLog
  url: changelog/fermat-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.fermatcommerce.com/subprocessor-list
- group: design
  href: https://artifacts.apis.io/fermat/conformance/fermat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fermat-conformance.yml
- group: auth
  href: https://artifacts.apis.io/fermat/security/fermat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fermat-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.fermatcommerce.com/en/
- group: docs
  title: FERMAT Platform MCP server — published 64-tool reference
  type: APIReference
  url: https://mcp.fermatcommerce.com/mcp/fermat-mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://help.fermatcommerce.com/en/articles/14431099-fermat-mcp-connect-your-commerce-data-to-ai-tools
- group: agent
  href: https://artifacts.apis.io/fermat/mcp/fermat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fermat-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fermat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/fermat/well-known/fermat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fermat-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fermat/authentication/fermat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fermat-authentication.yml
- group: design
  href: https://artifacts.apis.io/fermat/errors/fermat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fermat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fermat/conventions/fermat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fermat-conventions.yml
- group: design
  href: https://artifacts.apis.io/fermat/lifecycle/fermat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fermat-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/fermat/plans/fermat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fermat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fermat/rate-limits/fermat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fermat-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/fermat/packages/fermat-packages.yml
  title: ''
  type: Packages
  url: packages/fermat-packages.yml
- group: build
  href: https://artifacts.apis.io/fermat/packages/fermat-packages.yml
  title: ''
  type: SDKs
  url: packages/fermat-packages.yml
- group: design
  href: https://artifacts.apis.io/fermat/components/fermat-components.yml
  title: ''
  type: Components
  url: components/fermat-components.yml
- group: design
  href: https://artifacts.apis.io/fermat/data-model/fermat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fermat-data-model.yml
- group: docs
  href: https://artifacts.apis.io/fermat/asyncapi/fermat-pixel-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/fermat-pixel-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/fermat/llms/fermat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fermat-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fermat/terms/fermat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fermat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fermat/privacy/fermat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fermat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fermat/eligibility/fermat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fermat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fermat/ai-preferences/fermat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fermat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fermat/data-license/fermat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fermat-data-license.yml
created: '2026-07-17'
description: FERMÀT is an AI-native commerce platform that consolidates the shopper analytics, personalization, and experimentation stack into a single agentic system for direct-to-consumer and enterprise brands. It runs a closed loop — detect shopper behavior, recommend revenue-optimizing actions, generate adaptive storefront experiences and product pages, then feed performance signals back into detection — replacing tools like FullStory, Amplitude, Algolia, and Optimizely. FERMÀT integrates with ecommerce platforms including Shopify Plus, Salesforce Commerce Cloud, Adobe Commerce, and Oracle ATG via batch and streaming data syncs, and serves brands such as Glossier, GNC, Backcountry, AWAY, Travelpro, and TONAL. Surfaced as a portfolio company of Bain Capital Ventures, Greylock, and QED Investors.
finops:
- has_sources: true
  method: derived
  name: Fermat Finops
  primary_unit: ''
  service_category: ''
  slug: fermat-finops
  template: true
image: https://www.fermatcommerce.com/assets/marketing/brand/open-graph.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fermatcommerce.com requiring OAuth; 64 tools listed.
  name: Fermat Platform (External)
  slug: fermat-platform-external
modified: '2026-08-13'
name: Fermat
nav: Providers
network: true
overview: 'Fermat is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Pixel v2, and 1 more. Tagged areas include Company, Commerce, E-Commerce, Personalization, and Analytics.


  The Fermat catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Fermat''s developer surface includes engineering blog, support, changelog, documentation, API reference, getting-started guide, authentication, and 30 more developer resources.'
plans:
- name: Fermat Plans Pricing
  plan_count: 0
  slug: fermat-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Fermat Rate Limits
  slug: fermat-rate-limits
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 43.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.04
  coverage:
    artifact_dirs: 31
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 44.8
    developer_ergonomics: 55.2
    discoverability: 76.7
    operational_transparency: 14.3
  previous_composite: 45.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fermat/fermat-2026-07-25T214339.png
security:
- kind: authentication
  name: Fermat Authentication
  slug: fermat-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Fermat Domain Security
  slug: fermat-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: fermat-ad-performance-review
  slug: fermat-ad-performance-review
  url: https://artifacts.apis.io/fermat/skills/fermat-ad-performance-review.md
- name: fermat-friction-and-anomaly-triage
  slug: fermat-friction-and-anomaly-triage
  url: https://artifacts.apis.io/fermat/skills/fermat-friction-and-anomaly-triage.md
- name: fermat-funnel-and-experiment-readout
  slug: fermat-funnel-and-experiment-readout
  url: https://artifacts.apis.io/fermat/skills/fermat-funnel-and-experiment-readout.md
- name: fermat-pixel-install-and-verify
  slug: fermat-pixel-install-and-verify
  url: https://artifacts.apis.io/fermat/skills/fermat-pixel-install-and-verify.md
slug: fermat
tags:
- Company
- Commerce
- E-Commerce
- Personalization
- Analytics
- Conversion Rate Optimization
- Artificial Intelligence
- Merchandising
- MCP
- Agentic Commerce
- Session Replay
- Experimentation
- Attribution
website: https://www.fermatcommerce.com/
---

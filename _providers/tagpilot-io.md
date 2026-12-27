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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.tagpilot.io
  baseurl_source: declared
  description: Read-only REST API (GET under https://api.tagpilot.io/integrations/v1/lead-tracking/projects) for reading Lead Tracking data with a tpk_ Bearer API key - projects, per-day/per-channel lead and CRM-sta
  name: Tag Pilot Lead Tracking API
  slug: tagpilot-io-api
artifact_total: 13
asyncapis:
- description: ''
  name: Tagpilot Io Webhooks
  slug: tagpilot-io-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/tagpilot-io/rate-limits/tagpilot-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tagpilot-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tagpilot-io/plans/tagpilot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tagpilot-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tagpilot-io/rules/tagpilot-io-rules.yml
  title: ''
  type: Spectral
  url: rules/tagpilot-io-rules.yml
- group: design
  href: https://artifacts.apis.io/tagpilot-io/json-ld/tagpilot-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tagpilot-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/tagpilot-io/vocabulary/tagpilot-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tagpilot-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tagpilot-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tagpilot-io/asyncapi/tagpilot-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tagpilot-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tagpilot-io/data-model/tagpilot-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tagpilot-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/tagpilot-io/cli/tagpilot-io-cli.yml
  title: ''
  type: CLI
  url: cli/tagpilot-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/tagpilot-io/changelog/tagpilot-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tagpilot-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/tagpilot-io/conventions/tagpilot-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tagpilot-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tagpilot-io/authentication/tagpilot-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tagpilot-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/tagpilot-io/lifecycle/tagpilot-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tagpilot-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tagpilot-io/errors/tagpilot-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tagpilot-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tagpilot-io/conformance/tagpilot-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tagpilot-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/tagpilot-io/overlays/tagpilot-io-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tagpilot-io-openapi-generated-overlay.yaml
- group: build
  href: https://artifacts.apis.io/tagpilot-io/mcp/tagpilot-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tagpilot-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tagpilot-io/mcp/tagpilot-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tagpilot-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/tagpilot-io/hosts/tagpilot-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tagpilot-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/tagpilot-io/integrations/tagpilot-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tagpilot-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tagpilot-io/vendors/tagpilot-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tagpilot-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/tagpilot-io/packages/tagpilot-io-packages.yml
  title: ''
  type: SDKs
  url: packages/tagpilot-io-packages.yml
- group: build
  href: https://artifacts.apis.io/tagpilot-io/packages/tagpilot-io-packages.yml
  title: ''
  type: Packages
  url: packages/tagpilot-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/tagpilot-io/security/tagpilot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tagpilot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tagpilot.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tagpilot.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tagpilot.io/guides/
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.tagpilot.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://tagpilot.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.tagpilot.io/
- group: operate
  title: ''
  type: Support
  url: https://tagpilot.io/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tagpilot
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tagpilot.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tagpilot.io/privacy-policy/
created: '2026-12-24'
description: Tag Pilot, a Tag Concierge product from Tag Concierge sp. z o.o. (Kraków, Poland), provides tracking for online businesses, carrying events from stores and CRMs to ad and analytics platforms. Its products include Google Tag Manager ecommerce plugins for WooCommerce, PrestaShop and Shopify, server-side GTM hosting, event monitoring, profit and lead tracking, and free read-only MCP servers for Google Analytics 4 and Google Search Console that connect Claude, Cursor and other MCP clients to analytics data (the GA4 MCP is published as @tagpilot/ga4-mcp).
image: https://tagpilot.io/og/default.png
json_schemas:
- name: GetIntegrationsV1LeadTrackingProjectsProjectidReportResponse
  property_count: 17
  slug: tagpilot-io-get-integrations-v1-lead-tracking-projects-projectid-report-response
- name: GetIntegrationsV1LeadTrackingProjectsProjectidResponse
  property_count: 6
  slug: tagpilot-io-get-integrations-v1-lead-tracking-projects-projectid-response
- name: GetIntegrationsV1LeadTrackingProjectsResponse
  property_count: 1
  slug: tagpilot-io-get-integrations-v1-lead-tracking-projects-response
jsonld:
- class_count: 3
  name: Tagpilot Io Context
  property_count: 17
  slug: tagpilot-io-context
layout: provider
mcp_servers:
- description: 'Free, read-only MCP server by Tag Pilot (Tag Concierge sp. z o.o.) that reads Google Analytics 4 data for the signed-in Google account. Distributed as a local stdio npm package (@tagpilot/ga4-mcp), a '
  name: Tag Pilot GA4 MCP
  slug: tag-pilot-ga4-mcp
modified: '2026-12-24'
name: Tag Pilot
nav: Providers
network: true
overview: 'Tag Pilot is listed with 1 API on the [APIs.io](https://apis.io/) network: Lead Tracking API. Tagged areas include Company, Analytics, Google Analytics 4, Google Tag Manager, and Ecommerce Tracking.


  The Tag Pilot catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tag Pilot''s developer surface includes CLI, changelog, authentication, documentation, getting-started guide, pricing, support, and 27 more developer resources.'
plans:
- name: Tag Pilot Plans Pricing
  plan_count: 13
  slug: tagpilot-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: Tag Pilot Rate Limits
  slug: tagpilot-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Tag Pilot API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: tagpilot-io-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 46.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.03
  coverage:
    artifact_dirs: 27
    catalog_earned: 79.8
    catalog_earned_first_party: 20.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 31.7
    developer_ergonomics: 55.2
    discoverability: 65.0
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tag Pilot Authentication
  slug: tagpilot-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tag Pilot Domain Security
  slug: tagpilot-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: tagpilot-lead-tracking-report
  slug: tagpilot-io-lead-tracking-report
  url: https://artifacts.apis.io/tagpilot-io/skills/tagpilot-io-lead-tracking-report.md
slug: tagpilot-io
tags:
- Company
- Analytics
- Google Analytics 4
- Google Tag Manager
- Ecommerce Tracking
- Server-Side Tracking
- MCP
- Marketing
website: https://tagpilot.io/
---

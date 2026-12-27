---
access_model:
  confidence: high
  label: Sales-gated partner API
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://developers.jeeng.com/docs/publisher-overview
  - https://developers.jeeng.com/docs/advertiser-overview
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 31.4
  scored_at: '2026-12-26'
api_count: 6
apis:
- baseURL: https://powerinbox.azure-api.net/
  baseurl_source: declared
  description: The Management API from Jeeng — 3 operation(s) for management.
  name: Jeeng Management API
  slug: jeeng-management-api
- baseURL: https://powerinbox.azure-api.net/
  baseurl_source: declared
  description: The Reporting API from Jeeng — 6 operation(s) for reporting.
  name: Jeeng Reporting API
  slug: jeeng-reporting-api
- baseURL: https://login.microsoftonline.com
  baseurl_source: contract
  description: The Revenuestripe.onmicrosoft.com API from Jeeng — 1 operation(s) for revenuestripe.onmicrosoft.com.
  name: Jeeng Revenuestripe.onmicrosoft.com API
  slug: jeeng-revenuestripe-onmicrosoft-com-api
artifact_total: 17
collections:
- collection_type: open
  name: Jeeng Email Monetization — Advertisers API
  slug: open-jeeng-advertisers
- collection_type: open
  name: Jeeng Email Monetization — Authentication (OAuth 2.0 token)
  slug: open-jeeng-authentication
- collection_type: open
  name: Jeeng Email Monetization — Publishers API
  slug: open-jeeng-publishers
common:
- group: other
  title: OpenWeb
  type: ParentCompany
  url: https://apis.io/providers/openweb/
- group: other
  href: https://artifacts.apis.io/jeeng/capabilities/jeeng-capability-edges.yml
  title: Jeeng Business Capability Map
  type: CapabilityMap
  url: capabilities/jeeng-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/jeeng/overlays/jeeng-advertisers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jeeng-advertisers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/jeeng/overlays/jeeng-publishers-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jeeng-publishers-overlay.yaml
- group: other
  href: https://artifacts.apis.io/jeeng/overlays/jeeng-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jeeng-authentication-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://jeeng.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.jeeng.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.jeeng.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.jeeng.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.jeeng.com/docs/getting-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jeeng.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jeeng.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.jeeng.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.jeeng.com/news/
- group: start
  title: ''
  type: Login
  url: https://manage.jeeng.com/
- group: auth
  href: https://artifacts.apis.io/jeeng/security/jeeng-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jeeng-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/jeeng/llms/jeeng-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jeeng-llms.txt
- group: auth
  href: https://artifacts.apis.io/jeeng/authentication/jeeng-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jeeng-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jeeng/scopes/jeeng-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jeeng-scopes.yml
- group: design
  href: https://artifacts.apis.io/jeeng/conventions/jeeng-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jeeng-conventions.yml
- group: design
  href: https://artifacts.apis.io/jeeng/errors/jeeng-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jeeng-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jeeng/lifecycle/jeeng-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jeeng-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jeeng/conformance/jeeng-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jeeng-conformance.yml
- group: design
  href: https://artifacts.apis.io/jeeng/data-model/jeeng-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jeeng-data-model.yml
- group: build
  href: https://artifacts.apis.io/jeeng/packages/jeeng-packages.yml
  title: ''
  type: Packages
  url: packages/jeeng-packages.yml
- group: commercial
  href: https://artifacts.apis.io/jeeng/plans/jeeng-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jeeng-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jeeng/rate-limits/jeeng-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jeeng-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/jeeng/mcp/jeeng-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jeeng-mcp.yml
- group: build
  href: https://artifacts.apis.io/jeeng/mcp/jeeng-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/jeeng-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/jeeng/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/jeeng/terms/jeeng-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jeeng-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jeeng/eligibility/jeeng-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jeeng-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jeeng/ai-preferences/jeeng-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jeeng-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jeeng/data-license/jeeng-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jeeng-data-license.yml
created: '2026-07-17'
description: 'Jeeng (formerly PowerInbox, acquired by OpenWeb in 2022 and now marketed as OpenWeb Email Monetization) is a multichannel monetization and audience-engagement platform for digital publishers. It helps publishers grow first-party, opt-in audiences and generate advertising revenue across email newsletters, websites, push notifications, and newsreader apps, reaching more than 150M opt-in subscribers. Its products — AdFill, AdServe, AdMarket, and Renderer — fill vacant ad inventory with monetized content, extend direct ad campaigns into email through existing ad servers, connect advertisers to opt-in audiences, and streamline Google Ad Manager ad-ops workflows. Publisher integration is handled through merge tags, per-newsletter ad tags, and cs_email tracking parameters plus direct Google Ad Manager integration; campaigns and reporting are managed through the portal at manage.jeeng.com. Jeeng also publishes partner Reporting & Management APIs at developers.jeeng.com — an advertiser
  API for campaign line and creative management plus campaign/performance reporting, and a publisher API for container, placement and publisher performance reporting — served from powerinbox.azure-api.net behind Microsoft Entra ID OAuth 2.0 client-credentials tokens. API access is not self-serve: an account manager provisions the client id and client secret.'
finops:
- has_sources: true
  method: derived
  name: Jeeng Finops
  primary_unit: ''
  service_category: ''
  slug: jeeng-finops
  template: true
image: https://www.jeeng.com/wp-content/uploads/2022/04/Jeeng_w_OW.png
layout: provider
mcp_servers:
- description: 'Jeeng serves an MCP endpoint at https://developers.jeeng.com/mcp. It is the documentation MCP that ships with the ReadMe developer hub — it exposes the docs corpus to an agent, NOT the advertiser and '
  name: Jeeng MCP Server
  slug: jeeng-mcp-yml
modified: '2026-08-12'
name: Jeeng
nav: Providers
network: true
overview: 'Jeeng publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Management API, Reporting API, and Revenuestripe.onmicrosoft.com API. Tagged areas include Company, Advertising, Publishing, Email, and Push Notifications.


  The Jeeng catalog on APIs.io includes 1 Spectral governance ruleset.


  Jeeng''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 28 more developer resources.'
plans:
- name: Jeeng Plans Pricing
  plan_count: 0
  slug: jeeng-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Jeeng Rate Limits
  slug: jeeng-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Jeeng API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 3
  slug: jeeng-rules
scopes:
- name: Jeeng Scopes
  scope_count: 1
  slug: jeeng-scopes
  summary_line: 1 scope · client_credentials
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.07
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 65.9
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jeeng/jeeng-2026-07-25T223120.png
security:
- kind: authentication
  name: Jeeng Authentication
  slug: jeeng-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Jeeng Domain Security
  slug: jeeng-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: jeeng-manage-a-campaign-line
  slug: jeeng-manage-a-campaign-line
  url: https://artifacts.apis.io/jeeng/skills/jeeng-manage-a-campaign-line.md
- name: jeeng-pull-a-publisher-inventory-report
  slug: jeeng-pull-a-publisher-inventory-report
  url: https://artifacts.apis.io/jeeng/skills/jeeng-pull-a-publisher-inventory-report.md
- name: jeeng-pull-an-advertiser-campaign-report
  slug: jeeng-pull-an-advertiser-campaign-report
  url: https://artifacts.apis.io/jeeng/skills/jeeng-pull-an-advertiser-campaign-report.md
slug: jeeng
tags:
- Company
- Advertising
- Publishing
- Email
- Push Notifications
- Monetization
- AdTech
- Newsletters
- Audience Engagement
- Reporting
- Analytics
- OData
- OAuth
- Authentication
website: https://jeeng.com
---

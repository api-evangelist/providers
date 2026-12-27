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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: News Break Agentic Access
  operation_count: 28
  slug: news-break-agentic-access
  summary_line: 28 operations · 19 acting
api_count: 2
apis:
- baseURL: https://business.newsbreak.com/business-api/v1
  baseurl_source: declared
  description: Account-level spending caps and remaining budget.
  name: News Break Account Billing API
  slug: news-break-account-billing-api
- baseURL: https://business.newsbreak.com/business-api/v1
  baseurl_source: declared
  description: Ad accounts under an organization and the users who can access them.
  name: News Break Ad Account API
  slug: news-break-ad-account-api
- baseURL: https://business.newsbreak.com/business-api/v1
  baseurl_source: declared
  description: Ads and their creatives, plus creative asset upload.
  name: News Break Ad API
  slug: news-break-ad-api
- baseURL: https://business.newsbreak.com/business-api/v1
  baseurl_source: declared
  description: 'Ad sets: budget, bidding, schedule, platforms and audience targeting.'
  name: News Break Ad Set API
  slug: news-break-ad-set-api
- baseURL: https://business.newsbreak.com/business-api/v1
  baseurl_source: declared
  description: 'Campaigns: the objective-level container for ad sets.'
  name: News Break Campaign API
  slug: news-break-campaign-api
- baseURL: https://business.newsbreak.com/business-api/v1
  baseurl_source: declared
  description: Conversion tracking events (pixel and postback).
  name: News Break Event Management API
  slug: news-break-event-management-api
- baseURL: https://business.newsbreak.com/business-api/v1
  baseurl_source: declared
  description: Organizations the calling user administers.
  name: News Break Organization API
  slug: news-break-organization-api
- baseURL: https://business.newsbreak.com/business-api/v1
  baseurl_source: declared
  description: Synchronous and saved custom performance reports.
  name: News Break Report API
  slug: news-break-report-api
- baseURL: https://msp-platform.newsbreak.com
  baseurl_source: contract
  description: Aggregated monetization performance reporting for MSP organizations and apps.
  name: News Break Reporting API
  slug: news-break-reporting-api
arazzos:
- description: Resolve the caller's organization and ad account, create a campaign, attach a tracking event, create an ad set with budget, bidding and targeting, upload the creative asset to the NewsBreak CDN, and c
  name: Launch a NewsBreak advertising campaign
  slug: news-break-launch-campaign
- description: Pull a last-7-days performance report for an ad account, list its campaigns, and pause a chosen campaign by toggling its status to OFF. Read-only steps are safe to retry; the status toggle is not idem
  name: Report on a NewsBreak ad account and pause underperforming campaigns
  slug: news-break-pause-and-report
artifact_total: 21
collections:
- collection_type: open
  name: NewsBreak Advertising API
  slug: open-news-break-advertising
- collection_type: open
  name: NewsBreak MSP Monetization Reporting API
  slug: open-news-break-monetization-reporting
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.newsbreak.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/news-break/capabilities/news-break-capability-edges.yml
  title: News Break Business Capability Map
  type: CapabilityMap
  url: capabilities/news-break-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/news-break/overlays/news-break-advertising-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/news-break-advertising-overlay.yaml
- group: other
  href: https://artifacts.apis.io/news-break/overlays/news-break-monetization-reporting-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/news-break-monetization-reporting-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/news-break/agentic-access/news-break-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/news-break-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/news-break/security/news-break-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/news-break-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.newsbreak.com/
- group: company
  title: ''
  type: About
  url: https://www.newsbreak.com/who-we-are
- group: start
  title: ''
  type: DeveloperPortal
  url: https://advertising-api.newsbreak.com/hc/en-us
- group: docs
  title: ''
  type: Documentation
  url: https://advertising-api.newsbreak.com/hc/en-us
- group: docs
  title: ''
  type: APIReference
  url: https://advertising-api.newsbreak.com/hc/en-us/categories/37825505060237-API-Reference
- group: start
  title: ''
  type: GettingStarted
  url: https://advertising-api.newsbreak.com/hc/en-us/articles/43889846961037-API-Integration-Guide
- group: operate
  title: ''
  type: Support
  url: https://help.newsbreak.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.newsbreak.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://business.newsbreak.com/
- group: start
  title: ''
  type: Login
  url: https://business.newsbreak.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.newsbreak.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.newsbreak.com/privacy
- group: auth
  href: https://artifacts.apis.io/news-break/authentication/news-break-authentication.yml
  title: ''
  type: Authentication
  url: authentication/news-break-authentication.yml
- group: operate
  href: https://artifacts.apis.io/news-break/rate-limits/news-break-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/news-break-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/news-break/errors/news-break-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/news-break-problem-types.yml
- group: design
  href: https://artifacts.apis.io/news-break/conventions/news-break-conventions.yml
  title: ''
  type: Conventions
  url: conventions/news-break-conventions.yml
- group: design
  href: https://artifacts.apis.io/news-break/data-model/news-break-data-model.yml
  title: ''
  type: DataModel
  url: data-model/news-break-data-model.yml
- group: design
  href: https://artifacts.apis.io/news-break/lifecycle/news-break-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/news-break-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/news-break/changelog/news-break-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/news-break-changelog.yml
- group: design
  href: https://artifacts.apis.io/news-break/conformance/news-break-conformance.yml
  title: ''
  type: Conformance
  url: conformance/news-break-conformance.yml
- group: agent
  href: https://artifacts.apis.io/news-break/well-known/news-break-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/news-break-well-known.yml
- group: agent
  href: https://artifacts.apis.io/news-break/llms/news-break-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/news-break-llms.txt
- group: agent
  href: https://artifacts.apis.io/news-break/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/news-break/mcp/news-break-mcp.yml
  title: ''
  type: MCPCandidate
  url: mcp/news-break-mcp.yml
- group: design
  href: https://artifacts.apis.io/news-break/arazzo/news-break-launch-campaign.yml
  title: Launch a NewsBreak advertising campaign
  type: Arazzo
  url: arazzo/news-break-launch-campaign.yml
- group: design
  href: https://artifacts.apis.io/news-break/arazzo/news-break-pause-and-report.yml
  title: Report on a NewsBreak ad account and pause campaigns
  type: Arazzo
  url: arazzo/news-break-pause-and-report.yml
- group: commercial
  href: https://artifacts.apis.io/news-break/terms/news-break-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/news-break-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/news-break/privacy/news-break-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/news-break-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/news-break/eligibility/news-break-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/news-break-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/news-break/ai-preferences/news-break-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/news-break-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/news-break/data-license/news-break-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/news-break-data-license.yml
created: '2026-08-01'
description: 'NewsBreak is the leading local news and information platform in the United States, operated by Particle Media, Inc., a Delaware corporation founded in Silicon Valley in 2015 and launched as a mobile app in 2016. Its AI-powered platform serves more than 40 million Americans a month with local news, alerts, crime maps, weather, events and community content, connecting local users, local content creators and local businesses at scale. NewsBreak exposes two developer surfaces. The NewsBreak Advertising API (NewsBreak API for Business) lets technology companies, direct advertisers and agencies programmatically manage the NewsBreak Ads Manager: organizations and ad accounts, ad-account user roles, campaigns, ad sets with budget, bidding, inventory platforms and audience targeting, ads and creative asset upload, account spending caps, conversion tracking events, and multidimensional performance reporting. The NewsBreak MSP Monetization Reporting API serves the supply side, returning
  impressions, revenue, publisher net revenue and eCPM for publishers and monetization partners. NewsBreak also publishes an llms.txt that scopes AI access to its verified local-business content surface.'
image: https://static.newsbreak.com/static/favicon-32x32.png
layout: provider
modified: '2026-10-06'
name: News Break
nav: Providers
network: true
overview: 'News Break publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account Billing API, Ad Account API, Ad API, and 6 more. Tagged areas include Company, Advertising, AdTech, News, and Media.


  The News Break catalog on APIs.io includes 1 Spectral governance ruleset.


  News Break''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 30 more developer resources.'
random_paper: 7
rate_limits:
- limit_count: 9
  name: News Break Rate Limits
  slug: news-break-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: News Break API Rules
  rule_count: 72
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 7
  slug: news-break-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.58
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 59.2
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/news-break/news-break-2026-08-07T185122.png
security:
- kind: authentication
  name: News Break Authentication
  slug: news-break-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: News Break Domain Security
  slug: news-break-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Launch a NewsBreak advertising campaign
  slug: news-break-launch-a-campaign
  url: https://artifacts.apis.io/news-break/skills/news-break-launch-a-campaign.md
- name: Manage NewsBreak ad accounts, users and spending caps
  slug: news-break-manage-accounts-and-budgets
  url: https://artifacts.apis.io/news-break/skills/news-break-manage-accounts-and-budgets.md
- name: Report on NewsBreak ad performance
  slug: news-break-report-on-performance
  url: https://artifacts.apis.io/news-break/skills/news-break-report-on-performance.md
slug: news-break
tags:
- Company
- Advertising
- AdTech
- News
- Media
- Local News
- Publishing
- Monetization
- Campaign Management
- Reporting
- Analytics
- Content
website: https://www.newsbreak.com/
---

---
access_model:
  confidence: high
  label: Free tier, self-service sign-up
  onboarding: unknown
  pricing: freemium
  public: true
  source:
  - https://www.yesware.com/plans-and-pricing
  - https://www.yesware.com/sign-up
  trial: true
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.yesware.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.yesware.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.yesware.com/docs/getting-started-with-yesware
- group: operate
  title: ''
  type: Support
  url: mailto:support@yesware.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.yesware.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://www.yesware.com/blog/
- group: build
  title: ''
  type: Integrations
  url: https://www.yesware.com/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yesware.com/plans-and-pricing
- group: commercial
  href: https://artifacts.apis.io/yesware/plans/yesware-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yesware-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yesware/rate-limits/yesware-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yesware-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/yesware/lifecycle/yesware-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yesware-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.yesware.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.yesware.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.yesware.com/user/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.yesware.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yesware.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Yesware
- group: agent
  href: https://artifacts.apis.io/yesware/llms/yesware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yesware-llms.txt
- group: auth
  href: https://artifacts.apis.io/yesware/security/yesware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yesware-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/yesware/security/yesware-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/yesware-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/yesware/security/yesware-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/yesware-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.yesware.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.yesware.com/security/
- group: commercial
  href: https://artifacts.apis.io/yesware/terms/yesware-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yesware-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yesware/privacy/yesware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yesware-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yesware/compliance/yesware-compliance.yml
  title: ''
  type: Attestations
  url: compliance/yesware-compliance.yml
- group: other
  href: https://artifacts.apis.io/yesware/eligibility/yesware-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yesware-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/yesware/data-license/yesware-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yesware-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Yesware ships only an end-user product — every one of the 81 pages in docs.yesware.com's sitemap is Gmail/Outlook product help, no API host resolves (api.yesware.com does not exist in DNS), and Yesware's own retired help-center article "Does Yesware have a public-facing API instead of a Google extension?" answered no.
  evidence:
  - status: 200
    url: https://docs.yesware.com/sitemap.xml
  - status: 404
    url: https://www.yesware.com/.well-known/agent-card.json
  - status: 404
    url: https://www.yesware.com/.well-known/api-catalog
  - status: 301
    url: https://support.yesware.com/hc/en-us/articles/15420545065623-How-many-API-calls-does-Yesware-use
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Yesware is a sales engagement and email productivity platform that lives inside Gmail and Outlook, helping sales teams track email opens, link clicks, and attachment views in real time, run multi-touch outreach campaigns and sequences, use shared email templates, schedule meetings, and prospect from a database of 100M+ B2B contacts. It provides bi-directional Salesforce sync to log activities automatically and reporting dashboards on template and team performance. Yesware has been part of Vendasta since October 2022. It does not expose a public developer REST API, GraphQL endpoint, webhook catalog, MCP server or agent card — its own help center answered "does Yesware have a public-facing API" with no, and its entire documentation set at docs.yesware.com is end-user product help. The integration surface is delivered through Salesforce sync, native Gmail/Outlook inbox extensions, LinkedIn, Zoom, Google Meet and Microsoft Teams connectors, and third-party iPaaS platforms. The most
  machine-readable surface Yesware operates is its Atlassian Statuspage. It was surfaced as a portfolio company of Battery Ventures and GV and profiled in the API Evangelist network.
image: https://cdn.prod.website-files.com/6036bf3265493cd8d57a7527/62aa0d96e8c9ac7fb2d2528b_882b3fdf09a3292fea8075d218f74d92_yesware-featured-image.png
layout: provider
modified: '2026-08-13'
name: Yesware
nav: Providers
network: true
overview: 'Yesware is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales Engagement, Email Tracking, Sales Productivity, and CRM.


  Yesware''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 22 more developer resources.'
plans:
- name: Yesware Plans Pricing
  plan_count: 4
  slug: yesware-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Yesware Rate Limits
  slug: yesware-rate-limits
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 28.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.73
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 29.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yesware/yesware-2026-09-02T171251.png
security:
- kind: domain-security
  name: Yesware Domain Security
  slug: yesware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Yesware Vulnerability Disclosure
  slug: yesware-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Yesware Trust Center
  slug: yesware-trust-center
  summary_line: SOC 2 Type II, Skyhigh CloudTrust Enterprise-Ready, GDPR, Salesforce Security Review
slug: yesware
tags:
- Company
- Sales Engagement
- Email Tracking
- Sales Productivity
- CRM
- Salesforce
- Outreach
- Email Marketing
- Sales Enablement
- Gmail
- Outlook
website: https://www.yesware.com
---

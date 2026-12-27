---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://groupboss.io/
- group: operate
  title: ''
  type: Support
  url: https://groupboss.io/help/
- group: company
  title: ''
  type: Blog
  url: https://groupboss.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://groupboss.io/blog/rss/
- group: commercial
  title: ''
  type: Pricing
  url: https://groupboss.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.groupboss.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://groupboss.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://groupboss.io/privacy-policy
- group: operate
  title: ''
  type: FAQ
  url: https://groupboss.io/faq
- group: build
  title: ''
  type: Integrations
  url: https://groupboss.io/integrations
- group: other
  title: ''
  type: Download
  url: https://chromewebstore.google.com/detail/groupboss/gakcpcoikgklfbajjkdaomcfkpeiobfl
- group: operate
  href: https://artifacts.apis.io/groupboss/changelog/groupboss-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/groupboss-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/groupboss/plans/groupboss-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groupboss-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/groupboss/rate-limits/groupboss-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/groupboss-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/groupboss/conformance/groupboss-conformance.yml
  title: ''
  type: Conformance
  url: conformance/groupboss-conformance.yml
- group: agent
  href: https://artifacts.apis.io/groupboss/llms/groupboss-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groupboss-llms.txt
- group: agent
  title: ''
  type: LlmsText
  url: https://groupboss.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/groupboss/security/groupboss-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groupboss-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/groupboss/terms/groupboss-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/groupboss-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/groupboss/privacy/groupboss-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/groupboss-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/groupboss/eligibility/groupboss-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/groupboss-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/groupboss/ai-preferences/groupboss-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/groupboss-ai-preferences.yml
coverage:
  checked: '2026-08-12'
  detail: Groupboss is a Chrome-extension SaaS that consumes ~30 other providers' APIs using the customer's own API keys and publishes none of its own — groupboss.io /api and /developers both return an untitled catch-all shell byte-identical to a nonsense path, and no spec answered on groupboss.io, app.groupboss.io, api.groupboss.com or support.groupboss.io.
  evidence:
  - status: 200
    url: https://groupboss.io/api
  - status: 200
    url: https://groupboss.io/developers
  - status: 200
    url: https://api.groupboss.com/openapi.json
  - status: 404
    url: https://support.groupboss.io/openapi.json
  - status: 404
    url: https://groupboss.io/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: Groupboss is a Facebook Group lead-generation and member-onboarding tool sold as a Chrome extension paired with a hosted web app. When someone requests to join a Facebook Group, Groupboss captures the answers to the group's membership questions — including the email address — approves or declines the member automatically against rules the admin sets, and pushes the captured lead into Google Sheets and into the admin's email marketing platform or CRM. It ships connectors for roughly thirty destinations including Mailchimp, ActiveCampaign, Klaviyo, Brevo, GetResponse, Kit, Drip, MailerLite, Omnisend, HubSpot, Zoho CRM, GoHighLevel, Airtable, FluentCRM, ClickFunnels and Systeme.io. Those connectors are one-directional and consume the customer's own API key for each destination platform; Groupboss itself publishes no public API, no webhooks and no developer program, so it is a pure API consumer rather than an API producer.
image: https://d3lonve0ytqgeg.cloudfront.net/media/logo.png
layout: provider
modified: '2026-08-12'
name: Groupboss
nav: Providers
network: true
overview: 'Groupboss is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lead Generation, Marketing, Marketing Automation, and Email Marketing.


  Groupboss'' developer surface includes support, engineering blog, pricing, FAQ, changelog, and 17 more developer resources.'
plans:
- name: Groupboss Plans Pricing
  plan_count: 3
  slug: groupboss-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Groupboss Rate Limits
  slug: groupboss-rate-limits
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 23.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.4
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 23.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/groupboss/groupboss-2026-09-02T145639.png
security:
- kind: domain-security
  name: Groupboss Domain Security
  slug: groupboss-domain-security
  summary_line: TLSv1.3 · DMARC
slug: groupboss
tags:
- Company
- Lead Generation
- Marketing
- Marketing Automation
- Email Marketing
- CRM
- Social Media
- Community
- Browser Extension
- Software-as-a-Service
website: https://groupboss.io/
---

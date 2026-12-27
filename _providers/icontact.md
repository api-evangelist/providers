---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.icontact.com/icp/
  baseurl_source: declared
  description: REST API v2.2 for managing contacts, lists, segments, campaigns, messages, sends, and reporting inside the iContact email marketing platform. Authentication uses custom HTTP headers including API-AppI
  name: iContact REST API
  slug: rest-api
artifact_total: 13
asyncapis:
- description: 'Derived AsyncAPI description of the four contact-lifecycle webhook events iContact documents at https://help.icontact.com/customers/s/article/Web-Hooks-iContact-API. NOT A PROVIDER ARTIFACT. iContact '
  name: iContact Webhooks
  slug: icontact-webhooks-asyncapi
- description: ''
  name: Icontact Webhooks
  slug: icontact-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/icontact/rate-limits/icontact-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/icontact-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/icontact/security/icontact-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icontact-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/icontact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/icontact
- group: company
  title: ''
  type: Website
  url: https://www.icontact.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.icontact.com/customers/s/article/API-Developer-Portal
- group: docs
  title: ''
  type: Documentation
  url: https://help.icontact.com/customers/s/article/Documentation-iContact-API
- group: docs
  title: ''
  type: APIReference
  url: https://help.icontact.com/customers/s/article/Resource-Call-References-List-iContact-API
- group: start
  title: ''
  type: GettingStarted
  url: https://help.icontact.com/customers/s/article/API-Getting-Started-Guide
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.icontact.com/customers/s/
- group: operate
  title: ''
  type: Support
  url: https://www.icontact.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.icontact.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/icontact/plans/icontact-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/icontact-plans-pricing.yml
- group: start
  title: ''
  type: Signup
  url: https://www.icontact.com/signup/
- group: start
  title: ''
  type: Login
  url: https://www.icontact.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.icontact.com/legal/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.icontact.com/legal/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.icontact.com/
- group: build
  href: https://artifacts.apis.io/icontact/packages/icontact-packages.yml
  title: ''
  type: Packages
  url: packages/icontact-packages.yml
- group: build
  href: https://artifacts.apis.io/icontact/packages/icontact-packages.yml
  title: ''
  type: SDKs
  url: packages/icontact-packages.yml
- group: agent
  href: https://artifacts.apis.io/icontact/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/icontact/llms/icontact-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/icontact-llms.txt
- group: build
  title: ''
  type: Integrations
  url: https://www.icontact.com/features/email-marketing-integrations/
- group: other
  title: ''
  type: Parent Company
  url: https://www.cision.com
- group: company
  title: ''
  type: Blog
  url: https://www.icontact.com/feed
- group: company
  title: ''
  type: BlogRSS
  url: https://www.icontact.com/resources/blog/feed/
- group: commercial
  href: https://artifacts.apis.io/icontact/terms/icontact-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/icontact-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/icontact/privacy/icontact-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/icontact-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/icontact/eligibility/icontact-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/icontact-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/icontact/data-license/icontact-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/icontact-data-license.yml
created: '2026-05-11'
description: iContact is an email marketing and marketing automation platform (now part of Cision) that helps small and mid-market businesses build email campaigns, manage contacts and lists, automate drip sequences, and measure engagement. The iContact REST API v2.2 provides programmatic access to contacts, lists, segments, campaigns, messages, and reporting data using a combination of HTTP headers (API-AppId, API-Version, API-Username, API-Password) for authentication.
finops:
- has_sources: true
  method: derived
  name: iContact Finops
  primary_unit: 500 contacts
  service_category: ''
  slug: icontact-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/icontact.png
layout: provider
modified: '2026-08-13'
name: iContact
nav: Providers
network: true
overview: 'iContact is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include Email Marketing, Marketing Automation, Campaigns, Contacts, and List.


  The iContact catalog on APIs.io includes 2 event-driven AsyncAPI specifications.


  iContact''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, engineering blog, and 23 more developer resources.'
plans:
- name: iContact Plans Pricing
  plan_count: 12
  slug: icontact-plans-pricing
- name: iContact Price Estimates
  plan_count: 0
  slug: icontact-price-estimates
random_paper: 13
rate_limits:
- limit_count: 0
  name: iContact Rate Limits
  slug: icontact-rate-limits
score:
  band: strong
  composite: 56.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 55.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.61
  coverage:
    artifact_dirs: 31
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 44.8
    developer_ergonomics: 71.5
    discoverability: 66.1
    operational_transparency: 40.5
  previous_composite: 56.6
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/icontact/icontact-2026-06-20T183200.png
security:
- kind: authentication
  name: iContact Authentication
  slug: icontact-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: iContact Domain Security
  slug: icontact-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: icontact-add-contact-to-list
  slug: icontact-add-contact-to-list
  url: https://artifacts.apis.io/icontact/skills/icontact-add-contact-to-list.md
- name: icontact-create-and-send-message
  slug: icontact-create-and-send-message
  url: https://artifacts.apis.io/icontact/skills/icontact-create-and-send-message.md
- name: icontact-read-engagement
  slug: icontact-read-engagement
  url: https://artifacts.apis.io/icontact/skills/icontact-read-engagement.md
- name: icontact-search-contacts
  slug: icontact-search-contacts
  url: https://artifacts.apis.io/icontact/skills/icontact-search-contacts.md
slug: icontact
tags:
- Email Marketing
- Marketing Automation
- Campaigns
- Contacts
- List
- Segments
- Webhook
- Email Deliverability
- Small Business
website: https://www.icontact.com
---

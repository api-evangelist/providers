---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The integration surface of You''ve Got Leads, the senior-living CRM that is a division of A Place for Mom, Inc. The public integrations page names an "application programming interface (API)" used for '
  name: You've Got Leads API
  slug: a-place-for-mom-youve-got-leads-api
artifact_total: 5
asyncapis:
- description: ''
  name: A Place For Mom Webhooks
  slug: a-place-for-mom-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/a-place-for-mom/plans/a-place-for-mom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/a-place-for-mom-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/a-place-for-mom/rate-limits/a-place-for-mom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/a-place-for-mom-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.aplaceformom.com/
- group: company
  title: ''
  type: About
  url: https://www.aplaceformom.com/about
- group: operate
  title: ''
  type: Support
  url: https://support.aplaceformom.com
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.aplaceformom.com/docs/for-care-providers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aplaceformom.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aplaceformom.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aplaceformom
- group: company
  title: ''
  type: Careers
  url: https://www.aplaceformom.com/careers
- group: agent
  href: https://artifacts.apis.io/a-place-for-mom/llms/a-place-for-mom-llms.txt
  title: A Place for Mom llms.txt (aplaceformom.com)
  type: LLMsTxt
  url: llms/a-place-for-mom-llms.txt
- group: agent
  href: https://artifacts.apis.io/a-place-for-mom/llms/a-place-for-mom-support-llms.txt
  title: A Place for Mom support knowledge base llms.txt
  type: LLMsTxt
  url: llms/a-place-for-mom-support-llms.txt
- group: build
  title: You've Got Leads integrations and API
  type: Integrations
  url: https://www.youvegotleads.com/ygl-Integrations
- group: design
  href: https://artifacts.apis.io/a-place-for-mom/asyncapi/a-place-for-mom-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/a-place-for-mom-webhooks.yml
- group: design
  href: https://artifacts.apis.io/a-place-for-mom/lifecycle/a-place-for-mom-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/a-place-for-mom-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/a-place-for-mom/security/a-place-for-mom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a-place-for-mom-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/a-place-for-mom/terms/a-place-for-mom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/a-place-for-mom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/a-place-for-mom/privacy/a-place-for-mom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/a-place-for-mom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/a-place-for-mom/eligibility/a-place-for-mom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/a-place-for-mom-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/a-place-for-mom/ai-preferences/a-place-for-mom-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/a-place-for-mom-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/a-place-for-mom/data-license/a-place-for-mom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/a-place-for-mom-data-license.yml
coverage:
  checked: '2026-08-10'
  detail: 'A Place for Mom does operate an API — its You''ve Got Leads division advertises an API and webhooks on a public page and runs a live host at api.youvegotleads.com — but every route to the contract ends at a person: youvegotleads.com/api 302s to a login, the integrations page closes with "Contact us now" to support@youvegotleads.com, and the public help center returns zero articles for "API".'
  evidence:
  - status: 302
    url: https://www.youvegotleads.com/api
  - status: 200
    url: https://www.youvegotleads.com/ygl-Integrations
  - status: 404
    url: https://api.youvegotleads.com/openapi.json
  - status: 200
    url: https://ygl.zendesk.com/api/v2/help_center/articles/search.json?query=API
  reason: sales-gate
  state: gated
created: '2026-07-17'
description: A Place for Mom is North America's largest senior living referral service, connecting families with assisted living, memory care, independent living, home care, and other senior care options through a network of Senior Living Advisors and a large marketplace of care communities. Families use the service at no cost to search, compare, and get matched to providers, while care communities and home care agencies partner with A Place for Mom to receive and manage referral leads, respond to and moderate consumer reviews, and track billing and performance through provider-facing portals. A Place for Mom was surfaced as a portfolio company of Battery Ventures and Insight Partners and added to the API Evangelist network for enrichment. The company operates consumer-facing web properties plus provider, community-partner, reputation, and home care portals, and publishes a support knowledge base (including an llms.txt documentation index) rather than a public developer API program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/a-place-for-mom.png
layout: provider
modified: '2026-08-10'
name: A Place for Mom
nav: Providers
network: true
overview: 'A Place for Mom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Senior Living, Senior Care, Referral Marketplace, and Home Care.


  The A Place for Mom catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  A Place for Mom''s developer surface includes support and 20 more developer resources.'
plans:
- name: A Place for Mom Plans Pricing
  plan_count: 0
  slug: a-place-for-mom-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: A Place for Mom Rate Limits
  slug: a-place-for-mom-rate-limits
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 28.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.3
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 4.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 27.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/a-place-for-mom/a-place-for-mom-2026-07-25T181304.png
security:
- kind: domain-security
  name: A Place for Mom Domain Security
  slug: a-place-for-mom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: a-place-for-mom
tags:
- Company
- Senior Living
- Senior Care
- Referral Marketplace
- Home Care
- Healthcare
- Reviews
- Lead Generation
website: https://www.aplaceformom.com/
---

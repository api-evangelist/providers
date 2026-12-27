---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/wonderly/plans/wonderly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wonderly-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/wonderly/security/wonderly-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wonderly-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/wonderly/llms/wonderly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wonderly-llms.txt
- group: auth
  href: https://artifacts.apis.io/wonderly/well-known/wonderly-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wonderly-security.txt
- group: agent
  href: https://artifacts.apis.io/wonderly/well-known/wonderly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wonderly-well-known.yml
- group: other
  href: https://artifacts.apis.io/wonderly/hosts/wonderly-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wonderly-hosts.yml
- group: other
  href: https://artifacts.apis.io/wonderly/vendors/wonderly-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wonderly-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wonderly/security/wonderly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wonderly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wonderly/security/wonderly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wonderly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wonderly.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wonderly.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.wonderly.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.wonderly.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wonderly.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wonderly.com/legal/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.wonderly.com/legal/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.wonderly.com/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wonderlyhq
- group: other
  title: ''
  type: X
  url: https://x.com/wonderlyhq
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@wonderlyhq
coverage:
  checked: '2026-12-24'
  detail: Wonderly sells a done-for-you marketing and CRM service to contractors on a revenue share; its llms.txt site index, products, pricing and terms pages describe no API, portal.wonderly.com is a client sign-in portal, and no OpenAPI, GraphQL, MCP or agent card answered on any of its hosts.
  evidence:
  - status: 200
    url: https://www.wonderly.com/llms.txt
  - status: 200
    url: https://www.wonderly.com/products
  - status: 200
    url: https://portal.wonderly.com/
  - status: 404
    url: https://www.wonderly.com/integrations
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Wonderly (operated by Nexusbird, Inc.) is a done-for-you growth service for remodelers, home builders and other home-service businesses. It funds and runs Google and Meta ads, websites, local SEO and direct mail, and supplies an AI phone receptionist, AI chatbot, CRM, VoIP phone, unified inbox, quotes, e-signatures, invoicing and review collection, charging a share of the revenue from jobs it brings in rather than a subscription. It publishes no public API or developer program. Surfaced via the API Evangelist harvest backlog (vc-portfolio, y-combinator).
image: https://insanity-assets.wonderly.info/3e04a05e-490c-42d9-8fc8-9e9d50bb1517/9d1b8d56-7a26-4fb7-b521-2d1333edd335-wonderly-og-growth-backing.png
layout: provider
modified: '2026-12-24'
name: Wonderly
nav: Providers
network: true
overview: 'Wonderly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Lead Generation, Marketing, and CRM.


  Wonderly''s developer surface includes pricing, engineering blog, YouTube channel, and 17 more developer resources.'
plans:
- name: Wonderly Plans Pricing
  plan_count: 1
  slug: wonderly-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Wonderly Rate Limits
  slug: wonderly-rate-limits
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    base: 18.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.24
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wonderly Domain Security
  slug: wonderly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Wonderly Vulnerability Disclosure
  slug: wonderly-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wonderly
tags:
- Company
- Home Services
- Lead Generation
- Marketing
- CRM
- AI Receptionist
- Contractors
- Remodeling
website: https://www.wonderly.com/
---

---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/shire-intelligence/plans/shire-intelligence-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shire-intelligence-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/shire-intelligence/hosts/shire-intelligence-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shire-intelligence-hosts.yml
- group: auth
  href: https://artifacts.apis.io/shire-intelligence/security/shire-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shire-intelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shireintelligence.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shireintelligence.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shireintelligence.com/terms-of-use
- group: start
  title: ''
  type: Login
  url: https://app.shireintelligence.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://shireintelligence.com/#pricing
- group: operate
  title: ''
  type: Support
  url: https://shireintelligence.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://shireintelligence.com/insights
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shireintelligence
- group: other
  title: ''
  type: X
  url: https://x.com/ShireIntel
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://shireintelligence.com/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://shireintelligence.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: shireintelligence.com is a Framer marketing site for a restaurant POS and CCTV floor-intelligence product whose sitemap, feature pages and terms name no API, developer docs or integrations, no llms.txt is served, and app.shireintelligence.com is only the customer Owner Console login.
  evidence:
  - status: 200
    url: https://shireintelligence.com/
  - status: 200
    url: https://shireintelligence.com/sitemap.xml
  - status: 404
    url: https://shireintelligence.com/llms.txt
  - status: 200
    url: https://app.shireintelligence.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Shire Intelligence (Shire, Inc., Y Combinator-backed, Charleston-area South Carolina) builds an AI restaurant operating system: Shire Vision uses a restaurant''s existing CCTV to track table status and route host, server and busser tasks, alongside Shire POS, a kitchen display, AI reservations and online ordering, marketing and loyalty, an owner app and the Shire Agent back-office assistant. It publishes no public developer API; the owner console at app.shireintelligence.com is a customer login.'
image: https://framerusercontent.com/assets/hGORGDrGpph9FCtuqfHHM8fldI.jpg
layout: provider
modified: '2026-12-23'
name: Shire Intelligence
nav: Providers
network: true
overview: 'Shire Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Point-of-Sale, Computer Vision, and Artificial Intelligence.


  Shire Intelligence''s developer surface includes pricing, support, engineering blog, and 11 more developer resources.'
plans:
- name: Shire Intelligence Plans Pricing
  plan_count: 3
  slug: shire-intelligence-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Shire Intelligence Rate Limits
  slug: shire-intelligence-rate-limits
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 16.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shire Intelligence Domain Security
  slug: shire-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shire-intelligence
tags:
- Company
- Restaurant
- Point-of-Sale
- Computer Vision
- Artificial Intelligence
- Hospitality
- Reservations
website: https://shireintelligence.com/
---

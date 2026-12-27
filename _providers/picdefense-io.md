---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.picdefense.io/api/v2
  baseurl_source: declared
  description: Find where an image appears across the web. Consumes 0.30 credits on success.
  name: PicDefense Backlinks API
  slug: picdefense-io-backlinks-api
- baseURL: https://app.picdefense.io/api/v2
  baseurl_source: declared
  description: Check copyright risk of an image URL. Consumes 0.80 credits on success.
  name: PicDefense Check Image Risk API
  slug: picdefense-io-checkimagerisk-api
- baseURL: https://app.picdefense.io/api/v2
  baseurl_source: declared
  description: Check remaining credits on your account
  name: PicDefense Credits API
  slug: picdefense-io-credits-api
- baseURL: https://app.picdefense.io/api/v2
  baseurl_source: declared
  description: Extract EXIF data from an image. Consumes 0.03 credits on success.
  name: PicDefense Exif API
  slug: picdefense-io-exif-api
- baseURL: https://app.picdefense.io/api/v2
  baseurl_source: declared
  description: Check if an image contains a face. Consumes 0.03 credits on success.
  name: PicDefense Face API
  slug: picdefense-io-face-api
- baseURL: https://app.picdefense.io/api/v2
  baseurl_source: declared
  description: Detect labels in an image. Consumes 0.03 credits on success.
  name: PicDefense Labels API
  slug: picdefense-io-labels-api
- baseURL: https://app.picdefense.io/api/v2
  baseurl_source: declared
  description: Check if an image contains a landmark. Consumes 0.03 credits on success.
  name: PicDefense Landmark API
  slug: picdefense-io-landmark-api
- baseURL: https://app.picdefense.io/api/v2
  baseurl_source: declared
  description: Check if an image contains a logo. Consumes 0.03 credits on success.
  name: PicDefense Logo API
  slug: picdefense-io-logo-api
- baseURL: https://app.picdefense.io/api/v2
  baseurl_source: declared
  description: Check if an image contains inappropriate content. Consumes 0.03 credits on success.
  name: PicDefense Safesearch API
  slug: picdefense-io-safesearch-api
- baseURL: https://app.picdefense.io/api/v2
  baseurl_source: declared
  description: Extract text from an image via OCR. Consumes 0.03 credits on success.
  name: PicDefense Text API
  slug: picdefense-io-text-api
- baseURL: https://app.picdefense.io/api/v2
  baseurl_source: declared
  description: Detect a visible stock/photographer watermark in an image. Consumes 0.03 credits on success.
  name: PicDefense Watermark API
  slug: picdefense-io-watermark-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/picdefense-io/capabilities/picdefense-io-capability-edges.yml
  title: PicDefense Business Capability Map
  type: CapabilityMap
  url: capabilities/picdefense-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/picdefense-io/plans/picdefense-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/picdefense-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/picdefense-io/errors/picdefense-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/picdefense-io-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/picdefense-io/llms/picdefense-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/picdefense-io-llms.txt
- group: other
  href: https://artifacts.apis.io/picdefense-io/hosts/picdefense-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/picdefense-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/picdefense-io/vendors/picdefense-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/picdefense-io-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://picdefense.io/trust/
- group: start
  title: ''
  type: Login
  url: https://picdefense.io/login/
- group: start
  title: ''
  type: GettingStarted
  url: https://picdefense.io/get-started/
- group: auth
  href: https://artifacts.apis.io/picdefense-io/security/picdefense-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/picdefense-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://picdefense.io/
- group: docs
  title: ''
  type: Documentation
  url: https://picdefense.io/platform/api/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.picdefense.io/apidocs/
- group: commercial
  title: ''
  type: Pricing
  url: https://picdefense.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://picdefense.io/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://picdefense.io/trust/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://picdefense.io/trust/terms/
- group: operate
  title: ''
  type: Support
  url: https://picdefense.io/contact/
created: '2026-11-20'
description: PicDefense provides a website image compliance vault that audits, documents, and defends against image licensing demand letters. It inventories all images on a site, assesses licensing risk, stores proof, and offers monitoring and multi‑site management for agencies. The platform uses AI vision and reverse‑image search to identify unlicensed content, helping owners respond to enforcement bots efficiently. Pricing is pay‑as‑you‑go with volume discounts, and no subscription lock‑in.
image: https://picdefense.io/images/brand/picdefense-website-image-compliance-og.png
layout: provider
modified: '2026-11-20'
name: PicDefense
nav: Providers
network: true
overview: 'PicDefense publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Backlinks API, Check Image Risk API, Credits API, and 8 more. Tagged areas include Image Compliance, Artificial Intelligence, Software-as-a-Service, Legal Tech, and Website Security.


  PicDefense''s developer surface includes getting-started guide, documentation, pricing, engineering blog, support, and 13 more developer resources.'
plans:
- name: PicDefense Plans Pricing
  plan_count: 3
  slug: picdefense-io-plans-pricing
random_paper: 27
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.8
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 57.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.8
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PicDefense Domain Security
  slug: picdefense-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: picdefense-io
tags:
- Image Compliance
- Artificial Intelligence
- Software-as-a-Service
- Legal Tech
- Website Security
- Company
website: https://picdefense.io/
---

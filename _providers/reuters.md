---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Reuters Agentic Access
  operation_count: 5
  slug: reuters-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://rmb.reuters.com/rmd/rest/xml
  baseurl_source: spec
  description: Authenticate with Reuters Connect to obtain an authorization token. Tokens are required for all content API calls and should be cached and renewed periodically.
  name: Reuters Authentication API
  slug: reuters-authentication-api
- baseURL: https://rmb.reuters.com/rmd/rest/xml
  baseurl_source: spec
  description: Retrieve available content channels within your subscription. Channels are organized by category including text (TXT), images (PIX), video (VID), and graphics (GFX).
  name: Reuters Channels API
  slug: reuters-channels-api
- baseURL: https://rmb.reuters.com/rmd/rest/xml
  baseurl_source: spec
  description: Retrieve content items from specific channels. Items represent individual pieces of editorial content such as news stories, images, video clips, or graphics.
  name: Reuters Items API
  slug: reuters-items-api
- baseURL: https://rmb.reuters.com/rmd/rest/xml
  baseurl_source: spec
  description: Search for content items across channels using keyword queries. Search supports filtering by headline, channel, date range, and other metadata fields.
  name: Reuters Search API
  slug: reuters-search-api
artifact_total: 27
collections:
- collection_type: open
  name: Reuters Connect Authentication API
  slug: open-reuters-authentication-api
- collection_type: open
  name: Reuters Connect Authentication Channels API
  slug: open-reuters-channels-api
- collection_type: open
  name: Reuters Connect API
  slug: open-reuters-connect-api
- collection_type: open
  name: Reuters Connect Authentication Items API
  slug: open-reuters-items-api
- collection_type: open
  name: Reuters Connect Authentication Search API
  slug: open-reuters-search-api
common:
- group: commercial
  href: https://artifacts.apis.io/reuters/plans/reuters-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reuters-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/reuters/rate-limits/reuters-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/reuters-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/reuters/finops/reuters-finops.yml
  title: ''
  type: FinOps
  url: finops/reuters-finops.yml
- group: agent
  href: https://artifacts.apis.io/reuters/agentic-access/reuters-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reuters-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reuters/security/reuters-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/reuters-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/reuters/security/reuters-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reuters-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/reuters/authentication/reuters-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reuters-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reuters2
- group: docs
  title: ''
  type: Documentation
  url: https://developers.reutersconnect.com/docs
- group: auth
  title: ''
  type: Authentication
  url: https://developers.reutersconnect.com/authentication
- group: company
  title: ''
  type: Blog
  url: https://medium.com/tr-labs-ml-engineering-blog
- group: company
  title: ''
  type: BlogRSS
  url: https://medium.com/feed/tr-labs-ml-engineering-blog
- group: operate
  title: ''
  type: Support
  url: https://www.reuters.com/info-pages/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reuters.com/info-pages/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thomsonreuters.com/en/privacy-statement.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ReutersMedia
- group: company
  title: ''
  type: Website
  url: https://www.reuters.com
- group: docs
  title: ''
  type: OpenAPI
  url: https://raw.githubusercontent.com/api-evangelist/reuters/refs/heads/main/openapi/reuters-connect-api-openapi.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/reuters/refs/heads/main/vocabulary/reuters-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/reuters/privacy/reuters-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reuters-privacy-policy.yml
created: '2024-01-01'
description: Global news organization providing breaking news, business, financial, and multimedia content through wire services, digital platforms, and content APIs serving media organizations worldwide. Reuters Connect Web Services provides a professional REST API for searching and retrieving editorial content including text, images, video, and graphics.
examples:
- key_count: 2
  name: Reuters Authenticate Example
  slug: reuters-authenticate-example
- key_count: 2
  name: Reuters List Channels Example
  slug: reuters-list-channels-example
- key_count: 2
  name: Reuters Search Items Example
  slug: reuters-search-items-example
finops:
- has_sources: false
  method: generated
  name: Reuters Finops
  primary_unit: request
  service_category: API
  slug: reuters-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reuters.png
json_schemas:
- name: Reuters Connect Channel
  property_count: 4
  slug: reuters-channel
- name: Reuters Connect Content Item
  property_count: 17
  slug: reuters-item
- name: Reuters Connect Rendition
  property_count: 8
  slug: reuters-rendition
- name: Reuters Connect Search Result
  property_count: 3
  slug: reuters-search-result
json_structures:
- name: Reuters Connect Api Structure
  property_count: 0
  slug: reuters-connect-api-structure
jsonld:
- class_count: 28
  name: Reuters Context
  property_count: 20
  slug: reuters-context
layout: provider
modified: '2026-05-19'
name: Reuters
nav: Providers
network: true
overview: 'Reuters publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Channels API, Items API, and 1 more. Tagged areas include Business, Finance, Journalism, Media, and News.


  The Reuters catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Reuters'' developer surface includes authentication, documentation, engineering blog, support, and 16 more developer resources.'
plans:
- name: Reuters Plans Pricing
  plan_count: 3
  slug: reuters-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 5
  name: Reuters Rate Limits
  slug: reuters-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Reuters — connect api rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 4
  slug: reuters-connect-api-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Reuters — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: reuters-jsonschema-spectral-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.37
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.5
    catalog_earned_first_party: 0.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 72.6
    developer_ergonomics: 15.1
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reuters/reuters-2026-08-17T125210.png
security:
- kind: authentication
  name: Reuters Authentication
  slug: reuters-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Reuters Domain Security
  slug: reuters-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Reuters Vulnerability Disclosure
  slug: reuters-vulnerability-disclosure
  summary_line: Hackerone · security.txt
slug: reuters
tags:
- Business
- Finance
- Journalism
- Media
- News
- Wire Service
website: https://www.reuters.com
---

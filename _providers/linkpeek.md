---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: GET-based HTTP image API that returns a screenshot for any given web page URI. Embeddable directly in HTML via img/anchor tags. Supports request options such as size=original and viewport for mobile/t
  name: LinkPeek Screenshot API
  slug: linkpeek-screenshot-api
- description: REST-style HTTP GET endpoint that accepts a target web page URI and returns a screenshot image. Supports size (e.g., size=original) and viewport (mobile/tablet) options. Designed for direct HTML embed
  name: LinkPeek Website Screenshot API
  slug: linkpeek-website-screenshot-api
- description: REST-style HTTP GET image API. A call to /api/v1 with query parameters (uri, size, viewport) returns a screenshot image directly. Authenticated with an apikey plus an MD5 request-signature token; requ
  name: Website Screenshot API
  slug: website-screenshot-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/linkpeek/security/linkpeek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linkpeek-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linkpeek.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://linkpeek.com/
- group: docs
  title: ''
  type: Documentation
  url: https://linkpeek.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://linkpeek.com/docs/request-options
- group: commercial
  title: ''
  type: Plans
  url: https://linkpeek.com/how-much-does-linkpeek-cost
- group: operate
  title: ''
  type: Support
  url: https://linkpeek.com/contact
- group: company
  title: ''
  type: Blog
  url: https://linkpeek.com/blog
- group: start
  title: ''
  type: Login
  url: https://linkpeek.com/login
created: '2026-08-09'
description: Real-time website screenshot service that captures, stores, serves, and refreshes webpage snapshots via a simple GET-based image API. Give it a target URI and it returns a screenshot image.
layout: provider
modified: '2026-08-26'
name: LinkPeek
nav: Providers
network: true
overview: 'LinkPeek is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Screenshots, Webpage Capture, Website Thumbnails, Image Generation, and Rendering.


  LinkPeek''s developer surface includes documentation, API reference, support, engineering blog, and 5 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 13.2
      score: 0.0
      weight: 0.15
    base: 15.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.72
  coverage:
    artifact_dirs: 4
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linkpeek/linkpeek-2026-09-02T150301.png
security:
- kind: domain-security
  name: LinkPeek Domain Security
  slug: linkpeek-domain-security
  summary_line: TLSv1.3
slug: linkpeek
tags:
- Screenshots
- Webpage Capture
- Website Thumbnails
- Image Generation
- Rendering
- Web Scraping Adjacent
- Developer Tools
- Software-as-a-Service
- Rest Image API
- Utility API
- URL Metadata
- Link Preview
- Open Graph
- QR Code Generation
- DNS
- WHOIS
- SSL
- Web Security Scanning
- IP Geolocation
- Data Conversion
- LLM-Compatible API
- API Utilities
- Dns Whois
- Openai Compatible Llm
website: https://linkpeek.com/
---

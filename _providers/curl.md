---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The curl command-line tool transfers data to or from a server using URL syntax, supporting protocols including DICT, FILE, FTP, FTPS, GOPHER, HTTP, HTTPS, IMAP, IMAPS, LDAP, LDAPS, MQTT, POP3, POP3S, '
  name: cURL Command Line Tool
  slug: curl-cli
- description: libcurl is a free, easy-to-use, thread-safe, IPv6-compatible client-side URL transfer library written in C with a stable API and ABI. It supports the same broad set of protocols as the curl command-li
  name: libcurl
  slug: libcurl
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/curl/well-known/curl-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/curl-security.txt
- group: agent
  href: https://artifacts.apis.io/curl/well-known/curl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/curl-well-known.yml
- group: other
  href: https://artifacts.apis.io/curl/hosts/curl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/curl-hosts.yml
- group: build
  href: https://artifacts.apis.io/curl/integrations/curl-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/curl-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/curl/vendors/curl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/curl-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/curl/plans/curl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/curl-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/curl/rate-limits/curl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/curl-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/curl/finops/curl-finops.yml
  title: ''
  type: FinOps
  url: finops/curl-finops.yml
- group: auth
  href: https://artifacts.apis.io/curl/security/curl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/curl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/curl/security/curl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curl-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-curl-project
- group: company
  title: ''
  type: Website
  url: https://curl.se/
- group: operate
  title: ''
  type: Support
  url: https://curl.se/support.html
- group: other
  title: ''
  type: Mailing Lists
  url: https://curl.se/mail/
- group: auth
  title: ''
  type: Security
  url: https://curl.se/dev/security.html
- group: company
  title: ''
  type: Blog
  url: https://daniel.haxx.se/blog/
- group: other
  title: ''
  type: Books
  url: https://everything.curl.dev/
- group: commercial
  title: ''
  type: License
  url: https://curl.se/docs/copyright.html
- group: commercial
  href: https://artifacts.apis.io/curl/terms/curl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curl-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/curl/data-license/curl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/curl-data-license.yml
- group: docs
  title: ''
  type: APIReference
  url: https://curl.se/libcurl/c/
- group: start
  title: ''
  type: GettingStarted
  url: https://curl.se/docs/tutorial.html
coverage:
  checked: '2026-12-20'
  detail: The provider's documentation site does not host a machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 404
    url: https://curl.se/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2024-01-01'
description: cURL is a command-line tool and library for transferring data with URLs. Originally released in 1997 by Daniel Stenberg, cURL is the de facto standard tool used by developers for testing, automating, and scripting interactions with HTTP, HTTPS, FTP, and many other URL-based protocols. It ships in two primary forms - the curl command-line binary used directly in shells and scripts, and libcurl, a portable C library that powers data transfer features inside thousands of applications, operating systems, devices, and programming languages.
finops:
- has_sources: false
  method: generated
  name: cURL Finops
  primary_unit: request
  service_category: API
  slug: curl-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/curl.png
layout: provider
modified: '2026-04-28'
name: cURL
nav: Providers
network: true
overview: 'cURL is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Client, Command Line, Data Transfer, FTP, and HTTP.


  cURL''s developer surface includes support, engineering blog, API reference, getting-started guide, and 18 more developer resources.'
plans:
- name: cURL Plans Pricing
  plan_count: 3
  slug: curl-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: cURL Rate Limits
  slug: curl-rate-limits
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 18.4
      score: 13.3
      weight: 0.15
    base: 24.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.56
  coverage:
    artifact_dirs: 16
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.5
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 41.9
    discoverability: 67.9
    operational_transparency: 35.7
  previous_composite: 20.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/curl/curl-2026-06-20T175333.png
security:
- kind: domain-security
  name: cURL Domain Security
  slug: curl-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: cURL Vulnerability Disclosure
  slug: curl-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: curl
tags:
- API Client
- Command Line
- Data Transfer
- FTP
- HTTP
- Library
- Network Tools
- Open Source
- REST
website: https://curl.se/
---

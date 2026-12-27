---
access_model:
  confidence: high
  label: Paid (Academic free by application)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - https://dns.coffee/pricing
  - owner correction by email
  trial: false
  try_now: false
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DNS Coffee Agentic Access
  operation_count: 82
  slug: dns-coffee-agentic-access
  summary_line: 82 operations
api_count: 2
apis:
- baseURL: https://api.dns.coffee
  baseurl_source: declared
  description: The auth API from DNS Coffee — 1 operation(s) for auth.
  name: DNS Coffee Auth API
  slug: dns-coffee-auth-api
- baseURL: https://api.dns.coffee
  baseurl_source: declared
  description: The dnssec API from DNS Coffee — 1 operation(s) for dnssec.
  name: DNS Coffee Dnssec API
  slug: dns-coffee-dnssec-api
- baseURL: https://api.dns.coffee
  baseurl_source: declared
  description: The domains API from DNS Coffee — 8 operation(s) for domains.
  name: DNS Coffee Domains API
  slug: dns-coffee-domains-api
- baseURL: https://api.dns.coffee
  baseurl_source: declared
  description: The feeds API from DNS Coffee — 17 operation(s) for feeds.
  name: DNS Coffee Feeds API
  slug: dns-coffee-feeds-api
- baseURL: https://api.dns.coffee
  baseurl_source: declared
  description: The ips API from DNS Coffee — 8 operation(s) for ips.
  name: DNS Coffee Ips API
  slug: dns-coffee-ips-api
- baseURL: https://api.dns.coffee
  baseurl_source: declared
  description: The nameservers API from DNS Coffee — 17 operation(s) for nameservers.
  name: DNS Coffee Nameservers API
  slug: dns-coffee-nameservers-api
- baseURL: https://api.dns.coffee
  baseurl_source: declared
  description: The records API from DNS Coffee — 1 operation(s) for records.
  name: DNS Coffee Records API
  slug: dns-coffee-records-api
- baseURL: https://api.dns.coffee
  baseurl_source: declared
  description: The search API from DNS Coffee — 4 operation(s) for search.
  name: DNS Coffee Search API
  slug: dns-coffee-search-api
- baseURL: https://api.dns.coffee
  baseurl_source: declared
  description: The stats API from DNS Coffee — 7 operation(s) for stats.
  name: DNS Coffee Stats API
  slug: dns-coffee-stats-api
- baseURL: https://api.dns.coffee
  baseurl_source: declared
  description: The trends API from DNS Coffee — 3 operation(s) for trends.
  name: DNS Coffee Trends API
  slug: dns-coffee-trends-api
- baseURL: https://api.dns.coffee
  baseurl_source: declared
  description: The zones API from DNS Coffee — 15 operation(s) for zones.
  name: DNS Coffee Zones API
  slug: dns-coffee-zones-api
artifact_total: 49
common:
- group: start
  title: ''
  type: Login
  url: https://dns.coffee/login
- group: operate
  href: https://artifacts.apis.io/dns-coffee/changelog/dns-coffee-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dns-coffee-changelog.yml
- group: agent
  href: https://artifacts.apis.io/dns-coffee/agentic-access/dns-coffee-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dns-coffee-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dns-coffee/rules/dns-coffee-rules.yml
  title: ''
  type: Spectral
  url: rules/dns-coffee-rules.yml
- group: design
  href: https://artifacts.apis.io/dns-coffee/json-ld/dns-coffee-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dns-coffee-context.jsonld
- group: design
  href: https://artifacts.apis.io/dns-coffee/vocabulary/dns-coffee-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dns-coffee-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dns-coffee/data-model/dns-coffee-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dns-coffee-data-model.yml
- group: design
  href: https://artifacts.apis.io/dns-coffee/conventions/dns-coffee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dns-coffee-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dns-coffee/security/dns-coffee-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dns-coffee-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/dns-coffee/errors/dns-coffee-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dns-coffee-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dns-coffee/conformance/dns-coffee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dns-coffee-conformance.yml
- group: auth
  href: https://artifacts.apis.io/dns-coffee/well-known/dns-coffee-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dns-coffee-security.txt
- group: auth
  href: https://artifacts.apis.io/dns-coffee/well-known/dns-coffee-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dns-coffee-api-security.txt
- group: agent
  href: https://artifacts.apis.io/dns-coffee/well-known/dns-coffee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dns-coffee-well-known.yml
- group: other
  href: https://artifacts.apis.io/dns-coffee/hosts/dns-coffee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dns-coffee-hosts.yml
- group: other
  href: https://artifacts.apis.io/dns-coffee/vendors/dns-coffee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dns-coffee-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://dns.coffee/news
- group: auth
  href: https://artifacts.apis.io/dns-coffee/authentication/dns-coffee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dns-coffee-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/dns-coffee/plans/dns-coffee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dns-coffee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dns-coffee/rate-limits/dns-coffee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dns-coffee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dns-coffee/finops/dns-coffee-finops.yml
  title: ''
  type: FinOps
  url: finops/dns-coffee-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://dns.coffee/news
- group: company
  title: ''
  type: BlogRSS
  url: https://dns.coffee/news.xml
- group: auth
  href: https://artifacts.apis.io/dns-coffee/security/dns-coffee-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dns-coffee-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dns-coffee/security/dns-coffee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dns-coffee-domain-security.yml
- group: docs
  title: DNS Coffee API Documentation
  type: Documentation
  url: https://api.dns.coffee/doc
- group: company
  title: home - DNS Coffee
  type: Website
  url: https://dns.coffee/
- group: company
  title: about - DNS Coffee
  type: About
  url: https://dns.coffee/about
- group: commercial
  title: Plans & pricing
  type: Pricing
  url: https://dns.coffee/pricing
- group: docs
  title: DNS Coffee API
  type: APIReference
  url: https://api.dns.coffee/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dns.coffee/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dns.coffee/privacy
- group: operate
  title: ''
  type: FAQ
  url: https://dns.coffee/faq
created: '2025-02-09'
description: DNS Coffee collects, analyzes, and archives changes to root zone files provided by various top-level domains (TLDs), offering one of the most comprehensive views of the current state of the Domain Name System (DNS). By continuously tracking these changes, DNS Coffee uncovers valuable trends over time, making it a powerful resource for analysis and research. What began in 2011 with just 4 zones has grown into a robust platform that now processes data from over 1,200 zones daily.
finops:
- has_sources: false
  method: generated
  name: DNS Coffee Finops
  primary_unit: request
  service_category: API
  slug: dns-coffee-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dns-coffee.png
json_schemas:
- name: ChildNameServersBody
  property_count: 9
  slug: dns-coffee-child-name-servers-body
- name: DNSSECOverview
  property_count: 11
  slug: dns-coffee-dnssecoverview
- name: DomainDNSSEC
  property_count: 8
  slug: dns-coffee-domain-dnssec
- name: DomainInfo
  property_count: 8
  slug: dns-coffee-domain-info
- name: DomainNeighborsBody
  property_count: 9
  slug: dns-coffee-domain-neighbors-body
- name: DomainRecordsBody
  property_count: 6
  slug: dns-coffee-domain-records-body
- name: Domain
  property_count: 5
  slug: dns-coffee-domain
- name: DomainSearchList
  property_count: 6
  slug: dns-coffee-domain-search-list
- name: FeedHistoryBody
  property_count: 9
  slug: dns-coffee-feed-history-body
- name: HomeStats
  property_count: 9
  slug: dns-coffee-home-stats
- name: IPHistory
  property_count: 6
  slug: dns-coffee-iphistory
- name: IPInfo
  property_count: 9
  slug: dns-coffee-ipinfo
- name: IPNsCountBody
  property_count: 3
  slug: dns-coffee-ipns-count-body
- name: IPNsZoneCount
  property_count: 3
  slug: dns-coffee-ipns-zone-count
- name: IPSubnetBlockList
  property_count: 6
  slug: dns-coffee-ipsubnet-block-list
- name: IPSubnetList
  property_count: 7
  slug: dns-coffee-ipsubnet-list
- name: NameServerInfo
  property_count: 12
  slug: dns-coffee-name-server-info
- name: NameServerListBody
  property_count: 4
  slug: dns-coffee-name-server-list-body
- name: NameServerSearchList
  property_count: 6
  slug: dns-coffee-name-server-search-list
- name: PrefixList
  property_count: 4
  slug: dns-coffee-prefix-list
- name: RecordsOverview
  property_count: 5
  slug: dns-coffee-records-overview
- name: RootInfo
  property_count: 15
  slug: dns-coffee-root-info
- name: TLDActivityBody
  property_count: 2
  slug: dns-coffee-tldactivity-body
- name: TopIPsBody
  property_count: 2
  slug: dns-coffee-top-ips-body
- name: UnreachableGlue
  property_count: 4
  slug: dns-coffee-unreachable-glue
- name: WordTrends
  property_count: 4
  slug: dns-coffee-word-trends
- name: ZoneCount
  property_count: 3
  slug: dns-coffee-zone-count
- name: ZoneDNSSEC
  property_count: 14
  slug: dns-coffee-zone-dnssec
- name: ZoneInfo
  property_count: 14
  slug: dns-coffee-zone-info
jsonld:
- class_count: 108
  name: Dns Coffee Context
  property_count: 218
  slug: dns-coffee-context
layout: provider
modified: '2026-12-02'
name: DNS Coffee
nav: Providers
network: true
overview: 'DNS Coffee publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Auth API, Dnssec API, Domains API, and 8 more. Tagged areas include DNS, Domain Names, Domains, Zone Files, and Nameservers.


  The DNS Coffee catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DNS Coffee''s developer surface includes changelog, authentication, engineering blog, documentation, pricing, API reference, FAQ, and 26 more developer resources.'
plans:
- name: DNS Coffee Plans Pricing
  plan_count: 4
  slug: dns-coffee-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 10
  name: DNS Coffee Rate Limits
  slug: dns-coffee-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: DNS Coffee API Rules
  rule_count: 62
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 4
  slug: dns-coffee-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 57.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.15
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 87.7
    developer_ergonomics: 30.2
    discoverability: 78.6
    operational_transparency: 52.4
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dns-coffee/dns-coffee-2026-06-20T180101.png
security:
- kind: authentication
  name: DNS Coffee Authentication
  slug: dns-coffee-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DNS Coffee Domain Security
  slug: dns-coffee-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DNS Coffee Vulnerability Disclosure
  slug: dns-coffee-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dns-coffee
tags:
- DNS
- Domain Names
- Domains
- Zone Files
- Nameservers
- Research
website: https://dns.coffee/
---

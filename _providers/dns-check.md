---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: DNS Check Agentic Access
  operation_count: 4
  slug: dns-check-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- description: 'RESTful JSON API for managing DNS record monitors and DNS record group monitors at DNSCheck.co. All requests use GET and authenticate via a 32-character API key passed as the api_key query parameter; '
  name: DNS Check REST API
  slug: rest-api
- baseURL: https://www.dnscheck.co/api
  baseurl_source: declared
  description: The Groups API from DNS Check — 4 operation(s) for groups.
  name: DNS Check Groups API
  slug: dns-check-groups-api
artifact_total: 8
collections:
- collection_type: open
  name: DNS Check DNS Record Monitoring API
  slug: open-dns-check-dns-record-monitoring-api
- collection_type: open
  name: DNS Check API
  slug: open-dns-check
common:
- group: company
  title: ''
  type: Blog
  url: https://www.dnscheck.co/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dnscheck.co/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/dns-check/capabilities/dns-check-capability-edges.yml
  title: DNS Check Business Capability Map
  type: CapabilityMap
  url: capabilities/dns-check-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dns-check/agentic-access/dns-check-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dns-check-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dns-check/security/dns-check-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dns-check-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dns-check/authentication/dns-check-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dns-check-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dns-checker
- group: company
  title: ''
  type: Website
  url: https://www.dnscheck.co
- group: docs
  title: ''
  type: Documentation
  url: https://www.dnscheck.co/documentation
- group: docs
  title: ''
  type: API Documentation
  url: https://www.dnscheck.co/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dnscheck.co/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.dnscheck.co/signup
created: '2026-05-11'
description: DNS Check is a domain DNS monitoring service that lets teams monitor, share, and troubleshoot DNS records across multiple record types (A, AAAA, CNAME, MX, NS, PTR, SOA, SPF, SRV, TXT). The platform detects unresponsive name servers, incorrect IP addresses, missing or duplicated records, SPF record problems, and out-of-sync name servers, with notifications when records change or fail. The DNS Check REST API provides programmatic access to DNS record and DNS record group monitoring using a 32-character API key passed as a query parameter.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dns-check.png
layout: provider
modified: '2026-10-06'
name: DNS Check
nav: Providers
network: true
overview: 'DNS Check publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Groups API, and 1 more. Tagged areas include DNS, DNS Monitoring, Domain Monitoring, DNS Records, and Infrastructure Monitoring.


  The DNS Check catalog on APIs.io includes 1 Spectral governance ruleset.


  DNS Check''s developer surface includes engineering blog, authentication, documentation, pricing, signup flow, and 7 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: DNS Check API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: dns-check-rules
score:
  band: thin
  composite: 33.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 34.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.94
  coverage:
    artifact_dirs: 13
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 60.7
    developer_ergonomics: 30.2
    discoverability: 80.4
    operational_transparency: 0.0
  previous_composite: 33.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/dns-check/dns-check-2026-06-20T180058.png
security:
- kind: authentication
  name: DNS Check Authentication
  slug: dns-check-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: DNS Check Domain Security
  slug: dns-check-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dns-check
tags:
- DNS
- DNS Monitoring
- Domain Monitoring
- DNS Records
- Infrastructure Monitoring
- Networking
website: https://www.dnscheck.co
---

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
    openapi_examples: false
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
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The IANA Protocol Registries publish the authoritative assignments for Internet protocol parameters. Bulk registry data is available as XML, CSV, and plain-text files distributed via rsync and FTP for
  name: IANA Protocol Registries
  slug: iana-protocol-registries
- description: The IANA Time Zone Database (tz database) provides the canonical source of time zone and daylight saving rules used by operating systems and applications worldwide. Data and source code are released a
  name: IANA Time Zone Database
  slug: iana-time-zone-database
- description: The Root Zone Database represents the delegation details of top-level domains, including country code (ccTLD) and generic (gTLD) top-level domains.
  name: IANA Root Zone Database
  slug: iana-root-zone-database
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/internet-assigned-numbers-authority/plans/internet-assigned-numbers-authority-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/internet-assigned-numbers-authority-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/internet-assigned-numbers-authority/rate-limits/internet-assigned-numbers-authority-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/internet-assigned-numbers-authority-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/internet-assigned-numbers-authority/finops/internet-assigned-numbers-authority-finops.yml
  title: ''
  type: FinOps
  url: finops/internet-assigned-numbers-authority-finops.yml
- group: auth
  href: https://artifacts.apis.io/internet-assigned-numbers-authority/security/internet-assigned-numbers-authority-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/internet-assigned-numbers-authority-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ianaai
- group: company
  title: ''
  type: Website
  url: https://www.iana.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iana-org
- group: company
  title: ''
  type: News
  url: https://www.iana.org/news
- group: company
  title: ''
  type: Blog
  url: https://www.iana.org/news.atom
created: '2025-08-25'
description: The Internet Assigned Numbers Authority (IANA) performs the global coordination of the DNS Root, IP addressing, and other Internet protocol resources. IANA maintains the protocol registries, top-level domain delegations, time zone database, and language subtag registry that the Internet relies on. Bulk registry data is published as machine-readable files distributed via rsync and FTP rather than through a public REST API.
finops:
- has_sources: false
  method: generated
  name: Internet Assigned Numbers Authority Finops
  primary_unit: request
  service_category: API
  slug: internet-assigned-numbers-authority-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/internet-assigned-numbers-authority.png
layout: provider
modified: '2026-04-28'
name: Internet Assigned Numbers Authority
nav: Providers
network: true
overview: 'Internet Assigned Numbers Authority is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Domains, DNS, IP Addressing, Media Types, and Protocol.


  The Internet Assigned Numbers Authority catalog on APIs.io includes 1 Spectral governance ruleset.


  Internet Assigned Numbers Authority''s developer surface includes product news, engineering blog, and 7 more developer resources.'
plans:
- name: Internet Assigned Numbers Authority Plans Pricing
  plan_count: 3
  slug: internet-assigned-numbers-authority-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 5
  name: Internet Assigned Numbers Authority Rate Limits
  slug: internet-assigned-numbers-authority-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Internet Assigned Numbers Authority API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: internet-assigned-numbers-authority-rules
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 12.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.86
  coverage:
    artifact_dirs: 9
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/internet-assigned-numbers-authority/internet-assigned-numbers-authority-2026-06-20T183501.png
security:
- kind: domain-security
  name: Internet Assigned Numbers Authority Domain Security
  slug: internet-assigned-numbers-authority-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: internet-assigned-numbers-authority
tags:
- Domains
- DNS
- IP Addressing
- Media Types
- Protocol
- Standards
- Timezone
website: https://www.iana.org/
---

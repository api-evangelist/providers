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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: IPFly Agentic Access
  operation_count: 1
  slug: ipfly-world-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://ipfly.world
  baseurl_source: declared
  description: IP address lookup, location, network ownership and threat intelligence.
  name: IPFly Geolocation API
  slug: ipfly-world-geolocation-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/ipfly-world/capabilities/ipfly-world-capability-edges.yml
  title: IPFly Business Capability Map
  type: CapabilityMap
  url: capabilities/ipfly-world-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ipfly-world/agentic-access/ipfly-world-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ipfly-world-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ipfly-world/plans/ipfly-world-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ipfly-world-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ipfly-world/rules/ipfly-world-rules.yml
  title: ''
  type: Spectral
  url: rules/ipfly-world-rules.yml
- group: design
  href: https://artifacts.apis.io/ipfly-world/json-ld/ipfly-world-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ipfly-world-context.jsonld
- group: design
  href: https://artifacts.apis.io/ipfly-world/vocabulary/ipfly-world-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ipfly-world-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ipfly-world/data-model/ipfly-world-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ipfly-world-data-model.yml
- group: design
  href: https://artifacts.apis.io/ipfly-world/errors/ipfly-world-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ipfly-world-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ipfly-world/conformance/ipfly-world-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ipfly-world-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ipfly-world/llms/ipfly-world-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ipfly-world-llms.txt
- group: agent
  href: https://artifacts.apis.io/ipfly-world/well-known/ipfly-world-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ipfly-world-well-known.yml
- group: other
  href: https://artifacts.apis.io/ipfly-world/hosts/ipfly-world-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ipfly-world-hosts.yml
- group: other
  href: https://artifacts.apis.io/ipfly-world/vendors/ipfly-world-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ipfly-world-vendors.yml
- group: build
  href: https://artifacts.apis.io/ipfly-world/packages/ipfly-world-packages.yml
  title: ''
  type: SDKs
  url: packages/ipfly-world-packages.yml
- group: build
  href: https://artifacts.apis.io/ipfly-world/packages/ipfly-world-packages.yml
  title: ''
  type: Packages
  url: packages/ipfly-world-packages.yml
- group: auth
  href: https://artifacts.apis.io/ipfly-world/authentication/ipfly-world-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ipfly-world-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ipfly-world/security/ipfly-world-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipfly-world-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipfly.world/
- group: docs
  title: ''
  type: Documentation
  url: https://ipfly.world/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://ipfly.world/pricing.php
- group: company
  title: ''
  type: Blog
  url: https://ipfly.world/billing/blog.php
- group: operate
  title: ''
  type: StatusPage
  url: https://ipfly.world/status.php
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ipfly.world/privacy.php
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ipfly.world/tos.php
created: '2026-11-29'
description: IPFly provides a free IP Geolocation and Threat Intelligence API that returns country, city, timezone, ASN, VPN and proxy detection, and other threat data in real-time JSON responses. Trusted by tens of thousands of developers worldwide, the service offers easy integration via simple HTTP GET endpoints without requiring authentication for basic queries.
image: https://ipfly.world/og-image.png
json_schemas:
- name: GeoRecord
  property_count: 23
  slug: ipfly-world-geo-record
jsonld:
- class_count: 11
  name: Ipfly World Context
  property_count: 59
  slug: ipfly-world-context
layout: provider
modified: '2026-11-29'
name: IPFly
nav: Providers
network: true
overview: 'IPFly publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Geolocation API. Tagged areas include IP Geolocation, Threat Intelligence, ASN Data, Company Lookup, and Developer API.


  The IPFly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IPFly''s developer surface includes authentication, documentation, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: IPFly Plans Pricing
  plan_count: 5
  slug: ipfly-world-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: IPFly API Rules
  rule_count: 72
  severity_counts:
    error: 70
    hint: 0
    info: 1
    warn: 1
  slug: ipfly-world-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 48.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.39
  coverage:
    artifact_dirs: 25
    catalog_earned: 71.2
    catalog_earned_first_party: 12.0
    catalog_gap: 43.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 75.9
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ipfly-world/ipfly-world-2026-12-08T221213.png
security:
- kind: authentication
  name: IPFly Authentication
  slug: ipfly-world-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: IPFly Domain Security
  slug: ipfly-world-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ipfly-world
tags:
- IP Geolocation
- Threat Intelligence
- ASN Data
- Company Lookup
- Developer API
- Fraud Prevention
- Content Localization
website: https://ipfly.world/
---

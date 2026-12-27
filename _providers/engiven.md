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
api_count: 1
apis:
- description: Engiven provides API documentation but no machine‑readable contract was found.
  name: Engiven API
  slug: engiven-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://engiven.com/security-and-compliance
- group: other
  href: https://artifacts.apis.io/engiven/hosts/engiven-hosts.yml
  title: ''
  type: Hosts
  url: hosts/engiven-hosts.yml
- group: other
  href: https://artifacts.apis.io/engiven/vendors/engiven-vendors.yml
  title: ''
  type: Vendors
  url: vendors/engiven-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://engiven.com/security
- group: start
  title: ''
  type: Login
  url: https://platform.engiven.com/login
- group: other
  title: ''
  type: Leadership
  url: https://engiven.com/team
- group: auth
  href: https://artifacts.apis.io/engiven/security/engiven-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/engiven-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/engiven/security/engiven-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/engiven-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://engiven.com/
- group: docs
  title: ''
  type: Documentation
  url: https://engiven.com/security-and-compliance
- group: company
  title: ''
  type: Blog
  url: https://engiven.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://engiven.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://engiven.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.engiven.com
coverage:
  checked: '2026-11-16'
  detail: The provider's documentation pages are HTML only and no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered.
  evidence:
  - status: 404
    url: https://api.engiven.com/openapi.json
  - status: 404
    url: https://api.engiven.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Engiven provides an enterprise‑ready platform that simplifies complex giving by enabling nonprofits, ministries, higher‑education institutions, and enterprises to accept cryptocurrency, stock, and legacy donations in a single integrated solution. The service offers secure, compliant donation processing, detailed reporting, and tools for donors and organizations to manage crypto‑based philanthropy, aiming to increase fundraising impact and streamline non‑cash contributions.
layout: provider
modified: '2026-11-16'
name: Engiven
nav: Providers
network: true
overview: 'Engiven is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Nonprofit Tech, Crypto Donations, Stock Donations, Enterprise Software, and Financial Compliance.


  Engiven''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 19.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 19.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Engiven Domain Security
  slug: engiven-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Engiven Trust Center
  slug: engiven-trust-center
  summary_line: SOC 2
slug: engiven
tags:
- Nonprofit Tech
- Crypto Donations
- Stock Donations
- Enterprise Software
- Financial Compliance
website: https://engiven.com/
---

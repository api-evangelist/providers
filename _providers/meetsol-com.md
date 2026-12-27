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
- description: Sol provides HR platform APIs, but no public machine‑readable contract was found.
  name: Sol API
  slug: sol-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.meetsol.com/security
- group: auth
  href: https://artifacts.apis.io/meetsol-com/well-known/meetsol-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meetsol-com-security.txt
- group: agent
  href: https://artifacts.apis.io/meetsol-com/well-known/meetsol-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meetsol-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/meetsol-com/hosts/meetsol-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/meetsol-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/meetsol-com/vendors/meetsol-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/meetsol-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/meetsol-com/security/meetsol-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/meetsol-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/meetsol-com/security/meetsol-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meetsol-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meetsol-com/security/meetsol-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meetsol-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.meetsol.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meetsol.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.meetsol.com/security
- group: company
  title: ''
  type: Blog
  url: https://www.meetsol.com/blog
coverage:
  checked: '2026-12-22'
  detail: The provider's documentation pages are public but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL spec could be retrieved; attempts to fetch common spec URLs returned HTML login pages or 401 responses.
  evidence:
  - status: 302
    url: https://api.meetsol.com/openapi.json
  - status: 401
    url: https://api.meetsol.com/api/graphql
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Sol is an agentic HR platform that modernizes workforce management by providing a self‑maintaining, AI‑enhanced system for HR operations. It offers real‑time answers, captures decision context, and scales with dynamic, changing workforces. Backed by Sutter Hill Ventures and NEA, Sol aims to replace traditional HRIS with a flexible foundation for enterprises, improving employee experience and leadership insight.
image: https://www.meetsol.com/sol-social-card.png
layout: provider
modified: '2026-12-21'
name: Sol
nav: Providers
network: true
overview: 'Sol is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Artificial Intelligence, Workforce, and Platform.


  Sol''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 18.8
      score: 21.2
      weight: 0.15
    base: 12.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sol Domain Security
  slug: meetsol-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sol Vulnerability Disclosure
  slug: meetsol-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Sol Trust Center
  slug: meetsol-com-trust-center
  summary_line: SOC 2, ISO 27001
slug: meetsol-com
tags:
- Company
- Human Resources
- Artificial Intelligence
- Workforce
- Platform
website: https://www.meetsol.com
---

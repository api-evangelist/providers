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
- description: HaulHub provides enterprise APIs for transportation agency data management, but no public machine‑readable contract was found.
  name: HaulHub API
  slug: haulhub-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/haulhub-technologies/well-known/haulhub-technologies-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/haulhub-technologies-well-known.yml
- group: other
  href: https://artifacts.apis.io/haulhub-technologies/hosts/haulhub-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/haulhub-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/haulhub-technologies/vendors/haulhub-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/haulhub-technologies-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.haulhub.com/security
- group: start
  title: ''
  type: Login
  url: https://app.haulhub.com/fleet/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HaulHub
- group: auth
  href: https://artifacts.apis.io/haulhub-technologies/security/haulhub-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haulhub-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.haulhub.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.haulhub.com/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.haulhub.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.haulhub.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.haulhub.com/contact
coverage:
  checked: '2026-12-03'
  detail: No public OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract was discovered on the provider's website.
  evidence:
  - status: 404
    url: https://www.haulhub.com/openapi.json
  - status: 404
    url: https://www.haulhub.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: HaulHub Technologies provides an enterprise‑scale platform for state transportation agencies to manage road construction, inspection, and operations. The solution includes e‑Ticketing, digital daily work reports, CAD and GIS integration, work‑zone data exchange, and asset intelligence, enabling agencies to maintain verifiable digital records of roadway projects and improve safety and efficiency across the transportation network.
layout: provider
modified: '2026-12-03'
name: HaulHub Technologies
nav: Providers
network: true
overview: HaulHub Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Infrastructure, Construction, and Inspection.
random_paper: 34
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 12.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.94
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 14.3
  previous_composite: 12.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haulhub-technologies/haulhub-technologies-2026-12-08T213955.png
security:
- kind: domain-security
  name: HaulHub Technologies Domain Security
  slug: haulhub-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: haulhub-technologies
tags:
- Company
- Transportation
- Infrastructure
- Construction
- Inspection
website: https://www.haulhub.com/
---

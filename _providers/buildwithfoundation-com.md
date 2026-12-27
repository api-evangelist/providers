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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/buildwithfoundation-com/vendors/buildwithfoundation-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buildwithfoundation-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/buildwithfoundation-com/well-known/buildwithfoundation-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/buildwithfoundation-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/buildwithfoundation-com/well-known/buildwithfoundation-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buildwithfoundation-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/buildwithfoundation-com/hosts/buildwithfoundation-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buildwithfoundation-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buildwithfoundation.com/privacy/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.buildwithfoundation.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buildwithfoundation.com/privacy/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://help.buildwithfoundation.com/
- group: auth
  href: https://artifacts.apis.io/buildwithfoundation-com/security/buildwithfoundation-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildwithfoundation-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buildwithfoundation.com/
- group: company
  title: ''
  type: Blog
  url: https://buildwithfoundation.com/blog
coverage:
  checked: '2026-12-13'
  detail: Docs are served as a JavaScript shell with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://help.buildwithfoundation.com/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: The Foundation buyer experience platform helps homebuilders sell more homes, more efficiently, to happier customers. It provides tools for managing listings, buyer interactions, and sales workflows, aiming to streamline the homebuilding sales process and improve customer satisfaction across the construction industry.
image: https://framerusercontent.com/images/hLlQXJxMFDun0UJf7hvWHhyQ64.png
layout: provider
modified: '2026-12-13'
name: Foundation
nav: Providers
network: true
overview: 'Foundation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Construction, Software-as-a-Service, and Homebuilding.


  Foundation''s developer surface includes support, documentation, engineering blog, and 8 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 13.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.09
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 14.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Foundation Domain Security
  slug: buildwithfoundation-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: buildwithfoundation-com
tags:
- Company
- Real Estate
- Construction
- Software-as-a-Service
- Homebuilding
website: https://buildwithfoundation.com/
---

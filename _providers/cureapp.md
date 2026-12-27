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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/cureapp/hosts/cureapp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cureapp-hosts.yml
- group: other
  href: https://artifacts.apis.io/cureapp/vendors/cureapp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cureapp-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cureapp.co.jp/privacy.html
- group: company
  title: ''
  type: Newsroom
  url: https://cureapp.co.jp/media/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CureApp
- group: auth
  href: https://artifacts.apis.io/cureapp/security/cureapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cureapp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cureapp.co.jp/en/
- group: other
  href: https://artifacts.apis.io/cureapp/privacy/cureapp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cureapp-privacy-policy.yml
coverage:
  checked: '2026-10-12'
  detail: The provider's website https://cureapp.co.jp/en/ offers no accessible OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://cureapp.co.jp/en/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: CureApp, Inc. is a Japanese digital therapeutics company that develops evidence‑based software medical programs (DTx) to treat chronic conditions. Their platform recreates treatment with software, aiming to provide high‑quality care accessible to all. The company focuses on innovative therapeutic effects through technology, sustainability, and patient outcomes, as described on their official website.
image: https://cureapp.co.jp/img/ogp.png
layout: provider
modified: '2026-10-12'
name: CureApp
nav: Providers
network: true
overview: CureApp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Therapeutics, Healthcare, Japan, and Software.
random_paper: 32
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 12.1
      score: 3.0
      weight: 0.15
    base: 8.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 6.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cureapp/cureapp-2026-11-03T125839.png
security:
- kind: domain-security
  name: CureApp Domain Security
  slug: cureapp-domain-security
  summary_line: TLSv1.3
slug: cureapp
tags:
- Company
- Digital Therapeutics
- Healthcare
- Japan
- Software
website: https://cureapp.co.jp/en/
---

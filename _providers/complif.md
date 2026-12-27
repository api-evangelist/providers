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
  href: https://artifacts.apis.io/complif/hosts/complif-hosts.yml
  title: ''
  type: Hosts
  url: hosts/complif-hosts.yml
- group: other
  href: https://artifacts.apis.io/complif/vendors/complif-vendors.yml
  title: ''
  type: Vendors
  url: vendors/complif-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.complif.com/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.complif.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.complif.com/register-product-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.complif.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/complif
- group: auth
  href: https://artifacts.apis.io/complif/security/complif-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complif-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://complif.com
coverage:
  checked: '2026-12-14'
  detail: Complif provides compliance software but offers no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.complif.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Complif provides operational excellence solutions for financial institutions, centralizing and automating end‑to‑end processes such as customer onboarding, transaction monitoring, ongoing screening, request for information (RFI) handling, and periodic reviews. The platform aims to reduce manual effort, improve compliance, and enhance risk management for banks and other financial services firms.
image: https://cdn.prod.website-files.com/69b011a7362122dcaec520ab/6a15c1c5820dd676d28ce15a_torrre%20resize.png
layout: provider
modified: '2026-12-14'
name: Complif
nav: Providers
network: true
overview: 'Complif is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Compliance, Automation, and Banking.


  Complif''s developer surface includes signup flow and 8 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 20.4
      score: 9.4
      weight: 0.15
    base: 12.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Complif Domain Security
  slug: complif-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: complif
tags:
- Company
- Fintech
- Compliance
- Automation
- Banking
website: https://complif.com
---

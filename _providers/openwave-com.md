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
  href: https://artifacts.apis.io/openwave-com/hosts/openwave-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openwave-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openwave-com/vendors/openwave-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openwave-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/openwave-com/security/openwave-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openwave-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openwave.com/
coverage:
  checked: '2026-12-23'
  detail: http://openwave.com/ 301-redirects to enea.com's 2018 press release "Enea acquires Openwave Mobility for USD 90 million" and https://openwave.com/ fails TLS with a hostname-mismatched certificate, so the company has no site, docs or API surface of its own.
  evidence:
  - status: 301
    url: http://openwave.com/
  - status: tls-error
    url: https://openwave.com/
  - status: 200
    url: https://www.enea.com/news/press-releases/enea-acquires-openwave-mobility-for-usd-90-million/
  reason: defunct
  state: none
created: '2026-12-23'
description: 'Phone.com is the historical wireless-internet software company recorded here under its openwave.com domain (the Openwave brand), surfaced via the API Evangelist harvest backlog as a Lightspeed Venture Partners portfolio company. As of 2026-12-23 openwave.com no longer serves a site of its own: http://openwave.com/ 301-redirects to Enea''s February 27, 2018 press release ''Enea acquires Openwave Mobility for USD 90 million'', and HTTPS on the domain presents a certificate that does not match the host. No developer program, documentation or API surface is published on the domain; the acquired Openwave Mobility business is profiled under Enea (enea).'
layout: provider
modified: '2026-12-23'
name: Phone.com
nav: Providers
network: true
overview: Phone.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Mobile, Defunct, and Acquired.
random_paper: 33
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Phone.com Domain Security
  slug: openwave-com-domain-security
  summary_line: DMARC
slug: openwave-com
tags:
- Company
- Telecommunications
- Mobile
- Defunct
- Acquired
website: https://openwave.com/
---

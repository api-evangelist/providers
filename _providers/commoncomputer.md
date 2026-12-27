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
  href: https://artifacts.apis.io/commoncomputer/hosts/commoncomputer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/commoncomputer-hosts.yml
- group: other
  href: https://artifacts.apis.io/commoncomputer/vendors/commoncomputer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/commoncomputer-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://www.commoncomputer.net/blog
- group: auth
  href: https://artifacts.apis.io/commoncomputer/security/commoncomputer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/commoncomputer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.commoncomputer.net
coverage:
  checked: '2026-10-09'
  detail: No public developer documentation or API endpoints were found on the company's website.
  evidence:
  - status: 200
    url: https://www.commoncomputer.net
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Common Computer provides reliable IT support services for homes and businesses, offering solutions ranging from network setup and cybersecurity to cloud migration and on‑site troubleshooting. Founded to deliver trustworthy technology assistance, the company emphasizes rapid response, skilled technicians, and personalized service, ensuring clients can focus on their core activities without IT disruptions.
image: http://static1.squarespace.com/static/69efd24d2f94c0404a032657/t/69efd2960944be1386ccd169/1777324694890/CC_Logo_Black.png?format=1500w
layout: provider
modified: '2026-10-09'
name: Commoncomputer
nav: Providers
network: true
overview: 'Commoncomputer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include IT Services, Managed Service, Cybersecurity, Cloud Migration, and Small Business.


  Commoncomputer''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.51
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/commoncomputer/commoncomputer-2026-11-03T124936.png
security:
- kind: domain-security
  name: Commoncomputer Domain Security
  slug: commoncomputer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: commoncomputer
tags:
- IT Services
- Managed Service
- Cybersecurity
- Cloud Migration
- Small Business
website: https://www.commoncomputer.net
---

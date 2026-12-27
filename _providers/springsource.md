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
  href: https://artifacts.apis.io/springsource/hosts/springsource-hosts.yml
  title: ''
  type: Hosts
  url: hosts/springsource-hosts.yml
- group: other
  href: https://artifacts.apis.io/springsource/vendors/springsource-vendors.yml
  title: ''
  type: Vendors
  url: vendors/springsource-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://spring.io/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spring.io/
- group: auth
  href: https://artifacts.apis.io/springsource/security/springsource-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/springsource-domain-security.yml
- group: other
  title: VMware
  type: ParentCompany
  url: https://apis.io/providers/vmware/
- group: auth
  href: https://artifacts.apis.io/springsource/security/springsource-domain-security.yml
  title: Domain security probe (TLS/HSTS/DNSSEC/CAA/SPF/DMARC)
  type: DomainSecurity
  url: security/springsource-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.springsource.com
- group: start
  title: spring.io (successor / current Spring ecosystem home)
  type: DeveloperPortal
  url: https://spring.io
coverage:
  checked: '2026-11-25'
  detail: SpringSource was acquired by VMware in 2009; https://springsource.com now 301-redirects to spring.io and www.springsource.com returns a Cloudflare 522, so no SpringSource-owned API surface exists.
  evidence:
  - status: 301
    url: https://springsource.com
  - status: 522
    url: http://www.springsource.com
  reason: defunct
  state: none
created: '2026-07-17'
description: SpringSource was the software company behind the open-source Spring Framework for Java. Founded in 2004 as Interface21 by Rod Johnson and colleagues, it was venture-backed (Accel, Benchmark) and acquired by VMware in 2009. The Spring portfolio subsequently moved through Pivotal and VMware Tanzu and is maintained today by Broadcom. The springsource.com domain now 301-redirects to spring.io, the current home of the Spring ecosystem. SpringSource exposed no standalone public API of its own; this profile documents the historical company and its lineage into today's Spring projects.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/springsource.png
layout: provider
modified: '2026-08-21'
name: SpringSource
nav: Providers
network: true
overview: 'SpringSource is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Java, Spring Framework, and Open Source.


  SpringSource''s developer surface includes getting-started guide, documentation, and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.43
      facet: regulatory
      mean: 15.1
      score: 5.6
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.43
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 30.2
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/springsource/springsource-2026-09-02T160616.png
security:
- kind: domain-security
  name: SpringSource Domain Security
  slug: springsource-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: springsource
tags:
- Company
- Developer Tools
- Java
- Spring Framework
- Open Source
- Application Framework
- Acquired
- VMware
website: http://www.springsource.com
---

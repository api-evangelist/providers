---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/pivotal/hosts/pivotal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pivotal-hosts.yml
- group: company
  title: ''
  type: Website
  url: http://www.pivotal.com
- group: other
  title: VMware Tanzu (Broadcom)
  type: Successor
  url: https://www.vmware.com/products/app-platform/tanzu
coverage:
  checked: '2026-12-23'
  detail: Pivotal Software was absorbed into VMware Tanzu in December 2019; http://pivotal.io 301s to an https host that no longer answers, network.pivotal.io 301s to support.broadcom.com, and www.pivotal.com now belongs to Melinda French Gates' unrelated Pivotal philanthropy group.
  evidence:
  - status: 301
    url: http://pivotal.io/
  - status: connection-failed
    url: https://pivotal.io/
  - status: 301
    url: https://network.pivotal.io/
  - status: 200
    url: https://www.pivotal.com/about
  - status: 200
    url: https://www.vmware.com/products/app-platform/tanzu
  reason: defunct
  state: none
created: '2026-12-23'
description: Pivotal Software, Inc. was a San Francisco enterprise cloud-native software and services company (Cloud Foundry / Pivotal Cloud Foundry, Pivotal Labs) that listed on the NYSE in April 2018 and was acquired by VMware, with the merger completed on December 30, 2019; VMware folded it into the Tanzu application suite, now part of Broadcom. Its domain pivotal.io no longer serves, and network.pivotal.io redirects to support.broadcom.com. The domain pivotal.com that this stub was harvested with belongs to an unrelated organization (Pivotal, the philanthropy/investment group founded by Melinda French Gates), so it is not recorded as this company's website.
layout: provider
modified: '2026-12-23'
name: Pivotal Software
nav: Providers
network: true
overview: Pivotal Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Cloud-Native, Platform-as-a-Service, and Enterprise Software.
random_paper: 7
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: never_enriched
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: pivotal
tags:
- Company
- Defunct
- Cloud-Native
- Platform-as-a-Service
- Enterprise Software
- Acquired
website: http://www.pivotal.com
---

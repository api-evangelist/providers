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
  href: https://artifacts.apis.io/nicira-networks/hosts/nicira-networks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nicira-networks-hosts.yml
- group: auth
  href: https://artifacts.apis.io/nicira-networks/security/nicira-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nicira-networks-domain-security.yml
- group: other
  title: VMware
  type: ParentCompany
  url: https://apis.io/providers/vmware/
- group: company
  title: ''
  type: Website
  url: https://nicira.com
- group: other
  title: Nicira on Wikipedia
  type: CompanyProfile
  url: https://en.wikipedia.org/wiki/Nicira
- group: other
  title: Nicira on Crunchbase
  type: CompanyProfile
  url: https://www.crunchbase.com/organization/nicira
coverage:
  checked: '2026-11-25'
  detail: Nicira was absorbed into VMware in 2012 (its NVP became VMware NSX) and nicira.com resolves to 208.91.0.132 but returned no HTTP response on https or http, so no first-party developer surface remains.
  evidence:
  - status: 0
    url: https://nicira.com
  - status: 0
    url: http://www.nicira.com
  reason: defunct
  state: none
created: '2026-07-17'
description: Nicira Networks was a software-defined networking (SDN) and network virtualization pioneer founded in 2007 out of research by Martin Casado, Nick McKeown, and Scott Shenker on OpenFlow. Its Network Virtualization Platform (NVP) decoupled virtual networks from underlying physical hardware. VMware acquired Nicira on August 24, 2012 for approximately $1.26 billion; the technology was folded into VMware vSwitch and relaunched as VMware NSX in 2013, and VMware was itself acquired by Broadcom in November 2023. Nicira no longer operates as an independent company and publishes no first-party developer portal or API. Its only historical API footprint is the third-party Nicira NVP plugin integrated into Apache CloudStack. Surfaced in the API Evangelist network as a portfolio company of a16z and Lightspeed Venture Partners.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nicira-networks.png
layout: provider
modified: '2026-08-21'
name: Nicira Networks
nav: Providers
network: true
overview: Nicira Networks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Infrastructure, Networking, Software Defined Networking, and Network Virtualization.
random_paper: 8
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.77
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nicira Networks Domain Security
  slug: nicira-networks-domain-security
  summary_line: DMARC
slug: nicira-networks
tags:
- Company
- Infrastructure
- Networking
- Software Defined Networking
- Network Virtualization
- SDN
- Open Flow
- Acquired
website: https://nicira.com
---

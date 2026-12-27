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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API of Platina Command Center, documented in Platina's public website/documentation repository as an endpoint summary covering role, site, node, kubernetes, provision, templates, topology, ws, cl
  name: Platina Command Center (PCC) API
  slug: pcc-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/platinasystems/conventions/platinasystems-conventions.yml
  title: ''
  type: Conventions
  url: conventions/platinasystems-conventions.yml
- group: other
  href: https://artifacts.apis.io/platinasystems/hosts/platinasystems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/platinasystems-hosts.yml
- group: other
  href: https://artifacts.apis.io/platinasystems/vendors/platinasystems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/platinasystems-vendors.yml
- group: build
  href: https://artifacts.apis.io/platinasystems/packages/platinasystems-packages.yml
  title: ''
  type: SDKs
  url: packages/platinasystems-packages.yml
- group: build
  href: https://artifacts.apis.io/platinasystems/packages/platinasystems-packages.yml
  title: ''
  type: Packages
  url: packages/platinasystems-packages.yml
- group: auth
  href: https://artifacts.apis.io/platinasystems/security/platinasystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/platinasystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://platinasystems.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/platinasystems
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/platina-systems/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/PlatinaSystems
created: '2026-12-19'
description: Platina Systems is a Silicon Valley private cloud infrastructure company that helps organizations operate their own enterprise-class private clouds for AI and modern cloud computing workloads. Its products include Platina Command Center (PCC), operations software for deploying and running on-premises clusters such as Ceph-based private S3 storage, and the Platina PS-3000 appliance, alongside managed services for active archive, software delivery and application and content acceleration use cases.
image: https://cdn.prod.website-files.com/5ecd514b143c3cedeacb6071/5f2ad3317d1d8732b0542677_platina-256x256.png
layout: provider
modified: '2026-12-24'
name: Platina Systems
nav: Providers
network: true
overview: Platina Systems is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Cloud, Cloud Infrastructure, Storage, and Ceph.
plans:
- name: Platina Systems Plans Pricing
  plan_count: 0
  slug: platinasystems-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Platina Systems Rate Limits
  slug: platinasystems-rate-limits
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 9.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.48
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Platina Systems Domain Security
  slug: platinasystems-domain-security
  summary_line: TLSv1.3
slug: platinasystems
tags:
- Company
- Private Cloud
- Cloud Infrastructure
- Storage
- Ceph
- Artificial Intelligence
- Data Center
website: https://platinasystems.com
---

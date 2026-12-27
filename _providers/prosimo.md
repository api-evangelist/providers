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
  title: Palo Alto Networks
  type: ParentCompany
  url: https://apis.io/providers/palo-alto-networks/
- group: company
  title: ''
  type: Website
  url: https://prosimo.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prosimo.io/privacy/
- group: operate
  title: ''
  type: Support
  url: https://prosimo.io/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prosimo-io
- group: docs
  title: ''
  type: Documentation
  url: https://registry.terraform.io/providers/prosimo-io/prosimo/latest/docs
- group: build
  href: https://artifacts.apis.io/prosimo/packages/prosimo-packages.yml
  title: ''
  type: Packages
  url: packages/prosimo-packages.yml
- group: build
  href: https://artifacts.apis.io/prosimo/packages/prosimo-packages.yml
  title: ''
  type: SDKs
  url: packages/prosimo-packages.yml
- group: agent
  href: https://artifacts.apis.io/prosimo/llms/prosimo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prosimo-llms.txt
- group: auth
  href: https://artifacts.apis.io/prosimo/security/prosimo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prosimo-domain-security.yml
created: '2026-07-17'
description: Prosimo is a multi-cloud networking platform that gives enterprises a full-stack cloud transit, security, performance, observability, and cost-management layer across AWS, Azure, Google Cloud, and Oracle Cloud. Its Application eXperience Infrastructure (AXI) abstracts cloud-provider networking constructs and ties network transit, micro-segmentation, zero-trust policy, WAF, and observability into an autonomous, ML-driven control plane. Prosimo exposes that control plane programmatically through a first-party Terraform provider (prosimo-io/prosimo) for full lifecycle management of cloud gateways, network and application onboarding, policies, namespaces, and security profiles; a companion Pulumi bridge repository and reusable Terraform modules are published on GitHub. Prosimo was venture-backed by General Catalyst, WRVI Capital, and BlackRock; industry sources report it was subsequently acquired by Palo Alto Networks.
image: https://avatars.githubusercontent.com/prosimo-io
layout: provider
modified: '2026-07-20'
name: Prosimo
nav: Providers
network: true
overview: 'Prosimo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Networking, Multi-Cloud, Networking, and Zero Trust.


  Prosimo''s developer surface includes support, documentation, and 8 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 10.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.64
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prosimo/prosimo-2026-09-02T152213.png
security:
- kind: domain-security
  name: Prosimo Domain Security
  slug: prosimo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: prosimo
tags:
- Company
- Cloud Networking
- Multi-Cloud
- Networking
- Zero Trust
- Security
- Infrastructure as Code
- Terraform
- Cloud Transit
- Observability
website: https://prosimo.io/
---

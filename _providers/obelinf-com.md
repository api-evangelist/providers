---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/obelinf-com/plans/obelinf-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/obelinf-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/obelinf-com/rules/obelinf-com-rules.yml
  title: ''
  type: Spectral
  url: rules/obelinf-com-rules.yml
- group: design
  href: https://artifacts.apis.io/obelinf-com/vocabulary/obelinf-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/obelinf-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/obelinf-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/obelinf-com/errors/obelinf-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/obelinf-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/obelinf-com/conformance/obelinf-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/obelinf-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/obelinf-com/llms/obelinf-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obelinf-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/obelinf-com/well-known/obelinf-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/obelinf-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/obelinf-com/hosts/obelinf-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/obelinf-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/obelinf-com/vendors/obelinf-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/obelinf-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Obelinf
- group: auth
  href: https://artifacts.apis.io/obelinf-com/security/obelinf-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obelinf-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://obelinf.com/
- group: docs
  title: ''
  type: Documentation
  url: https://obelinf.com/docs/api/
- group: docs
  title: ''
  type: APIReference
  url: https://obelinf.com/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://obelinf.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://obelinf.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://obelinf.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://obelinf.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://obelinf.com/contact/sales/
created: '2026-11-20'
description: Obelinf provides a comprehensive network and infrastructure management platform, offering solutions for data center management, multi-site network oversight, IP address management (IPAM), network audit, infrastructure migration, and homelab environments. Their AI-powered documentation tools help automate infrastructure documentation, while features include device inventory, rack management, cable tracking, VLAN/subnet management, and wireless LAN management. Obelinf serves enterprises seeking centralized control and visibility over their network assets and capacity planning.
image: https://obelinf.com/banner.jpg
layout: provider
modified: '2026-11-20'
name: Obelinf
nav: Providers
network: true
overview: 'Obelinf publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Networks, Infrastructure, Management, IPAM, and Data Center.


  The Obelinf catalog on APIs.io includes 1 Spectral governance ruleset.


  Obelinf''s developer surface includes documentation, API reference, pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: Obelinf Plans Pricing
  plan_count: 4
  slug: obelinf-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Obelinf API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 6
  slug: obelinf-com-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.19
  coverage:
    artifact_dirs: 19
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 25.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 24.2
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Obelinf Domain Security
  slug: obelinf-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: obelinf-com-create-circuit
  slug: obelinf-com-create-circuit
  url: https://artifacts.apis.io/obelinf-com/skills/obelinf-com-create-circuit.md
- name: obelinf-com-create-device-and-view-detail
  slug: obelinf-com-create-device-and-view-detail
  url: https://artifacts.apis.io/obelinf-com/skills/obelinf-com-create-device-and-view-detail.md
- name: obelinf-com-create-rack
  slug: obelinf-com-create-rack
  url: https://artifacts.apis.io/obelinf-com/skills/obelinf-com-create-rack.md
- name: obelinf-com-create-site-and-fetch-detail
  slug: obelinf-com-create-site-and-fetch-detail
  url: https://artifacts.apis.io/obelinf-com/skills/obelinf-com-create-site-and-fetch-detail.md
- name: obelinf-com-create-vlan-and-group
  slug: obelinf-com-create-vlan-and-group
  url: https://artifacts.apis.io/obelinf-com/skills/obelinf-com-create-vlan-and-group.md
slug: obelinf-com
tags:
- Networks
- Infrastructure
- Management
- IPAM
- Data Center
website: https://obelinf.com/
---

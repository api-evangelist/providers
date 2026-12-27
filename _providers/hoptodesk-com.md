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
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'HopToDesk API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HopToDesk API
  slug: hoptodesk-com-api
artifact_total: 6
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hoptodesk.com/free-remote-desktop-software
- group: commercial
  href: https://artifacts.apis.io/hoptodesk-com/plans/hoptodesk-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hoptodesk-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hoptodesk-com/rules/hoptodesk-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hoptodesk-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hoptodesk-com/vocabulary/hoptodesk-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hoptodesk-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hoptodesk-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.hoptodesk.com/security
- group: design
  href: https://artifacts.apis.io/hoptodesk-com/conformance/hoptodesk-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hoptodesk-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hoptodesk-com/llms/hoptodesk-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hoptodesk-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hoptodesk-com/well-known/hoptodesk-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hoptodesk-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hoptodesk-com/hosts/hoptodesk-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hoptodesk-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hoptodesk-com/vendors/hoptodesk-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hoptodesk-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hoptodesk.com/terms
- group: auth
  title: ''
  type: Security
  url: https://www.hoptodesk.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hoptodesk.com/privacy
- group: start
  title: ''
  type: Login
  url: https://dashboard.hoptodesk.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.hoptodesk.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hoptodesk
- group: auth
  href: https://artifacts.apis.io/hoptodesk-com/security/hoptodesk-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hoptodesk-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hoptodesk-com/security/hoptodesk-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hoptodesk-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hoptodesk-com/security/hoptodesk-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hoptodesk-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hoptodesk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.hoptodesk.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hoptodesk.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.hoptodesk.com/
coverage:
  checked: '2026-11-11'
  detail: OpenAPI endpoint https://api.hoptodesk.com/openapi.json returns HTML instead of a machine‑readable spec.
  evidence:
  - status: 200
    url: https://api.hoptodesk.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HopToDesk is a remote-access and device-management platform operated by Begonia Holdings LLC, a United States company. Since 2022 it has grown from an encrypted remote desktop tool into a platform spanning secure access, live monitoring, and fleet management for individuals, IT teams, MSPs, and enterprises across many countries.
image: https://www.hoptodesk.com/featured.png
layout: provider
modified: '2026-11-11'
name: HopToDesk
nav: Providers
network: true
overview: 'HopToDesk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Remote Desktop, Device Management, Security, MSP, and Enterprise.


  The HopToDesk catalog on APIs.io includes 1 Spectral governance ruleset.


  HopToDesk''s developer surface includes getting-started guide, changelog, documentation, pricing, support, and 19 more developer resources.'
plans:
- name: HopToDesk Plans Pricing
  plan_count: 4
  slug: hoptodesk-com-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: HopToDesk API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: hoptodesk-com-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 36.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.98
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 31.9
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hoptodesk-com/hoptodesk-com-2026-12-08T215038.png
security:
- kind: domain-security
  name: HopToDesk Domain Security
  slug: hoptodesk-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HopToDesk Vulnerability Disclosure
  slug: hoptodesk-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: HopToDesk Trust Center
  slug: hoptodesk-com-trust-center
  summary_line: SOC 2, ISO 27001
slug: hoptodesk-com
tags:
- Remote Desktop
- Device Management
- Security
- MSP
- Enterprise
website: https://hoptodesk.com/
---

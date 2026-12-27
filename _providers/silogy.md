---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/silogy/cli/silogy-cli.yml
  title: ''
  type: CLI
  url: cli/silogy-cli.yml
- group: agent
  href: https://artifacts.apis.io/silogy/llms/silogy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/silogy-llms.txt
- group: agent
  href: https://artifacts.apis.io/silogy/well-known/silogy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/silogy-well-known.yml
- group: other
  href: https://artifacts.apis.io/silogy/hosts/silogy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/silogy-hosts.yml
- group: build
  href: https://artifacts.apis.io/silogy/integrations/silogy-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/silogy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/silogy/vendors/silogy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/silogy-vendors.yml
- group: build
  href: https://artifacts.apis.io/silogy/packages/silogy-packages.yml
  title: ''
  type: SDKs
  url: packages/silogy-packages.yml
- group: build
  href: https://artifacts.apis.io/silogy/packages/silogy-packages.yml
  title: ''
  type: Packages
  url: packages/silogy-packages.yml
- group: auth
  href: https://artifacts.apis.io/silogy/security/silogy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silogy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://silogy.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.silogy.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.silogy.io/setup
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/silogy-io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iubenda.com/privacy-policy/19905322
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iubenda.com/terms-and-conditions/19905322
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://silogy.io/accessibility
created: '2026-12-23'
description: Silogy offers Viv, an AI verification engineer that automates debugging of failing chip design tests. Viv runs on‑premise, using log files, code, waveforms and a knowledge base to provide root‑cause suggestions for chip developers and verification engineers. The tool can be invoked via a command‑line interface or integrated into CI/CD pipelines, and it interoperates with standard industry tools.
image: https://framerusercontent.com/images/WivKDr4F5Zs8DZ11ewTq0ylwQ.png
layout: provider
modified: '2026-12-23'
name: Silogy
nav: Providers
network: true
overview: 'Silogy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI verification, Design verification, and On-Premises.


  Silogy''s developer surface includes CLI, documentation, getting-started guide, and 13 more developer resources.'
plans:
- name: Silogy Plans Pricing
  plan_count: 0
  slug: silogy-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Silogy Rate Limits
  slug: silogy-rate-limits
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 16.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 46.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Silogy Domain Security
  slug: silogy-domain-security
  summary_line: TLSv1.3 · HSTS
slug: silogy
tags:
- AI verification
- Design verification
- On-Premises
website: https://silogy.io
---

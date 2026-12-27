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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: full
    consent_identity: signal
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
  score: 8.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/rimward/plans/rimward-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rimward-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/rimward/cli/rimward-cli.yml
  title: ''
  type: CLI
  url: cli/rimward-cli.yml
- group: design
  href: https://artifacts.apis.io/rimward/conformance/rimward-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rimward-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rimward/llms/rimward-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rimward-llms.txt
- group: other
  href: https://artifacts.apis.io/rimward/hosts/rimward-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rimward-hosts.yml
- group: build
  href: https://artifacts.apis.io/rimward/integrations/rimward-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rimward-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rimward/vendors/rimward-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rimward-vendors.yml
- group: build
  href: https://artifacts.apis.io/rimward/packages/rimward-packages.yml
  title: ''
  type: SDKs
  url: packages/rimward-packages.yml
- group: build
  href: https://artifacts.apis.io/rimward/packages/rimward-packages.yml
  title: ''
  type: Packages
  url: packages/rimward-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rimward.ai/legal-notice/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rimward.ai/privacy-policy/
- group: other
  title: ''
  type: DataResidency
  url: https://rimward.ai/integration/
- group: auth
  href: https://artifacts.apis.io/rimward/security/rimward-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rimward-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rimward.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rimward.ai/glassknock/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rimward.ai/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://rimward.ai/faq/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rimward
created: '2026-12-23'
description: Rimward provides security software for solar asset managers that monitors existing cameras and fence sensors to detect intrusion attempts. The platform checks each camera day and night, alerts site operators to gaps, and records all decisions for audit. It is offered as a per‑site subscription with no per‑alert charge and integrates with existing monitoring providers or installers.
image: https://rimward.ai/static/img/social_banner.30dc8519.jpg
layout: provider
modified: '2026-12-23'
name: Rimward
nav: Providers
network: true
overview: 'Rimward is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Solar security, Monitoring, Perimeter sensors, Security software, and Video Surveillance.


  Rimward''s developer surface includes CLI, documentation, pricing, and 15 more developer resources.'
plans:
- name: Rimward Plans Pricing
  plan_count: 2
  slug: rimward-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Rimward Rate Limits
  slug: rimward-rate-limits
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 13.2
      score: 19.2
      weight: 0.15
    base: 19.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.7
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 4.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rimward Domain Security
  slug: rimward-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rimward
tags:
- Solar security
- Monitoring
- Perimeter sensors
- Security software
- Video Surveillance
- Camera
- Energy
- CLI
website: https://rimward.ai/
---

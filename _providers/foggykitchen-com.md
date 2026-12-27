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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/foggykitchen-com/well-known/foggykitchen-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foggykitchen-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/foggykitchen-com/hosts/foggykitchen-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foggykitchen-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/foggykitchen-com/vendors/foggykitchen-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foggykitchen-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foggykitchen.com/terms
- group: operate
  title: ''
  type: Support
  url: https://foggykitchen.com/support
- group: start
  title: ''
  type: Login
  url: https://foggykitchen.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/foggykitchen
- group: company
  title: ''
  type: Blog
  url: https://foggykitchen.com/blog
- group: auth
  href: https://artifacts.apis.io/foggykitchen-com/security/foggykitchen-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foggykitchen-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foggykitchen.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/foggykitchen/foggykitchen-mcp
coverage:
  checked: '2026-11-08'
  detail: No public API documentation or machine-readable contract was found on the provider's hosts.
  evidence:
  - status: unreachable
    url: https://api.foggykitchen.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: FoggyKitchen provides cloud engineering education and hands‑on implementation assets for Azure and Oracle Cloud Infrastructure. Through courses, learning paths, and reusable Terraform/OpenTofu modules, it helps engineers design multicloud architectures, automate deployments, and integrate AI‑assisted workflows via its MCP platform. The site offers membership plans, detailed documentation, and a community blog, targeting professionals seeking practical, production‑grade cloud solutions.
layout: provider
modified: '2026-11-08'
name: FoggyKitchen
nav: Providers
network: true
overview: 'FoggyKitchen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Education, Terraform, Microsoft Azure, and OCI.


  FoggyKitchen''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.03
      facet: regulatory
      mean: 18.4
      score: 11.5
      weight: 0.15
    base: 11.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 44.6
    operational_transparency: 4.8
  previous_composite: 10.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foggykitchen-com/foggykitchen-com-2026-12-08T210319.png
security:
- kind: domain-security
  name: FoggyKitchen Domain Security
  slug: foggykitchen-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: foggykitchen-com
tags:
- Cloud
- Education
- Terraform
- Microsoft Azure
- OCI
website: https://foggykitchen.com/
---

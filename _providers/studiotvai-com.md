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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/studiotvai-com/security/studiotvai-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/studiotvai-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/studiotvai-com/llms/studiotvai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/studiotvai-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/studiotvai-com/well-known/studiotvai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/studiotvai-com-security.txt
- group: agent
  href: https://artifacts.apis.io/studiotvai-com/well-known/studiotvai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/studiotvai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/studiotvai-com/hosts/studiotvai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/studiotvai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/studiotvai-com/vendors/studiotvai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/studiotvai-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StudioTV/
- group: auth
  href: https://artifacts.apis.io/studiotvai-com/security/studiotvai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/studiotvai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/studiotvai-com/security/studiotvai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/studiotvai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://studiotvai.com/
created: '2026-11-25'
description: StudioTV provides an online platform offering AI/ML tools such as an LLM VRAM calculator, GPU price comparisons across major cloud providers, and educational courses on gradient descent, AI/ML architecture, lakehouse concepts, and compiler design. The site aggregates real‑time pricing from AWS, Google Cloud, Azure and others, and presents hands‑on lessons and resources for developers and data engineers.
image: https://studiotvai.com/og/home.b73539ce.jpg
layout: provider
modified: '2026-11-25'
name: StudioTV
nav: Providers
network: true
overview: StudioTV is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Machine Learning, Cloud Pricing, Education, and Tools.
random_paper: 24
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 18.4
      score: 12.4
      weight: 0.15
    base: 8.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.57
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
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StudioTV Domain Security
  slug: studiotvai-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: StudioTV Vulnerability Disclosure
  slug: studiotvai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: studiotvai-com
tags:
- Artificial Intelligence
- Machine Learning
- Cloud Pricing
- Education
- Tools
website: https://studiotvai.com/
---

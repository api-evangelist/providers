---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/knoetic/security/knoetic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knoetic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cpohq.com
- group: start
  title: ''
  type: Login
  url: https://app.knoetic.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.knoetic.com
- group: auth
  title: ''
  type: Compliance
  url: https://trust.knoetic.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/knoetic
- group: company
  title: ''
  type: Careers
  url: https://cpohq.com/careers
- group: auth
  href: https://artifacts.apis.io/knoetic/security/knoetic-trust-center.yml
  title: Trust center artifact
  type: TrustCenter
  url: security/knoetic-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/knoetic/llms/knoetic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knoetic-llms.txt
- group: other
  href: https://artifacts.apis.io/knoetic/compliance/knoetic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/knoetic-compliance.yml
created: '2026-07-17'
description: 'Knoetic is an HR technology company that operates CPOHQ, a platform built for Chief People Officers and senior people-function executives. The product combines three surfaces: a private, invite-only community of 3,000+ Chief People Officers (one member per company) who exchange confidential playbooks and benchmarks; an AI "Chief of Staff" that delivers personalized morning briefings and monitors market and talent trends; and a suite of workflow-specific AI agents for people analytics, performance insight, and peer benchmarking across the people function. The company was founded as Knoetic around a people-analytics product and has since consolidated its public brand on CPOHQ — knoetic.com now redirects to cpohq.com, while the customer application remains at app.knoetic.com. Knoetic has raised $50M+ from Accel, EQT Ventures, Menlo Ventures and angel investors. As of this enrichment pass Knoetic publishes no public API, developer portal, SDKs, or API documentation; the platform
  is a closed B2B SaaS offering sold to enterprise people teams. It does publish a Vanta-hosted trust center and displays a SOC 2 Type II attestation.'
image: https://cpohq.com/cpohq-social-preview.png
layout: provider
modified: '2026-07-19'
name: Knoetic
nav: Providers
network: true
overview: Knoetic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, People Analytics, Workforce Analytics, and Artificial Intelligence.
random_paper: 29
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 18.8
      score: 7.4
      weight: 0.15
    base: 11.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.99
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knoetic/knoetic-2026-07-25T224041.png
security:
- kind: domain-security
  name: Knoetic Domain Security
  slug: knoetic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Knoetic Trust Center
  slug: knoetic-trust-center
  summary_line: SOC 2 Type II
slug: knoetic
tags:
- Company
- Human Resources
- People Analytics
- Workforce Analytics
- Artificial Intelligence
- AI Agents
- Software-as-a-Service
- Community
- Benchmarking
website: https://cpohq.com
---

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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://security.backops.ai/
- group: agent
  href: https://artifacts.apis.io/backops-ai/llms/backops-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/backops-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/backops-ai/hosts/backops-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/backops-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/backops-ai/vendors/backops-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/backops-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.backops.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.backops.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.backops.com/resources/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.backops.ai/
- group: auth
  href: https://artifacts.apis.io/backops-ai/security/backops-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/backops-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/backops-ai/security/backops-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backops-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.backops.ai/
created: '2026-12-10'
description: BackOps provides an AI‑powered resolution layer for companies that make or move physical goods. Their platform connects internal processes, teams, and external partners, offering supply‑chain expertise, resolution intelligence, and infrastructure to execute workflows, improve margins, and maintain reliable service. BackOps helps businesses identify process improvements, build execution logic, and maintain ongoing operations with continuous improvement and maintenance.
image: https://framerusercontent.com/images/2zusaKYmU1t1PqZsRHuEQDc5rOs.png
layout: provider
modified: '2026-12-10'
name: BackOps
nav: Providers
network: true
overview: 'BackOps is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Supply Chain, Workflow Automation, AI Operations, Logistics, and Manufacturing.


  BackOps'' developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 13.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BackOps Domain Security
  slug: backops-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BackOps Trust Center
  slug: backops-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: backops-ai
tags:
- Supply Chain
- Workflow Automation
- AI Operations
- Logistics
- Manufacturing
- Order Management
- Document Processing
website: https://www.backops.ai/
---

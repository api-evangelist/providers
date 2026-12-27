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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/kovr-ai/kovr-aws-nist-compliance/issues
- group: auth
  href: https://artifacts.apis.io/kovrai/security/kovrai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kovrai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kovrai/llms/kovrai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kovrai-llms.txt
- group: company
  title: ''
  type: Website
  url: https://kovr.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kovr-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/kovr-ai/kovr-aws-nist-compliance
created: '2026-07-17'
description: Kovr.ai is a security and compliance automation company surfaced through the Battery Ventures portfolio and profiled in the API Evangelist network. Its verified public engineering presence is the GitHub organization github.com/kovr-ai, whose open-source kovr-aws-nist-compliance project validates AWS environments against NIST 800-53 Rev 5 and NIST 800-171 Rev 2 and maps findings across the CIS AWS Foundations Benchmark, MITRE ATT&CK, OWASP Cloud Security, the AWS Well-Architected Framework, the NIST Cybersecurity Framework, the CSA Cloud Controls Matrix, the SANS Critical Security Controls, and NIST SP 800-207 Zero Trust Architecture, running roughly 160 checks across 50+ AWS services. No public API, developer portal, or machine-readable API specification has been located for this company; the corporate website is served behind a bot-protection interstitial that blocks automated retrieval, so link properties beyond the homepage and the GitHub organization remain unverified.
image: https://avatars.githubusercontent.com/u/183785494?v=4
layout: provider
modified: '2026-07-19'
name: Kovr.ai
nav: Providers
network: true
overview: Kovr.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Security, Governance, and Cloud.
random_paper: 12
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 6.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.05
  coverage:
    artifact_dirs: 6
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
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kovrai/kovrai-2026-07-25T224247.png
security:
- kind: domain-security
  name: Kovr.ai Domain Security
  slug: kovrai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kovrai
tags:
- Company
- Compliance
- Security
- Governance
- Cloud
- Artificial Intelligence
- Risk Management
- Amazon Web Services
website: https://kovr.ai
---

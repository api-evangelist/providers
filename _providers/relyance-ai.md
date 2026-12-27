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
- group: company
  title: ''
  type: Website
  url: https://relyance.ai
- group: company
  title: ''
  type: Blog
  url: https://relyance.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://relyance.ai/pricing/privacy-essentials
- group: operate
  title: ''
  type: Support
  url: https://relyance.ai/book-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://relyance.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://relyance.ai/privacy-statement
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/relyance
- group: operate
  title: ''
  type: StatusPage
  url: https://status.relyance.ai
- group: design
  href: https://artifacts.apis.io/relyance-ai/lifecycle/relyance-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/relyance-ai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/relyance-ai/security/relyance-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/relyance-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.relyance.ai/
- group: auth
  href: https://artifacts.apis.io/relyance-ai/security/relyance-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relyance-ai-domain-security.yml
- group: build
  href: https://artifacts.apis.io/relyance-ai/packages/relyance-ai-packages.yml
  title: ''
  type: Packages
  url: packages/relyance-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/relyance-ai/packages/relyance-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/relyance-ai-packages.yml
- group: other
  href: https://artifacts.apis.io/relyance-ai/privacy/relyance-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/relyance-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/relyance-ai/compliance/relyance-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/relyance-ai-compliance.yml
created: '2026-07-17'
description: Relyance AI is an AI-native data security, AI security, and privacy platform that maps data flows from source code through cloud and SaaS systems to AI models. Its core product, Lyo, acts as a "data defense engineer" providing real-time visibility into where sensitive data lives and moves, who accesses it, and how to remediate risk. The platform unifies data security (sensitive-data discovery, classification, and exfiltration detection), AI security (AI agent inventory, MCP server discovery, agentic AI risk), and privacy automation (DSRs, ROPAs, DPIAs, and consent management). Relyance AI is backed by Menlo Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/relyance-ai.png
layout: provider
modified: '2026-07-21'
name: Relyance Ai
nav: Providers
network: true
overview: 'Relyance Ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Security, Privacy, AI Security, and AI Governance.


  Relyance Ai''s developer surface includes engineering blog, pricing, support, and 13 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.51
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 17.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/relyance-ai/relyance-ai-2026-09-02T153329.png
security:
- kind: domain-security
  name: Relyance Ai Domain Security
  slug: relyance-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Relyance Ai Trust Center
  slug: relyance-ai-trust-center
  summary_line: SOC 2, ISO 27001
slug: relyance-ai
tags:
- Company
- Data Security
- Privacy
- AI Security
- AI Governance
- Data Governance
- Compliance
- Consent Management
- Data Discovery
website: https://relyance.ai
---

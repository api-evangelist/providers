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
  type: Blog
  url: https://autonomize.ai/insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://autonomize.ai/feed/
- group: auth
  href: https://artifacts.apis.io/autonomize-ai/security/autonomize-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/autonomize-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/autonomize-ai/security/autonomize-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autonomize-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autonomize.ai
- group: other
  href: https://artifacts.apis.io/autonomize-ai/compliance/autonomize-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/autonomize-ai-compliance.yml
created: '2026-09-26'
description: Autonomize AI provides an AI-native platform that enables healthcare enterprises to achieve autonomous operations. By embedding artificial intelligence directly into clinical workflows, the platform automates prior authorizations, appeals, and case preparation, dramatically reducing processing times and improving audit traceability. Recognized as a 2026 Technology Pioneer by the World Economic Forum, Autonomize AI delivers trusted, context-aware decision support, empowering providers to deliver faster, more accurate patient care while maintaining compliance and operational efficiency.
layout: provider
modified: '2026-10-06'
name: Autonomize AI
nav: Providers
network: true
overview: 'Autonomize AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Automation, and Autonomy.


  Autonomize AI''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 12.1
      score: 5.2
      weight: 0.15
    base: 7.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.01
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autonomize-ai/autonomize-ai-2026-10-11T100948.png
security:
- kind: domain-security
  name: Autonomize AI Domain Security
  slug: autonomize-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Autonomize AI Trust Center
  slug: autonomize-ai-trust-center
  summary_line: SOC 2, HIPAA
slug: autonomize-ai
tags:
- Company
- Artificial Intelligence
- Healthcare
- Automation
- Autonomy
website: https://autonomize.ai
---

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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/agentcompanyindex-com/llms/agentcompanyindex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentcompanyindex-com-llms.txt
- group: other
  href: https://artifacts.apis.io/agentcompanyindex-com/hosts/agentcompanyindex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentcompanyindex-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentcompanyindex-com/vendors/agentcompanyindex-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentcompanyindex-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentcompanyindex.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://agentcompanyindex.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentcompanyindex.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/agentcompanyindex-com/security/agentcompanyindex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentcompanyindex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentcompanyindex.com/
- group: commercial
  href: https://artifacts.apis.io/agentcompanyindex-com/terms/agentcompanyindex-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentcompanyindex-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentcompanyindex-com/privacy/agentcompanyindex-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentcompanyindex-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentcompanyindex-com/eligibility/agentcompanyindex-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentcompanyindex-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentcompanyindex-com/ai-preferences/agentcompanyindex-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentcompanyindex-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentcompanyindex-com/data-license/agentcompanyindex-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentcompanyindex-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on documented API reference.
  evidence:
  - status: 0
    url: https://api.agentcompanyindex.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Agent Company Index (ACI) is a directory of companies, services and providers designed for AI agents. It provides structured, evidence‑backed profiles that both humans and AI assistants can read. The platform is operated by Viacheslav Spitsyn in Leipzig, Germany, and also runs related businesses such as SL‑SP, LocalLLMGear, WebPrüfer, and Alles Geräumt. ACI aims to help AI understand offerings, fit, and gaps across a wide range of industries, supporting use‑cases from software agencies to local services.
layout: provider
modified: '2026-10-31'
name: Agent Company Index
nav: Providers
network: true
overview: 'Agent Company Index is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Directory, Artificial Intelligence, Companies, Services, and Marketplace.


  Agent Company Index''s developer surface includes support and 12 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentcompanyindex-com/agentcompanyindex-com-2026-12-08T091616.png
security:
- kind: domain-security
  name: Agent Company Index Domain Security
  slug: agentcompanyindex-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agentcompanyindex-com
tags:
- Directory
- Artificial Intelligence
- Companies
- Services
- Marketplace
website: https://agentcompanyindex.com/
---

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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.hellocozmo.ai/security
- group: agent
  href: https://artifacts.apis.io/cozmo-ai/llms/cozmo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cozmo-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/cozmo-ai/hosts/cozmo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cozmo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/cozmo-ai/vendors/cozmo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cozmo-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hellocozmo.ai/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.hellocozmo.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hellocozmo.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/cozmo-ai/security/cozmo-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cozmo-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cozmo-ai/security/cozmo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cozmo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hellocozmo.ai/
coverage:
  checked: '2026-12-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host.
  evidence:
  - status: 0
    url: https://api.hellocozmo.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Cozmo AI provides AI-powered agents that automate restoration and property damage services. Their platform answers calls, confirms crew availability, sketches job sites, and drafts estimates, integrating seamlessly with existing systems. Backed by Y Combinator, Cozmo AI aims to streamline workflows for insurance adjusters, contractors, and property managers, reducing manual effort and accelerating claim processing.
image: https://www.hellocozmo.ai/site/og.png
layout: provider
modified: '2026-12-14'
name: Cozmo AI
nav: Providers
network: true
overview: Cozmo AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restoration, Property Damage, AI Agents, Managed Repair Programs, and TPAs.
random_paper: 39
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 12.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.53
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cozmo AI Domain Security
  slug: cozmo-ai-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Cozmo AI Trust Center
  slug: cozmo-ai-trust-center
  summary_line: SOC 2
slug: cozmo-ai
tags:
- Restoration
- Property Damage
- AI Agents
- Managed Repair Programs
- TPAs
- Dispatch
- Sketching
- Estimation
website: https://www.hellocozmo.ai/
---

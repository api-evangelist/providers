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
    agent_skills: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/parsons-ai/well-known/parsons-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parsons-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/parsons-ai/hosts/parsons-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parsons-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/parsons-ai/vendors/parsons-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parsons-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://console.parsons.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://console.parsons.ai/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://parsons.ai/blog
- group: auth
  href: https://artifacts.apis.io/parsons-ai/security/parsons-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parsons-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parsons.ai/
coverage:
  checked: '2026-11-20'
  detail: The provider's website does not host any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications and all standard spec discovery URLs returned 404.
  evidence:
  - status: 404
    url: https://parsons.ai/openapi.json
  - status: 404
    url: https://parsons.ai/openapi.yaml
  - status: 404
    url: https://parsons.ai/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: Parsons AI is a San‑Diego based AI consulting firm that helps small and mid‑size businesses integrate artificial intelligence into their workflows. They offer strategy assessments, custom AI assistant development, workflow automation, and data pipelines, focusing on practical, cost‑effective solutions rather than hype. Services include AI‑driven CRM, document processing, and platform integration, with transparent pricing and a hands‑on engineering approach.
image: https://parsons.ai/opengraph-image?c8ce2836d2f3ec3
layout: provider
modified: '2026-11-20'
name: Parsons AI
nav: Providers
network: true
overview: 'Parsons AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Consulting, Automation, Data Pipeline, and San Diego.


  Parsons AI''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 8.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parsons AI Domain Security
  slug: parsons-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: parsons-ai
tags:
- Artificial Intelligence
- Consulting
- Automation
- Data Pipeline
- San Diego
website: https://parsons.ai/
---

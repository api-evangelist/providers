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
    agent_card: flavored
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides endpoints for barcode lookup, product information retrieval, and integration with retail and consumer AI workflows.
  name: GTINFetch API
  slug: gtinfetch-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://dpuone.ai/
- group: agent
  href: https://artifacts.apis.io/gtinfetch-ai/llms/gtinfetch-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gtinfetch-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/gtinfetch-ai/a2a/gtinfetch-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gtinfetch-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/gtinfetch-ai/well-known/gtinfetch-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gtinfetch-ai-security.txt
- group: other
  href: https://artifacts.apis.io/gtinfetch-ai/hosts/gtinfetch-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gtinfetch-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gtinfetch-ai/vendors/gtinfetch-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gtinfetch-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gtinfetch.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gtinfetch.ai/privacy/
- group: auth
  href: https://artifacts.apis.io/gtinfetch-ai/security/gtinfetch-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gtinfetch-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gtinfetch-ai/security/gtinfetch-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gtinfetch-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gtinfetch.ai/
- group: agent
  title: ''
  type: llms
  url: https://gtinfetch.ai/llms.txt
- group: agent
  title: ''
  type: WellKnown
  url: https://gtinfetch.ai/.well-known/api-catalog
coverage:
  checked: '2026-11-11'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC spec was found.
  evidence:
  - status: 200
    url: https://gtinfetch.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GTINFetch AI provides access to over 84 million global trade item numbers (GTINs) and barcodes across 70 countries, enabling AI agents and applications to lookup, validate, and enrich product data. The service offers endpoints for barcode lookup, product information retrieval, and integration with retail and consumer AI workflows, supporting developers building smart commerce solutions.
layout: provider
modified: '2026-11-10'
name: GTINFetch AI
nav: Providers
network: true
overview: GTINFetch AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GTIN, Barcode Lookup, AI Agents, and Retail Grocery.
random_paper: 3
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 10.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.73
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gtinfetch-ai/gtinfetch-ai-2026-12-08T213506.png
security:
- kind: domain-security
  name: GTINFetch AI Domain Security
  slug: gtinfetch-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: GTINFetch AI Vulnerability Disclosure
  slug: gtinfetch-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gtinfetch-ai
tags:
- GTIN
- Barcode Lookup
- AI Agents
- Retail Grocery
website: https://gtinfetch.ai/
---

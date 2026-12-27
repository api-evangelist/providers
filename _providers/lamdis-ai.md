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
api_count: 1
apis:
- description: Lamdis API provides endpoints for health insurance denial appeal automation. Documentation is at https://lamdis.ai/appeal/.
  name: Lamdis API
  slug: lamdis-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lamdis-ai/llms/lamdis-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lamdis-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/lamdis-ai/hosts/lamdis-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lamdis-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lamdis-ai/vendors/lamdis-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lamdis-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lamdis.ai/terms/
- group: auth
  href: https://artifacts.apis.io/lamdis-ai/security/lamdis-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lamdis-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lamdis.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://lamdis.ai/appeal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lamdis.ai/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://lamdis.ai/appeal/
- group: operate
  title: ''
  type: Support
  url: https://lamdis.ai/privacy/
- group: company
  title: ''
  type: About
  url: https://lamdis.ai/
coverage:
  checked: '2026-11-14'
  detail: The Lamdis site serves HTML pages without a machine‑readable OpenAPI spec; attempts to fetch common spec URLs returned 404.
  evidence:
  - status: 404
    url: https://lamdis.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-14'
description: Lamdis, powered by Intuzu LLC, offers a free service to help users appeal health insurance claim denials. Users can upload or photograph denial letters, and the AI extracts deadlines, checks facts against provided documents, and drafts appeal letters. The platform emphasizes privacy, no ads, and no data retention, allowing users to delete cases at any time. It supports various plan types including employer, marketplace, Medicare Advantage, Medicaid, and more, providing guidance and regulatory references throughout the appeal process.
image: https://lamdis.ai/opengraph-image.png
layout: provider
modified: '2026-11-14'
name: Lamdis
nav: Providers
network: true
overview: 'Lamdis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Insurance, Appeals, Artificial Intelligence, and Free.


  Lamdis'' developer surface includes documentation, getting-started guide, support, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 16.6
      score: 7.2
      weight: 0.15
    base: 14.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lamdis-ai/lamdis-ai-2026-12-08T223854.png
security:
- kind: domain-security
  name: Lamdis Domain Security
  slug: lamdis-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lamdis-ai
tags:
- Health
- Insurance
- Appeals
- Artificial Intelligence
- Free
website: https://lamdis.ai/
---
